$ErrorActionPreference = 'Stop'
$taskWorkspace = (Get-Location).Path
$taskOutput = Join-Path $taskWorkspace 'results/c018_topology/T024/authors/B'
if ([IO.Path]::GetFullPath($PSScriptRoot) -ne [IO.Path]::GetFullPath($taskOutput)) {
    throw 'Run this preserved script from the generation workspace; output must be author B.'
}
$taskManifest = Get-Content -LiteralPath (Join-Path $taskWorkspace 'INPUT_MANIFEST_C119.json') -Raw | ConvertFrom-Json
$taskSources = @(
 'data/c018_topology/T024/refs/USER_TASK.md',
 'data/c018_topology/T024/refs/USER_AUTHORIZATION.md',
 'BOUNDARY_C119.json',
 'INPUT_MANIFEST_C119.json',
 'results/c018_topology/T024/ACTUAL_OBJECT_AND_SPACES.md',
 'data/c018_topology/T024/refs/ROOT_ANALYTIC_TEST_001.md',
 'results/c018_topology/T024/lead/001_TRANSPORT_AND_CHORD_SCOPE.md',
 'results/c018_topology/T024/lead/002_SIGN_REPAIR_TO_CHORD_COMPARISON.md',
 'results/c018_topology/T024/lead/003_ACTUAL_SECTION_CURVATURE_COMPARISON.md',
 'inputs/c119/C118/RESULT.md',
 'inputs/c119/C118/RESUME.md',
 'inputs/c119/C118/RESUME_POST_ARCHIVE004.md',
 'inputs/c119/C118/topology_T023/ACTUAL_OBJECT_AND_SPACES.md',
 'inputs/c119/C118/topology_T023/FULL_VECTOR_TRIAL_AND_DEFECT.md',
 'inputs/c119/C118/topology_T023/GEOMETRY_CONTROL_AND_NONLINEAR_BUDGET.md',
 'inputs/c119/C118/topology_T023/lead/004_TWO_PRECONDITIONED_TRIALS_COMPARISON.md',
 'inputs/c119/C118/topology_T023/lead/005_IMPLICIT_REMAINDER_RESUMMATION_TEST.md',
 'inputs/c119/C118/topology_T023/lead/006_FINAL_SOURCE_AND_NORM_ADJUDICATION.md',
 'inputs/c119/C118/topology_T023/authors/B/003_CURRENT_COLUMNS_SEED_HIGH_TRIAL.md',
 'inputs/c119/C118/topology_T023/authors/B/005_GENERATED_SOURCE_CORRELATION_TEST.md',
 'inputs/c119/C118/topology_T023/authors/C/002_STRONG_RECOVERY_AND_LEGAL_STEP_BUDGET.md',
 'inputs/c118/C117/topology_T022/lead/001_ENDPOINT_COMPARISON_TEST.md',
 'inputs/c118/C117/topology_T022/lead/002_COMPLETE_NORM_AND_TRANSPORT_TEST.md',
 'inputs/c118/C117/topology_T022/lead/004_NATURAL_NORMALIZED_GEOMETRY_TEST.md',
 'inputs/c118/C117/topology_T022/authors/A/009_ACTUAL_ANCHOR_FULL_RESPONSE_TEST.md',
 'inputs/c118/C117/topology_T022/authors/A/010_ANCHOR_PAIRING_DOUBLE_COMMUTATOR_AND_DEFECT.md',
 'inputs/c108/C095/manuscript/appendices/infinite_inverse.tex',
 'inputs/c108/C095/manuscript/appendices/analytic_foundations.tex',
 'inputs/c108/C105/PROOF.md',
 'inputs/c111/C110/topology_T015/review_packet002/math/CENTER_FRAME_MATH_REPAIR_007.md',
 'inputs/c113/C112/topology_T017/authors/C/OFF_ZERO_FULL_PDE_DERIVATION_002.md',
 'inputs/c108/C107/CORPUS_INDEX_USAGE.md',
 '.agents/skills/obtain-immediate-conclusions/SKILL.md'
)
$taskRecords = foreach ($taskRelative in $taskSources) {
    $taskAbsolute = [IO.Path]::GetFullPath((Join-Path $taskWorkspace $taskRelative))
    if (-not $taskAbsolute.StartsWith($taskWorkspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
        throw 'Source escaped the generation workspace.'
    }
    $taskItem = Get-Item -LiteralPath $taskAbsolute
    $taskHash = (Get-FileHash -LiteralPath $taskAbsolute -Algorithm SHA256).Hash.ToLowerInvariant()
    $taskEntry = @($taskManifest.entries | Where-Object { $_.staged_path -eq $taskRelative })
    $taskExpected = if ($taskEntry.Count -gt 0) { $taskEntry[0].sha256 } else { $null }
    [ordered]@{
        path = $taskRelative
        bytes = $taskItem.Length
        sha256 = $taskHash
        manifest_sha256 = $taskExpected
        manifest_match = if ($null -ne $taskExpected) { $taskHash -eq $taskExpected } else { $null }
        source_commit = if ($taskEntry.Count -gt 0) { $taskEntry[0].source_commit } else { $null }
        scope = 'Read scopes in 005; this hash is a closeout byte observation, not mathematical acceptance.'
    }
}
$taskMismatches = @($taskRecords | Where-Object { $_.manifest_match -eq $false })
$taskBindings = [ordered]@{
    schema = 'C119-T024-author-B-read-source-bindings-v1'
    observed_utc = [DateTimeOffset]::UtcNow.ToString('o')
    private_local_only = $true
    manifest_mismatch_count = $taskMismatches.Count
    entries = @($taskRecords)
}
$taskBindings | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $taskOutput '006_SOURCE_BINDINGS.json') -Encoding utf8
$taskSummary = [ordered]@{
    source_count = $taskRecords.Count
    manifest_bound_count = @($taskRecords | Where-Object { $null -ne $_.manifest_sha256 }).Count
    mismatch_count = $taskMismatches.Count
    mathematical_certificate = $false
    scattering_or_optimization = $false
    output_directory = 'results/c018_topology/T024/authors/B'
}
$taskSummary | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $taskOutput '007_BINDING_LOG.txt') -Encoding utf8
$taskSummary | ConvertTo-Json
if ($taskMismatches.Count -gt 0) { throw 'Frozen source bytes differ from the declared manifest.' }
