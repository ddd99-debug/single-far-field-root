$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$authorRoot = Join-Path $taskRoot 'results/c018_topology/T009/authors/B'
$nativeRoot = Join-Path $taskRoot 'memory/c018_topology/T009'
if (-not [StringComparer]::OrdinalIgnoreCase.Equals($PSScriptRoot, $authorRoot)) {
    throw 'Run this existing script from the authorized generation workspace.'
}
$utcReadback = [DateTime]::UtcNow.ToString('o')
$rawAuthorLines = @()
$authorRecords = @()
foreach ($channelFile in (Get-ChildItem -LiteralPath $nativeRoot -Filter '*.jsonl' -File | Sort-Object Name)) {
    foreach ($rawLine in (Get-Content -LiteralPath $channelFile.FullName)) {
        if (-not $rawLine) { continue }
        $item = $rawLine | ConvertFrom-Json
        if (($item.record.role -eq 'C104_AUTHOR_B') -or
            ($item.record.state.role -eq 'C104_AUTHOR_B') -or
            ($item.record.branch_id -eq 'C104_AUTHOR_B_actual_radiation')) {
            $rawAuthorLines += $rawLine
            $authorRecords += $item
        }
    }
}
$rawAuthorLines | Set-Content -LiteralPath (Join-Path $authorRoot 'evidence/NATIVE_MEMORY_B.jsonl') -Encoding utf8
$channelCounts = [ordered]@{}
foreach ($group in ($authorRecords | Group-Object channel | Sort-Object Name)) {
    $channelCounts[$group.Name] = $group.Count
}
$branchCount = @($authorRecords | Where-Object channel -eq 'branch_states').Count
$reads = @(Get-Content -LiteralPath (Join-Path $authorRoot 'READ_LOG.jsonl') | ForEach-Object { $_ | ConvertFrom-Json })
$readCategories = [ordered]@{}
foreach ($group in ($reads | Group-Object category | Sort-Object Name)) { $readCategories[$group.Name] = $group.Count }
$counts = [ordered]@{
    scope = 'C104_AUTHOR_B semantic requests; operational file-I/O calls excluded, not guessed'
    readback_utc = $utcReadback
    native_memory_init = 0
    native_memory_search = 1
    native_memory_append = ($authorRecords.Count - $branchCount)
    native_branch_update = $branchCount
    role_tagged_native_records = $authorRecords.Count
    native_records_by_channel = $channelCounts
    theorem_search_requests = 1
    theorem_search_returned_records = 3
    web_search_requests = 1
    public_retrieval_requests_total = 2
    imported_external_theorems_from_queries = 0
    public_full_sources_downloaded = 0
    private_candidates_uploaded = 0
    mathematical_executable_runs = 0
    exact_symbolic_or_rational_executable_checks = 0
    floating_scattering_runs = 0
    MFS_runs = 0
    collocation_runs = 0
    numerical_optimization_runs = 0
    numerical_continuation_runs = 0
    scans = 0
    large_sweeps = 0
    certificate_replays = 0
    planned_unexecuted_mathematical_tests = 1
    mathematical_computation_errors = 0
    read_command_errors = 2
    model_tests = 0
    new_model_requests = 0
    spawned_descendants = 0
    reviewer_requests = 0
    verifier_service_requests = 0
    pending_owned_requests = 0
    canceled_or_orphaned_owned_requests = 0
    Goal_actions = 0
    Git_actions = 0
    archive_actions = 0
    configuration_actions = 0
    account_actions = 0
    database_actions = 0
    distinct_recorded_source_paths = $reads.Count
    source_read_categories = $readCategories
    current_author_mathematical_exposure_files = 10
    current_reviewer_exposure_files = 0
    additional_shared_native_memory_channels_read_at_closeout = @('branch_states', 'events')
    increment002_read = $false
    increment002_used = $false
}
$counts | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath (Join-Path $authorRoot 'REQUEST_COUNTS.json') -Encoding utf8
$readbackChanges = @()
foreach ($entry in $reads) {
    $sourcePath = Join-Path $taskRoot $entry.path
    $currentHash = (Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($currentHash -ne $entry.sha256) {
        $readbackChanges += [ordered]@{path=$entry.path; read_hash=$entry.sha256; current_hash=$currentHash; category=$entry.category}
    }
}
$jsonValidated = @()
foreach ($jsonFile in (Get-ChildItem -LiteralPath $authorRoot -Filter '*.json' -File -Recurse | Sort-Object FullName)) {
    Get-Content -Raw -LiteralPath $jsonFile.FullName | ConvertFrom-Json | Out-Null
    $jsonValidated += [IO.Path]::GetRelativePath($authorRoot, $jsonFile.FullName).Replace('\','/')
}
$validation = [ordered]@{
    readback_utc = $utcReadback
    nature = 'Operational JSON, source-read hash and output-checksum checks only; not a mathematical computation or proof verification'
    json_files_validated = $jsonValidated
    read_log_entries = $reads.Count
    source_changes_since_recorded_read = $readbackChanges
    current_author_sources_may_change_concurrently = $true
    mathematical_executions = 0
    pending_owned_requests = 0
}
$validation | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath (Join-Path $authorRoot 'evidence/FINAL_VALIDATION.json') -Encoding utf8
$outputFiles = @(Get-ChildItem -LiteralPath $authorRoot -File -Recurse | Where-Object Name -ne 'CHECKSUMS.sha256' | Sort-Object FullName)
$hashLines = foreach ($file in $outputFiles) {
    $relativePath = [IO.Path]::GetRelativePath($authorRoot, $file.FullName).Replace('\','/')
    '{0}  {1}' -f (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant(), $relativePath
}
$hashLines | Set-Content -LiteralPath (Join-Path $authorRoot 'CHECKSUMS.sha256') -Encoding utf8
[ordered]@{
    native_append_calls=$counts.native_memory_append
    native_branch_calls=$branchCount
    role_tagged_native_records=$authorRecords.Count
    source_paths=$reads.Count
    source_changes_since_read=$readbackChanges
    checksum_entries=$hashLines.Count
    validation='completed'
} | ConvertTo-Json -Depth 10
