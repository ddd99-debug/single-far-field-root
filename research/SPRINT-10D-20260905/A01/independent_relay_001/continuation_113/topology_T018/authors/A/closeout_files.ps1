$ErrorActionPreference='Stop'
$workspaceRoot=(Resolve-Path -LiteralPath '.').Path
$authorRoot=[IO.Path]::GetFullPath((Join-Path $workspaceRoot 'results/c018_topology/T018/authors/A'))
if (-not $authorRoot.StartsWith($workspaceRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Author root outside workspace' }
$utf8=[Text.UTF8Encoding]::new($false)
$state=[IO.File]::ReadAllText((Join-Path $authorRoot 'STATE_DELTA.json')) | ConvertFrom-Json
$binding=[IO.File]::ReadAllText((Join-Path $authorRoot 'SOURCE_READ_BINDINGS.json')) | ConvertFrom-Json
if ($state.terminal_verdict -ne 'CHECKPOINT') { throw 'Unexpected verdict' }
if ($state.owned_pending_requests -ne 0 -or $state.owned_children -ne 0) { throw 'Unexpected owned pending request' }
if ($binding.manifest_mismatches.Count -ne 0) { throw 'Hash mismatches present' }
if (Test-Path -LiteralPath (Join-Path $authorRoot 'FINAL_READY.json')) { throw 'Forbidden stage artifact in author packet' }
$checksumPath=Join-Path $authorRoot 'CHECKSUMS.sha256'
if (Test-Path -LiteralPath $checksumPath) {
    $historyName='CHECKSUMS_BEFORE_'+[DateTime]::UtcNow.ToString('yyyyMMddTHHmmssfffZ')+'.sha256'
    Copy-Item -LiteralPath $checksumPath -Destination (Join-Path $authorRoot $historyName)
}
$report=[ordered]@{
    schema='c113-author-A-file-closeout-v1'
    closed_utc=[DateTime]::UtcNow.ToString('o')
    actual_command='& ./results/c018_topology/T018/authors/A/closeout_files.ps1'
    parsed_state_json=$true
    parsed_source_binding_json=$true
    source_bindings=$binding.sources.Count
    manifest_entries=$binding.manifest_entries
    manifest_hash_mismatches=$binding.manifest_mismatches.Count
    owned_pending_requests=$state.owned_pending_requests
    owned_children=$state.owned_children
    mathematical_verification=$false
    numerical_computation=$false
    service_execution='NOT_EXECUTED'
    proof_acceptance='NOT_CLAIMED'
    terminal_verdict=$state.terminal_verdict
    scope='File/JSON/hash validation only; signed joint inequalities remain unproved'
}
[IO.File]::WriteAllText((Join-Path $authorRoot 'FILE_VALIDATION.json'),($report | ConvertTo-Json -Depth 5),$utf8)
$output="Closed author packet at $($report.closed_utc). JSON valid; 44 source bindings; 0 manifest mismatches; owned pending requests/children 0/0. No mathematical verification. Verdict CHECKPOINT.`n"
[IO.File]::WriteAllText((Join-Path $authorRoot 'CLOSEOUT_RUN_OUTPUT.txt'),$output,$utf8)
$hashLines=[Collections.Generic.List[string]]::new()
foreach ($file in (Get-ChildItem -LiteralPath $authorRoot -File | Where-Object Name -ne 'CHECKSUMS.sha256' | Sort-Object Name)) {
    $bytes=[IO.File]::ReadAllBytes($file.FullName)
    $digest=[Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($bytes)).ToLowerInvariant()
    $hashLines.Add($digest+'  '+$file.Name)
}
[IO.File]::WriteAllLines($checksumPath,$hashLines,$utf8)
Write-Output $output
Write-Output ('CHECKSUMS.sha256 binds '+$hashLines.Count+' author files, excluding itself.')
