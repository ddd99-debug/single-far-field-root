$ErrorActionPreference = 'Stop'
$workspaceRoot = [IO.Path]::GetFullPath((Get-Location).Path)
$ownedDir = [IO.Path]::GetFullPath((Join-Path $workspaceRoot 'results/c018_topology/T024/authors/C'))
if (-not $ownedDir.StartsWith($workspaceRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Owned directory outside workspace' }
$manifestPath = Join-Path $workspaceRoot 'INPUT_MANIFEST_C119.json'
$manifest = Get-Content -LiteralPath $manifestPath -Raw | ConvertFrom-Json
$specs = @(
    @('data/c018_topology/T024/refs/USER_TASK.md','FULL'),
    @('data/c018_topology/T024/refs/USER_AUTHORIZATION.md','FULL'),
    @('BOUNDARY_C119.json','FULL'),
    @('INPUT_MANIFEST_C119.json','PARSED_FULL; SELECTED_ENTRY_METADATA_READ; oversized display truncated'),
    @('results/c018_topology/T024/ACTUAL_OBJECT_AND_SPACES.md','FULL'),
    @('.agents/skills/obtain-immediate-conclusions/SKILL.md','FULL; persistence/tools superseded by current user restrictions'),
    @('inputs/c119/C118/RESULT.md','FULL; provenance, not acceptance'),
    @('inputs/c119/C118/RESUME.md','FULL; frozen operational provenance only'),
    @('inputs/c119/C118/RESUME_POST_ARCHIVE004.md','FULL; frozen operational provenance only'),
    @('inputs/c119/C118/topology_T023/ACTUAL_OBJECT_AND_SPACES.md','FULL'),
    @('inputs/c119/C118/topology_T023/FULL_VECTOR_TRIAL_AND_DEFECT.md','FULL'),
    @('inputs/c119/C118/topology_T023/GEOMETRY_CONTROL_AND_NONLINEAR_BUDGET.md','FULL'),
    @('inputs/c119/C118/topology_T023/lead/004_TWO_PRECONDITIONED_TRIALS_COMPARISON.md','FULL'),
    @('inputs/c119/C118/topology_T023/lead/005_IMPLICIT_REMAINDER_RESUMMATION_TEST.md','FULL'),
    @('inputs/c119/C118/topology_T023/lead/006_FINAL_SOURCE_AND_NORM_ADJUDICATION.md','FULL'),
    @('inputs/c119/C118/topology_T023/authors/B/003_CURRENT_COLUMNS_SEED_HIGH_TRIAL.md','FULL'),
    @('inputs/c119/C118/topology_T023/authors/B/005_GENERATED_SOURCE_CORRELATION_TEST.md','FULL'),
    @('inputs/c119/C118/topology_T023/authors/C/002_STRONG_RECOVERY_AND_LEGAL_STEP_BUDGET.md','FULL; untruncated reread'),
    @('inputs/c118/C117/topology_T022/authors/A/009_ACTUAL_ANCHOR_FULL_RESPONSE_TEST.md','FULL; untruncated reread'),
    @('inputs/c118/C117/topology_T022/authors/A/010_ANCHOR_PAIRING_DOUBLE_COMMUTATOR_AND_DEFECT.md','FULL'),
    @('inputs/c118/C117/topology_T022/lead/001_ENDPOINT_COMPARISON_TEST.md','FULL; untruncated reread'),
    @('inputs/c118/C117/topology_T022/lead/002_COMPLETE_NORM_AND_TRANSPORT_TEST.md','FULL'),
    @('inputs/c118/C117/topology_T022/lead/004_NATURAL_NORMALIZED_GEOMETRY_TEST.md','FULL'),
    @('inputs/c117/C116/topology_T021/review_packet001/C112_OFF_ZERO_PDE.md','FULL'),
    @('inputs/c117/C116/topology_T021/review_packet001/C110_CENTER_REPAIR.md','FULL'),
    @('inputs/c108/C095/manuscript/sections/central.tex','FULL'),
    @('inputs/c108/C095/manuscript/appendices/analytic_foundations.tex','PARTIAL_FILE; FULL used proofs lines275-354,736-1201; other headings only'),
    @('inputs/c108/C105/STATEMENT.md','FULL'),
    @('inputs/c108/C105/PROOF.md','PARTIAL_FILE; FULL III.1-7,IV.1-3,V,VII,IX.7-8; no appended certificate execution'),
    @('inputs/c108/C107/CORPUS_INDEX_USAGE.md','FULL; metadata not novelty verdict'),
    @('inputs/c108/C107/C106_NOVELTY_MATRIX.md','FULL; metadata only'),
    @('inputs/c108/C107/REUSE_AND_CORRECTIONS.md','PARTIAL; display truncated; navigation not mathematical premise'),
    @('data/c018_topology/T024/refs/ROOT_ANALYTIC_TEST_001.md','FULL; raw initial chord sign superseded by lead002'),
    @('data/c018_topology/T024/refs/ROOT_ANALYTIC_TEST_002.md','FULL'),
    @('results/c018_topology/T024/lead/001_TRANSPORT_AND_CHORD_SCOPE.md','FULL; L5 sign superseded by lead002'),
    @('results/c018_topology/T024/lead/002_SIGN_REPAIR_TO_CHORD_COMPARISON.md','FULL; correction used'),
    @('results/c018_topology/T024/lead/005_K_COMPATIBILITY_AND_FINITE_TEST.md','FULL; flux check independently reconstructed'),
    @('results/c018_topology/T024/authors/A/003_ACTUAL_SOURCE_STRESS_MOMENTS.md','FULL; read after independent C001/004'),
    @('results/c018_topology/T024/authors/A/004_FORCED_REAL_GEOMETRY_AND_FAILURE_BOUNDARY.md','FULL; comparison only'),
    @('results/c018_topology/T024/authors/B/002_TWO_WIDTH_COMMUTATOR_RANGE_AND_FAILURE.md','FULL; comparison only')
)
$rows = foreach ($spec in $specs) {
    $relativePath = $spec[0]
    $resolved = [IO.Path]::GetFullPath((Join-Path $workspaceRoot $relativePath))
    if (-not $resolved.StartsWith($workspaceRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Input outside workspace' }
    $entry = @($manifest.entries | Where-Object { $_.staged_path -eq $relativePath })
    $hash = (Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant()
    $expected = if ($entry.Count -gt 0) { $entry[0].sha256 } else { $null }
    $matches = if ($null -ne $expected) { $hash -eq $expected } else { $null }
    [ordered]@{
        path=$relativePath; read_scope=$spec[1]; bytes=(Get-Item -LiteralPath $resolved).Length;
        sha256=$hash; expected_manifest_sha256=$expected; manifest_match=$matches;
        binding_scope='Bytes observed at final author binding; hash agreement is not proof acceptance'
    }
}
$mismatches = @($rows | Where-Object { $null -ne $_.manifest_match -and -not $_.manifest_match })
$observedUtc = [DateTime]::UtcNow.ToString('o')
$binding = [ordered]@{
    schema='c119-author-C-read-binding-v1'; observed_utc=$observedUtc;
    manifest_sha256=(Get-FileHash -LiteralPath $manifestPath -Algorithm SHA256).Hash.ToLowerInvariant();
    manifest_baseline=$manifest.baseline; input_count=$rows.Count; mismatch_count=$mismatches.Count;
    read_scope_note='Scope means text read, not complete independent audit of all dependencies'; inputs=$rows
}
$binding | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $ownedDir '009_READ_BINDING.json') -Encoding utf8
$log = @(
    "observed_utc=$observedUtc",
    "input_count=$($rows.Count)",
    "matched_manifest_entries=$(@($rows | Where-Object { $_.manifest_match -eq $true }).Count)",
    "nonmanifest_current_or_skill_entries=$(@($rows | Where-Object { $null -eq $_.manifest_match }).Count)",
    "mismatch_count=$($mismatches.Count)",
    'mathematical_computation=NONE; operations=read-scope SHA256 and output SHA256 only',
    'pending_owned_requests=0; background_processes=0; context close is lead-owned',
    'checksum scope=all files directly in author C directory except CHECKSUMS.sha256 itself'
)
if ($mismatches.Count -gt 0) { $log += $mismatches | ForEach-Object { 'MISMATCH '+$_.path } }
$log | Set-Content -LiteralPath (Join-Path $ownedDir '010_BINDING_LOG.txt') -Encoding utf8
$files = @(Get-ChildItem -LiteralPath $ownedDir -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object Name)
$checks = foreach ($file in $files) { (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$file.Name }
$checks | Set-Content -LiteralPath (Join-Path $ownedDir 'CHECKSUMS.sha256') -Encoding utf8
$log | ForEach-Object { Write-Output $_ }
Write-Output "output_checksum_count=$($files.Count)"
if ($mismatches.Count -gt 0) { throw 'Frozen input byte mismatch; inspect actual log before use' }
