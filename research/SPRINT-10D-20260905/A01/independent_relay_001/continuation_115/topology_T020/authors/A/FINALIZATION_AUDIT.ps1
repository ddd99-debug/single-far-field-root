$ErrorActionPreference = 'Stop'
$taskRoot = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_097\native\generation'
$ownRoot = [System.IO.Path]::GetFullPath($PSScriptRoot)
$expectedOwn = [System.IO.Path]::GetFullPath((Join-Path $taskRoot 'results/c018_topology/T020/authors/A'))
if ($ownRoot -ne $expectedOwn) { throw 'Unexpected audit directory.' }
$hashOutput = Join-Path $ownRoot 'SOURCE_HASHES.json'
$logOutput = Join-Path $ownRoot 'FINALIZATION_AUDIT.log'
if ((Test-Path -LiteralPath $hashOutput) -or (Test-Path -LiteralPath $logOutput)) { throw 'Append-only audit outputs already exist.' }
$scopes = Get-Content -Raw -LiteralPath (Join-Path $ownRoot 'READ_SCOPE_RECORDS.json') | ConvertFrom-Json
$manifest = Get-Content -Raw -LiteralPath (Join-Path $taskRoot 'INPUT_MANIFEST_C115.json') | ConvertFrom-Json
$manifestMap = @{}
foreach ($entry in $manifest.entries) { $manifestMap[$entry.staged_path] = $entry.sha256 }
$records = @()
foreach ($scope in $scopes) {
    $sourcePath = [System.IO.Path]::GetFullPath((Join-Path $taskRoot $scope.path))
    if (-not $sourcePath.StartsWith($taskRoot + '\', [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Source outside workspace.' }
    $item = Get-Item -LiteralPath $sourcePath
    $digest = (Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant()
    $expectedHash = $manifestMap[$scope.path]
    $matched = $null
    if ($expectedHash) { $matched = ($digest -eq $expectedHash.ToLowerInvariant()) }
    $records += [ordered]@{
        path = $scope.path
        read_status = $scope.status
        read_scope = $scope.scope
        bytes = $item.Length
        sha256 = $digest
        frozen_manifest_sha256 = $expectedHash
        matches_frozen_manifest = $matched
    }
}
$originalDrafts = @('DERIVATION_001_EARLY.md','WIDTH_TRANSFER_COUNTERTEST_002.md','PHYSICAL_JETS_003.md','ROTATED_PREDICTOR_TUBE_004.md','TUBE_GUARDS_REFINEMENT_005.md','OLD_SMALLNESS_FINAL_TEST_006.md')
$draftRecords = @()
foreach ($name in $originalDrafts) {
    $item = Get-Item -LiteralPath (Join-Path $ownRoot $name)
    $draftRecords += [ordered]@{name=$name; bytes=$item.Length; sha256=(Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}
}
$jsonNames = @('READ_SCOPE_RECORDS.json','REQUEST_RECORD.json','STATE_DELTA.json')
foreach ($name in $jsonNames) { $null = Get-Content -Raw -LiteralPath (Join-Path $ownRoot $name) | ConvertFrom-Json }
$mismatches = @($records | Where-Object { $_.matches_frozen_manifest -eq $false })
$bound = @($records | Where-Object { $null -ne $_.frozen_manifest_sha256 })
$observedUtc = (Get-Date).ToUniversalTime().ToString('o')
$payload = [ordered]@{
    observed_utc = $observedUtc
    method = 'Local SHA256 of complete file bytes; read scope remains separately classified.'
    source_root = $taskRoot.Replace('\','/')
    records = $records
    original_owned_drafts_at_return = $draftRecords
}
$payload | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $hashOutput -Encoding utf8
$summary = [ordered]@{
    observed_utc = $observedUtc
    action = 'Source metadata and own-artifact integrity audit only; no mathematical computation.'
    source_files_hashed = $records.Count
    sources_bound_by_frozen_manifest = $bound.Count
    source_manifest_mismatches = $mismatches.Count
    original_drafts_present = $draftRecords.Count
    own_json_files_parsed = $jsonNames.Count
    full_read_files = @($records | Where-Object { $_.read_status -eq 'FULL' }).Count
    partial_read_files = @($records | Where-Object { $_.read_status -eq 'PARTIAL' }).Count
    pending_owned_requests = 0
}
$summaryJson = $summary | ConvertTo-Json -Depth 5
$summaryJson | Set-Content -LiteralPath $logOutput -Encoding utf8
Write-Output $summaryJson
if ($mismatches.Count -ne 0) { throw 'Source manifest mismatch: inspect SOURCE_HASHES.json.' }
