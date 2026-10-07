$ErrorActionPreference = 'Stop'
$taskWorkspace = (Get-Location).Path
$taskOutput = [IO.Path]::GetFullPath((Join-Path $taskWorkspace 'results/c018_topology/T018/authors/B'))
$taskScriptRoot = [IO.Path]::GetFullPath($PSScriptRoot)
if ($taskOutput -ne $taskScriptRoot) { throw 'Run only from the authorized generation workspace.' }
$taskScope = Get-Content -LiteralPath (Join-Path $taskOutput 'READ_SCOPE.json') -Raw | ConvertFrom-Json
$taskManifest = Get-Content -LiteralPath (Join-Path $taskWorkspace 'INPUT_MANIFEST_C113.json') -Raw | ConvertFrom-Json
$taskRows = [Collections.Generic.List[object]]::new()
$taskReadOutput = [Text.StringBuilder]::new()
$taskMismatchCount = 0
$taskChangedCount = 0
foreach ($taskEntry in $taskScope.entries) {
    $taskSource = [IO.Path]::GetFullPath((Join-Path $taskWorkspace $taskEntry.path))
    if (-not $taskSource.StartsWith($taskWorkspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Source outside workspace.' }
    $taskItem = Get-Item -LiteralPath $taskSource
    $taskHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $taskSource).Hash.ToLowerInvariant()
    $taskExpected = @($taskManifest.entries | Where-Object { $_.staged_path.Replace('\','/') -eq $taskEntry.path.Replace('\','/') })
    $taskMatches = if ($taskExpected.Count -gt 0) { @($taskExpected | Where-Object { $_.sha256.ToLowerInvariant() -eq $taskHash }).Count -eq $taskExpected.Count } else { $null }
    if ($taskMatches -eq $false) { $taskMismatchCount++ }
    $taskChanged = $taskEntry.observed_sha256 -and ($taskHash -ne $taskEntry.observed_sha256)
    if ($taskChanged) { $taskChangedCount++ }
    $taskRows.Add([ordered]@{
        path=$taskEntry.path; bytes=$taskItem.Length; sha256_current=$taskHash;
        scope=$taskEntry.scope; line_ranges=$taskEntry.line_ranges;
        manifest_sha256=@($taskExpected | ForEach-Object { $_.sha256 }); manifest_matches=$taskMatches;
        observed_tested_sha256=$taskEntry.observed_sha256; changed_since_observed_test=[bool]$taskChanged
    })
    [void]$taskReadOutput.AppendLine('SOURCE: ' + $taskEntry.path)
    [void]$taskReadOutput.AppendLine('CURRENT SHA256: ' + $taskHash)
    [void]$taskReadOutput.AppendLine('SCOPE: ' + $taskEntry.scope)
    if ($taskChanged) {
        [void]$taskReadOutput.AppendLine('NOT RE-EMITTED: mutable file changed after the recorded test; no later-byte check is claimed.')
    } elseif ($taskEntry.full_text -eq $true) {
        [void]$taskReadOutput.AppendLine((Get-Content -LiteralPath $taskSource -Raw))
    } elseif ($taskEntry.line_ranges) {
        $taskLines = @(Get-Content -LiteralPath $taskSource)
        foreach ($taskRange in $taskEntry.line_ranges) {
            [void]$taskReadOutput.AppendLine(('LINES {0}-{1}' -f $taskRange[0],$taskRange[1]))
            for ($taskLine = [int]$taskRange[0]; $taskLine -le [int]$taskRange[1] -and $taskLine -le $taskLines.Count; $taskLine++) {
                [void]$taskReadOutput.AppendLine($taskLines[$taskLine-1])
            }
        }
    } else {
        [void]$taskReadOutput.AppendLine('Partial directional display only; no invented full read transcript.')
    }
    [void]$taskReadOutput.AppendLine()
}
$taskStamp = [DateTime]::UtcNow.ToString('o')
$taskBinding = [ordered]@{
    schema='c113-author-b-source-binding-v1'; created_utc=$taskStamp;
    source_manifest='INPUT_MANIFEST_C113.json'; source_manifest_sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath 'INPUT_MANIFEST_C113.json').Hash.ToLowerInvariant();
    role='AUTHOR_B'; mathematical_verification='NOT_SUBMITTED'; entries=$taskRows.ToArray();
    frozen_manifest_mismatches=$taskMismatchCount; mutable_sources_changed_since_observed_test=$taskChangedCount
}
[IO.File]::WriteAllText((Join-Path $taskOutput 'SOURCE_BINDINGS.json'), ($taskBinding | ConvertTo-Json -Depth 12), [Text.UTF8Encoding]::new($false))
[IO.File]::WriteAllText((Join-Path $taskOutput 'READ_OUTPUTS.txt'), $taskReadOutput.ToString(), [Text.UTF8Encoding]::new($false))
$taskLog = @(
    'COMMAND: & ./results/c018_topology/T018/authors/B/bind_artifacts.ps1',
    ('UTC: ' + $taskStamp),
    ('Read-scope source bindings: ' + $taskRows.Count),
    ('Manifest entries: ' + $taskManifest.entries.Count),
    ('Frozen-manifest hash mismatches: ' + $taskMismatchCount),
    ('Mutable sources changed since observed test: ' + $taskChangedCount),
    'This script performs text reproduction and SHA256 only; no mathematical computation, certificate execution, service call or acceptance.'
)
[IO.File]::WriteAllText((Join-Path $taskOutput 'BIND_OUTPUT.txt'), ($taskLog -join [Environment]::NewLine), [Text.UTF8Encoding]::new($false))
$taskChecksums = @(Get-ChildItem -LiteralPath $taskOutput -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object Name | ForEach-Object {
    (Get-FileHash -Algorithm SHA256 -LiteralPath $_.FullName).Hash.ToLowerInvariant() + '  ' + $_.Name
})
[IO.File]::WriteAllText((Join-Path $taskOutput 'CHECKSUMS.sha256'), (($taskChecksums -join "`n") + "`n"), [Text.UTF8Encoding]::new($false))
$taskLog
if ($taskMismatchCount -gt 0) { throw 'Frozen source hash mismatch; source use requires inspection.' }
