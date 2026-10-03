$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$resumedRoot = Join-Path $taskRoot 'results/c018_topology/T009/authors/B/monopole_006'
$parentRoot = Join-Path $taskRoot 'results/c018_topology/T009/authors/B'
if (-not [StringComparer]::OrdinalIgnoreCase.Equals($PSScriptRoot,$resumedRoot)) { throw 'Run from the authorized generation workspace.' }
$sourceSpecs = @(
    @('inputs/c104_increment_001/ROOT_MONOPOLE_TEST_002.md','full','current_root_input'),
    @('inputs/c104_increment_001/ROOT_MONOPOLE_LIMIT_ADDENDUM_003.md','full','current_root_input'),
    @('results/c018_topology/T009/lead/MONOPOLE_LOAD_DRAFT_007.md','full','current_lead_author_exposure'),
    @('.agents/skills/direct-proving/SKILL.md','full','local_skill'),
    @('.agents/skills/construct-counterexamples/SKILL.md','full','local_skill'),
    @('inputs/c104_increment_001/C103_CENTER_SIGN_CHECK.md','full_reread','historical_source'),
    @('inputs/c104/continuation_102/topology_T007/authors/A/CENTERED_TAIL_TEST.md','full_reread','historical_source'),
    @('inputs/c104/continuation_102/topology_T007/authors/B/SOURCE_SPECIFIC_LOCAL_ESTIMATE.md','full_reread','historical_source'),
    @('inputs/c104/continuation_103/topology_T008/authors/B/PHASE_CONSTANT_ROW_ADDENDUM.md','full_reread','historical_source'),
    @('inputs/c104/continuation_103/topology_T008/authors/B/ACTUAL_POSITIVE_PHASE_TEST.md','targeted_rg_excerpts_previously_full_read','historical_source'),
    @('inputs/c104/C095_v003/manuscript/appendices/infinite_inverse.tex','exact_seed_real_equation_Hilbert_inverse_controls_sections_reread','historical_source'),
    @('inputs/c104/C095_v003/manuscript/appendices/analytic_foundations.tex','normal_projection_inverse_iteration_sections_reread','historical_source'),
    @('inputs/c104/C095_v003/manuscript/sections/central.tex','full_reread','historical_source'),
    @('inputs/c104/continuation_103/PROOF.md','prior_full_read_math_body_reread_lemma1_and_forward_sections','historical_source')
)
$utcReadback = [DateTime]::UtcNow.ToString('o')
$sourceLines = foreach ($spec in $sourceSpecs) {
    $sourcePath = Join-Path $taskRoot $spec[0]
    [ordered]@{path=$spec[0];read_status=$spec[1];category=$spec[2];sha256=(Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant();bytes=(Get-Item -LiteralPath $sourcePath).Length;hash_observed_utc=$utcReadback} | ConvertTo-Json -Compress
}
$sourceLines | Set-Content -LiteralPath (Join-Path $resumedRoot 'READ_LOG.jsonl') -Encoding utf8
$parentHashLines = @(Get-Content -LiteralPath (Join-Path $parentRoot 'CHECKSUMS.sha256'))
$parentFailures = @()
foreach ($line in $parentHashLines) {
    $pair = $line -split '  ',2
    if ($pair.Count -ne 2) { throw 'Malformed preserved parent checksum entry.' }
    $actualHash = (Get-FileHash -LiteralPath (Join-Path $parentRoot $pair[1]) -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actualHash -ne $pair[0]) { $parentFailures += $pair[1] }
}
if ($parentFailures.Count) { throw ('Preserved parent changed: ' + ($parentFailures -join ', ')) }
$nativeStart = [DateTimeOffset]::Parse('2026-10-03T11:33:28Z')
$nativeLines = @()
$nativeRecords = @()
foreach ($file in (Get-ChildItem -LiteralPath (Join-Path $taskRoot 'memory/c018_topology/T009') -Filter '*.jsonl' -File | Sort-Object Name)) {
    foreach ($line in (Get-Content -LiteralPath $file.FullName)) {
        if (-not $line) { continue }
        $entry = $line | ConvertFrom-Json
        $owned = ($entry.record.role -eq 'C104_AUTHOR_B') -or ($entry.record.state.role -eq 'C104_AUTHOR_B') -or ($entry.record.branch_id -eq 'C104_AUTHOR_B_actual_radiation')
        if (-not $owned) { continue }
        if ($line -notmatch '"timestamp_utc"\s*:\s*"([^"]+)"') { throw 'Missing native timestamp.' }
        $stamp = [DateTimeOffset]::Parse($Matches[1])
        if ($stamp -ge $nativeStart) { $nativeLines += $line; $nativeRecords += $entry }
    }
}
$nativeLines | Set-Content -LiteralPath (Join-Path $resumedRoot 'NATIVE_MEMORY_RESUMED.jsonl') -Encoding utf8
$channels = [ordered]@{}
foreach ($group in ($nativeRecords | Group-Object channel | Sort-Object Name)) { $channels[$group.Name]=$group.Count }
$branchCount = @($nativeRecords | Where-Object channel -eq 'branch_states').Count
Get-Content -Raw -LiteralPath (Join-Path $resumedRoot 'STATE_DELTA.json') | ConvertFrom-Json | Out-Null
$integrity = [ordered]@{
    readback_utc=$utcReadback
    scope='Operational integrity only; not proof verification or mathematical execution'
    parent_checksum_entries=$parentHashLines.Count
    parent_checksum_mismatches=$parentFailures.Count
    parent_checksum_file_sha256=(Get-FileHash -LiteralPath (Join-Path $parentRoot 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant()
    source_paths=$sourceSpecs.Count
    new_current_mathematical_file_exposures=3
    resumed_native_records=$nativeRecords.Count
    resumed_native_channels=$channels
    resumed_memory_append=($nativeRecords.Count-$branchCount)
    resumed_branch_update=$branchCount
    memory_init=0
    new_public_queries=0
    new_memory_searches=0
    mathematical_executions=0
    numerical_executions=0
    reviewer_requests=0
    verifier_service_requests=0
    descendants=0
    pending_owned_requests=0
    new_read_command_errors=0
    parent_read_command_errors_preserved=2
    final_author_index='FINAL_RESULT.md'
    verification='NOT_SUBMITTED'
}
$integrity | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $resumedRoot 'INTEGRITY.json') -Encoding utf8
$summary = [ordered]@{parent_entries=$parentHashLines.Count;parent_mismatches=$parentFailures.Count;source_paths=$sourceSpecs.Count;resumed_memory_append=$integrity.resumed_memory_append;resumed_branch_update=$branchCount;pending=0;mathematical_executions=0}
$summaryText = $summary | ConvertTo-Json
$summaryText | Set-Content -LiteralPath (Join-Path $resumedRoot 'FINALIZE_003.stdout.txt') -Encoding utf8
$hashLines = foreach ($file in (Get-ChildItem -LiteralPath $resumedRoot -File | Where-Object Name -ne 'CHECKSUMS.sha256' | Sort-Object Name)) {
    '{0}  {1}' -f (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant(), $file.Name
}
$hashLines | Set-Content -LiteralPath (Join-Path $resumedRoot 'CHECKSUMS.sha256') -Encoding utf8
$summaryText
