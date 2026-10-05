$ErrorActionPreference = 'Stop'
$taskRoot = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_097\native\generation'
$ownRoot = [System.IO.Path]::GetFullPath($PSScriptRoot)
$expectedOwn = [System.IO.Path]::GetFullPath((Join-Path $taskRoot 'results/c018_topology/T020/authors/A'))
if ($ownRoot -ne $expectedOwn) { throw 'Unexpected audit directory.' }
$hashOutput = Join-Path $ownRoot 'SOURCE_HASHES_007.json'
$logOutput = Join-Path $ownRoot 'FINALIZATION_AUDIT_007.log'
if ((Test-Path -LiteralPath $hashOutput) -or (Test-Path -LiteralPath $logOutput)) { throw 'Append-only audit outputs already exist.' }
$initial = Get-Content -Raw -LiteralPath (Join-Path $ownRoot 'SOURCE_HASHES.json') | ConvertFrom-Json
$updates = Get-Content -Raw -LiteralPath (Join-Path $ownRoot 'READ_SCOPE_007_RECORDS.json') | ConvertFrom-Json
$manifest = Get-Content -Raw -LiteralPath (Join-Path $taskRoot 'INPUT_MANIFEST_C115.json') | ConvertFrom-Json
$manifestMap = @{}
foreach ($entry in $manifest.entries) { $manifestMap[$entry.staged_path] = $entry.sha256 }
$scopeMap = [ordered]@{}
foreach ($entry in $initial.records) {
    $scopeMap[$entry.path] = [ordered]@{path=$entry.path; status=$entry.read_status; initial_scope=$entry.read_scope; added_scope=$null; prior_sha256=$entry.sha256}
}
foreach ($entry in $updates) {
    if ($scopeMap.Contains($entry.path)) {
        $scopeMap[$entry.path].status = $entry.status
        $scopeMap[$entry.path].added_scope = $entry.scope
    } else {
        $scopeMap[$entry.path] = [ordered]@{path=$entry.path; status=$entry.status; initial_scope=$null; added_scope=$entry.scope; prior_sha256=$null}
    }
}
$records = @()
foreach ($entry in $scopeMap.Values) {
    $sourcePath = [System.IO.Path]::GetFullPath((Join-Path $taskRoot $entry.path))
    if (-not $sourcePath.StartsWith($taskRoot + '\', [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Source outside workspace.' }
    $item = Get-Item -LiteralPath $sourcePath
    $digest = (Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant()
    $expectedHash = $manifestMap[$entry.path]
    $matched = $null
    if ($expectedHash) { $matched = ($digest -eq $expectedHash.ToLowerInvariant()) }
    $changed = $null
    if ($entry.prior_sha256) { $changed = ($digest -ne $entry.prior_sha256) }
    $records += [ordered]@{path=$entry.path; read_status=$entry.status; initial_read_scope=$entry.initial_scope; added_read_scope=$entry.added_scope; bytes=$item.Length; sha256=$digest; frozen_manifest_sha256=$expectedHash; matches_frozen_manifest=$matched; changed_since_initial_snapshot=$changed}
}
$drafts = @()
foreach ($entry in $initial.original_owned_drafts_at_return) {
    $item = Get-Item -LiteralPath (Join-Path $ownRoot $entry.name)
    $digest = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    $drafts += [ordered]@{name=$entry.name; bytes=$item.Length; sha256=$digest; initial_sha256=$entry.sha256; unchanged=($digest -eq $entry.sha256)}
}
$jsonFiles = @(Get-ChildItem -LiteralPath $ownRoot -File -Filter '*.json')
foreach ($item in $jsonFiles) { $null = Get-Content -Raw -LiteralPath $item.FullName | ConvertFrom-Json }
$mismatches = @($records | Where-Object { $_.matches_frozen_manifest -eq $false })
$changedDrafts = @($drafts | Where-Object { $_.unchanged -eq $false })
$observedUtc = (Get-Date).ToUniversalTime().ToString('o')
[ordered]@{observed_utc=$observedUtc; method='Final local metadata audit; source scope is not inferred from whole-file hashing.'; source_root=$taskRoot.Replace('\','/'); records=$records; original_draft_preservation=$drafts} | ConvertTo-Json -Depth 9 | Set-Content -LiteralPath $hashOutput -Encoding utf8
$summary = [ordered]@{observed_utc=$observedUtc; action='Metadata-only final A007 audit'; source_files_hashed=$records.Count; sources_bound_by_frozen_manifest=@($records | Where-Object { $null -ne $_.frozen_manifest_sha256 }).Count; source_manifest_mismatches=$mismatches.Count; source_changes_since_initial_snapshot=@($records | Where-Object { $_.changed_since_initial_snapshot -eq $true }).Count; original_drafts_checked=$drafts.Count; original_drafts_changed=$changedDrafts.Count; own_json_files_parsed=$jsonFiles.Count; full_read_files=@($records | Where-Object { $_.read_status -eq 'FULL' }).Count; partial_read_files=@($records | Where-Object { $_.read_status -eq 'PARTIAL' }).Count; pending_owned_requests=0}
$summaryJson = $summary | ConvertTo-Json -Depth 5
$summaryJson | Set-Content -LiteralPath $logOutput -Encoding utf8
Write-Output $summaryJson
if (($mismatches.Count -ne 0) -or ($changedDrafts.Count -ne 0)) { throw 'Source manifest or original draft mismatch.' }
