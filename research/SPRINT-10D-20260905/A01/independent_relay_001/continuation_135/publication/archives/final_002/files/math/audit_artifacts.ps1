$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$outputRoot = Join-Path $taskRoot 'results/c135'
$referenceRoot = Join-Path $taskRoot 'data/c135.refs'
$utf8 = New-Object System.Text.UTF8Encoding($false)
function Read-TaskJson([string]$path) { Get-Content -LiteralPath $path -Raw | ConvertFrom-Json }
function Task-FileInfo([string]$path) {
    $fullPath = [System.IO.Path]::GetFullPath($path)
    if (-not $fullPath.StartsWith($taskRoot + [System.IO.Path]::DirectorySeparatorChar, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Path outside workspace' }
    @{ bytes = (Get-Item -LiteralPath $fullPath).Length; sha256 = (Get-FileHash -LiteralPath $fullPath -Algorithm SHA256).Hash.ToLowerInvariant() }
}
$records = @()
foreach ($bindingName in @('SOURCE_BINDINGS_001.json','SOURCE_BINDINGS_002.json','SOURCE_BINDINGS_003.json','SOURCE_BINDINGS_004.json')) {
    $binding = Read-TaskJson (Join-Path $referenceRoot $bindingName)
    foreach ($entry in $binding.files) {
        $info = Task-FileInfo (Join-Path $referenceRoot $entry.local)
        $records += [pscustomobject]@{ binding=$bindingName; local=('data/c135.refs/'+$entry.local); commit=$entry.commit; remote_path=$entry.path; expected_bytes=$entry.bytes; actual_bytes=$info.bytes; expected_sha256=$entry.sha256; actual_sha256=$info.sha256; matches=($entry.bytes -eq $info.bytes -and $entry.sha256 -eq $info.sha256) }
    }
}
$manifest = Read-TaskJson (Join-Path $referenceRoot 'c134/MANIFEST.json')
$manifestChecks = @()
foreach ($record in $records) {
    if (-not $record.local.StartsWith('data/c135.refs/c134/') -or $record.local.EndsWith('/MANIFEST.json')) { continue }
    $logical = 'math/' + $record.local.Substring('data/c135.refs/c134/'.Length)
    $entry = @($manifest.files | Where-Object { $_.logical_path -eq $logical })
    $entryCommit = if ($entry.Count -eq 1 -and $entry[0].remote_commit) { $entry[0].remote_commit } elseif ($entry.Count -eq 1 -and -not $entry[0].reused) { '951a1ddf61c636f3f07cbeea3ba279670844c6c9' } else { $null }
    $match = $entry.Count -eq 1 -and $entry[0].sha256 -eq $record.actual_sha256 -and $entryCommit -eq $record.commit -and $entry[0].remote_path -eq $record.remote_path
    $manifestChecks += [pscustomobject]@{ logical_path=$logical; count=$entry.Count; matches=$match; effective_commit=$entryCommit; nonreused_entry_uses_containing_manifest_ref=($entry.Count -eq 1 -and -not $entry[0].remote_commit -and -not $entry[0].reused) }
}
$ready = Read-TaskJson (Join-Path $outputRoot 'REVIEW_READY.json')
$packetChecks = @()
foreach ($entry in $ready.files) {
    $info = Task-FileInfo (Join-Path $taskRoot $entry.path)
    $packetChecks += [pscustomobject]@{ path=$entry.path; actual_bytes=$info.bytes; actual_sha256=$info.sha256; unchanged=($info.bytes -eq $entry.bytes -and $info.sha256 -eq $entry.sha256) }
}
$reviewCopyChecks = @()
foreach ($entry in $ready.files) {
    $copyPath = Join-Path $outputRoot ('review_001/' + [System.IO.Path]::GetFileName($entry.path))
    $info = Task-FileInfo $copyPath
    $reviewCopyChecks += [pscustomobject]@{ path=('results/c135/review_001/'+[System.IO.Path]::GetFileName($entry.path)); actual_sha256=$info.sha256; matches_frozen_packet=($info.bytes -eq $entry.bytes -and $info.sha256 -eq $entry.sha256) }
}
$nativeResponse = Read-TaskJson (Join-Path $outputRoot 'review_001/ACTUAL_RESPONSE.json')
$nativeResultCheck = $nativeResponse.verdict -eq 'correct' -and @($nativeResponse.verification_report.critical_errors).Count -eq 0 -and @($nativeResponse.verification_report.gaps).Count -eq 0
$contract = Read-TaskJson (Join-Path $referenceRoot 'RUN_CONTRACT.json')
$taskInfo = Task-FileInfo (Join-Path $taskRoot 'data/c135.md')
$allPass = @($records | Where-Object { -not $_.matches }).Count -eq 0 -and @($manifestChecks | Where-Object { -not $_.matches }).Count -eq 0 -and @($packetChecks | Where-Object { -not $_.unchanged }).Count -eq 0 -and @($reviewCopyChecks | Where-Object { -not $_.matches_frozen_packet }).Count -eq 0 -and $nativeResultCheck -and $taskInfo.sha256 -eq $contract.task_sha256
$report = [ordered]@{ at_utc=[DateTime]::UtcNow.ToString('o'); scope='Local byte comparison against supplied bindings and supplied native response; no live remote authentication and no new mathematical verification.'; source_files=$records; c134_manifest_checks=$manifestChecks; packet001_checks=$packetChecks; independent_review_copy_checks=$reviewCopyChecks; supplied_native_response_correct_without_errors_or_gaps=$nativeResultCheck; fixed_task_sha256=$taskInfo.sha256; fixed_task_matches_contract=($taskInfo.sha256 -eq $contract.task_sha256); all_checks_pass=$allPass }
[System.IO.File]::WriteAllText((Join-Path $outputRoot 'SOURCE_READBACK.json'), ($report | ConvertTo-Json -Depth 8) + "`n", $utf8)
$checksumLines = @()
foreach ($artifact in @(Get-ChildItem -LiteralPath $outputRoot -Recurse -File | Sort-Object FullName)) {
    if ($artifact.Name -eq 'CHECKSUMS.sha256') { continue }
    $info = Task-FileInfo $artifact.FullName
    $relative = $artifact.FullName.Substring($taskRoot.Length + 1).Replace('\','/')
    $checksumLines += $info.sha256 + '  ' + $relative
}
[System.IO.File]::WriteAllText((Join-Path $outputRoot 'CHECKSUMS.sha256'), ($checksumLines -join "`n") + "`n", $utf8)
[pscustomobject]@{ source_count=$records.Count; c134_manifest_count=$manifestChecks.Count; packet001_unchanged=(@($packetChecks | Where-Object { -not $_.unchanged }).Count -eq 0); all_checks_pass=$allPass; artifact_count=$checksumLines.Count } | ConvertTo-Json
if (-not $allPass) { exit 1 }
