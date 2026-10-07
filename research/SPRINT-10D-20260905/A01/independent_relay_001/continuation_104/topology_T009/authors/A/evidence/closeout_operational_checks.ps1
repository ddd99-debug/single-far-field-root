$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$authorRoot = Join-Path $taskRoot 'results/c018_topology/T009/authors/A'
$evidenceRoot = Join-Path $authorRoot 'evidence'
$indexPath = Join-Path $evidenceRoot 'READ_INDEX.json'
$readIndex = Get-Content -LiteralPath $indexPath -Raw | ConvertFrom-Json
$manifest = Get-Content -LiteralPath (Join-Path $taskRoot 'INPUT_MANIFEST_C104.json') -Raw | ConvertFrom-Json
$bound = @{}
foreach ($entry in $manifest.entries) { $bound[$entry.staged_path] = $entry.sha256 }
$missing = @()
$mismatches = @()
$boundCount = 0
foreach ($entry in $readIndex.entries) {
    $sourcePath = Join-Path $taskRoot $entry.path
    if (-not (Test-Path -LiteralPath $sourcePath -PathType Leaf)) {
        $missing += $entry.path
        continue
    }
    $sourceHash = (Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant()
    $entry | Add-Member -NotePropertyName sha256_at_closeout -NotePropertyValue $sourceHash -Force
    $entry | Add-Member -NotePropertyName bytes_at_closeout -NotePropertyValue (Get-Item -LiteralPath $sourcePath).Length -Force
    if ($bound.ContainsKey($entry.path)) {
        $boundCount++
        $matches = $sourceHash -eq $bound[$entry.path]
        $entry | Add-Member -NotePropertyName matches_initial_manifest -NotePropertyValue $matches -Force
        if (-not $matches) { $mismatches += $entry.path }
    }
}
$readIndex | Add-Member -NotePropertyName closeout_hash_utc -NotePropertyValue ([DateTime]::UtcNow.ToString('o')) -Force
$readIndex | ConvertTo-Json -Depth 20 | Set-Content -LiteralPath $indexPath -Encoding utf8
$roleCounts = [ordered]@{}
foreach ($channel in @('proof_steps','failed_paths','events','branch_states')) {
    $lines = Get-Content -LiteralPath (Join-Path $taskRoot "memory/c018_topology/T009/$channel.jsonl")
    $count = 0
    foreach ($line in $lines) {
        if ($line.Contains('C104_AUTHOR_A_spectral_actual_transport')) {
            $item = $line | ConvertFrom-Json
            if ($item.record.branch_id -eq 'C104_AUTHOR_A_spectral_actual_transport') { $count++ }
        }
    }
    $roleCounts[$channel] = $count
}
$counts = [ordered]@{
    role = 'C104_AUTHOR_A'
    mathematical_executable_checks = 0
    floating_scattering_MFS_collocation_continuation_optimization_scans_sweeps = 0
    historical_certificate_replays = 0
    theorem_search_requests = 1
    theorem_search_results_returned = 2
    web_search_requests = 1
    web_search_queries = 1
    full_public_paper_retrievals = 0
    private_proof_uploads = 0
    memory_append = $roleCounts.proof_steps + $roleCounts.failed_paths + $roleCounts.events
    memory_append_by_channel = [ordered]@{ proof_steps=$roleCounts.proof_steps; failed_paths=$roleCounts.failed_paths; events=$roleCounts.events }
    branch_update = $roleCounts.branch_states
    memory_search = 1
    memory_search_hits = 0
    memory_init = 0
    model_tests = 0
    descendants = 0
    reviewer_requests = 0
    verification_service_requests = 0
    pending_requests = 0
    Goal_Git_archive_configuration_service_account_database_operations = 0
    indexed_read_files = @($readIndex.entries).Count
    current_lead_author_files_read = 3
    current_B_C_author_output_files_read = 0
    current_nonauthor_reports_read = 0
    current_verifier_reports_read = 0
    increment002_files_read_or_used = 0
    C069_C088_direct_files_read_or_imported = 0
    operational_check_scope = 'Filesystem hashes, file existence and JSON parsing only; no mathematical executable.'
}
$counts | ConvertTo-Json -Depth 20 | Set-Content -LiteralPath (Join-Path $evidenceRoot 'OPERATION_COUNTS.json') -Encoding utf8
$jsonFiles = @(Get-ChildItem -LiteralPath $authorRoot -Recurse -File -Filter '*.json' | Where-Object { $_.Name -ne 'VALIDATION.json' })
foreach ($file in $jsonFiles) { Get-Content -LiteralPath $file.FullName -Raw | ConvertFrom-Json | Out-Null }
$required = @('INDEX.md','RESULT.md','STATEMENT.md','PROOF.md','JOINT_DATA_001.md','SPECTRAL_REPAIR_CANCELLATION_002.md','ACTUAL_AFFINE_COST_TEST_003.md','LEGAL_SOURCE_JOINT_TEST_004.md','DEPENDENCY_SCOPE.md','DEPENDENCY_GRAPH.mmd','STATE_DELTA.json','ROLE_REGISTRY.json','RESUME.md','PAUSE.md')
foreach ($name in $required) { if (-not (Test-Path -LiteralPath (Join-Path $authorRoot $name) -PathType Leaf)) { $missing += $name } }
$ok = $missing.Count -eq 0 -and $mismatches.Count -eq 0 -and $counts.memory_append -eq 8 -and $counts.branch_update -eq 2
$validation = [ordered]@{
    utc = [DateTime]::UtcNow.ToString('o')
    operational_only = $true
    status = $(if ($ok) { 'PASS' } else { 'FAIL' })
    indexed_source_files = @($readIndex.entries).Count
    source_hashes_compared_to_initial_manifest = $boundCount
    source_hash_mismatches = $mismatches
    missing_files = $missing
    json_files_parsed_before_validation_output = $jsonFiles.Count
    expected_native_counts_match = ($counts.memory_append -eq 8 -and $counts.branch_update -eq 2)
    mathematical_validation_claimed = $false
}
$validation | ConvertTo-Json -Depth 20 | Set-Content -LiteralPath (Join-Path $evidenceRoot 'VALIDATION.json') -Encoding utf8
$lines = @(Get-ChildItem -LiteralPath $authorRoot -Recurse -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object FullName | ForEach-Object {
    $relative = $_.FullName.Substring($authorRoot.Length + 1).Replace('\','/')
    $hash = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    "$hash  $relative"
})
$lines | Set-Content -LiteralPath (Join-Path $authorRoot 'CHECKSUMS.sha256') -Encoding utf8
[ordered]@{ validation=$validation; counts=$counts; checksum_entries=$lines.Count } | ConvertTo-Json -Depth 20
if (-not $ok) { throw 'Operational closeout validation failed; inspect preserved VALIDATION.json.' }

