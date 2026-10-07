$ErrorActionPreference = 'Stop'
$runDirectory = $PSScriptRoot
$workspaceDirectory = Split-Path (Split-Path $runDirectory -Parent) -Parent
$runIdentifier = Split-Path $runDirectory -Leaf
$memoryDirectory = Join-Path $workspaceDirectory ('memory/' + $runIdentifier)
$verificationPath = Join-Path $runDirectory 'verification.json'
$verificationObject = Get-Content -LiteralPath $verificationPath -Raw | ConvertFrom-Json
$requiredTop = @('repair_hints', 'verification_report', 'verdict')
$actualTop = @($verificationObject.PSObject.Properties.Name | Sort-Object)
if (@(Compare-Object $requiredTop $actualTop).Count -ne 0) { throw 'Unexpected top-level fields' }
$report = $verificationObject.verification_report
if ($report.summary -isnot [string]) { throw 'Missing summary string' }
if ($null -eq $report.critical_errors -or $null -eq $report.gaps) { throw 'Missing finding arrays' }
$issueCount = @($report.critical_errors).Count + @($report.gaps).Count
if ($issueCount -eq 0) {
    if ($verificationObject.verdict -ne 'correct' -or $verificationObject.repair_hints -ne '') { throw 'Strict acceptance rule failed' }
} else {
    if ($verificationObject.verdict -ne 'wrong' -or [string]::IsNullOrWhiteSpace($verificationObject.repair_hints)) { throw 'Strict rejection rule failed' }
}
$channels = @('statement_checks', 'reference_checks', 'verification_reports', 'failed_checks', 'events')
foreach ($channel in $channels) {
    $sourcePath = Join-Path $memoryDirectory ($channel + '.jsonl')
    $destinationPath = Join-Path $runDirectory ($channel + '.jsonl')
    if (-not (Test-Path -LiteralPath $sourcePath)) { throw ('Missing memory channel: ' + $channel) }
    Copy-Item -LiteralPath $sourcePath -Destination $destinationPath
}
Copy-Item -LiteralPath (Join-Path $memoryDirectory 'meta.json') -Destination (Join-Path $runDirectory 'run_meta.json')
$artifactNames = @('verification.json', 'RESULT.md', 'STATEMENT.md', 'SOURCE_INPUT.md', 'STATE_DELTA.json', 'DEPENDENCY_GRAPH.mmd', 'audit_package.ps1', 'audit_package.initial.ps1', 'retrieval_record.json', 'schema_validation.json', 'run_meta.json', 'statement_checks.jsonl', 'reference_checks.jsonl', 'verification_reports.jsonl', 'failed_checks.jsonl', 'events.jsonl')
$files = @($artifactNames | ForEach-Object { Get-Item -LiteralPath (Join-Path $runDirectory $_) } | Sort-Object FullName)
$manifest = @()
foreach ($file in $files) {
    $relative = $file.FullName.Substring($runDirectory.Length + 1).Replace('\', '/')
    $hash = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    $manifest += $hash + '  ' + $relative
}
[System.IO.File]::WriteAllLines((Join-Path $runDirectory 'CHECKSUMS.sha256'), $manifest, [System.Text.UTF8Encoding]::new($false))
foreach ($entry in $manifest) {
    $expected = $entry.Substring(0, 64)
    $targetPath = Join-Path $runDirectory $entry.Substring(66)
    $actual = (Get-FileHash -LiteralPath $targetPath -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actual -ne $expected) { throw ('Checksum mismatch: ' + $targetPath) }
}
$summary = @(
    'verification.json schema and strict verdict rule: PASS',
    ('Verdict: ' + $verificationObject.verdict),
    ('Mathematical issues: ' + $issueCount),
    ('Memory channels exported: ' + $channels.Count),
    ('Artifact hashes verified: ' + $manifest.Count),
    'Runtime-managed prompt.md and live log.md are excluded; SOURCE_INPUT.md is the immutable input copy',
    'Mathematical numerical computation performed: none',
    'Canonical state and Git branches modified: none'
)
[System.IO.File]::WriteAllLines((Join-Path $runDirectory 'artifact_validation.log'), $summary, [System.Text.UTF8Encoding]::new($false))
$logHash = (Get-FileHash -LiteralPath (Join-Path $runDirectory 'artifact_validation.log') -Algorithm SHA256).Hash.ToLowerInvariant()
Add-Content -LiteralPath (Join-Path $runDirectory 'CHECKSUMS.sha256') -Value ($logHash + '  artifact_validation.log') -Encoding utf8
$summary
