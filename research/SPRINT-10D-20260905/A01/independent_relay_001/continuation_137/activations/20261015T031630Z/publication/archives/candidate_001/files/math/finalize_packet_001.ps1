$ErrorActionPreference = 'Stop'
$packetRoot = $PSScriptRoot
$utf8NoBom = New-Object System.Text.UTF8Encoding($false)
$packetNames = @('STATEMENT_PACKET_001.md', 'PROOF_PACKET_001.md', 'DEPENDENCIES_PACKET_001.md')
foreach ($packetName in $packetNames) {
    if (Test-Path -LiteralPath (Join-Path $packetRoot $packetName)) {
        throw "Immutable packet already exists: $packetName. Do not overwrite."
    }
}

# Embed the complete mathematical statement in the final theorem section.
# The original operational input remains a separate byte-preserved artifact.
$proofPath = Join-Path $packetRoot 'PROOF.md'
$statementText = [IO.File]::ReadAllText((Join-Path $packetRoot 'STATEMENT.md'))
$proofText = [IO.File]::ReadAllText($proofPath)
$oldStatement = 'All assertions, hypotheses, constants and quantifiers in STATEMENT.md hold: (S) for the entire actual kernel under the fixed-reference bounds; (P) for the original unit-plane response independently of equal data; (C) with the positive symbolic delta_*; and the actual nonconfocal family at every 0<|t|<=t_* with dim_C E_Ft>=3 and product at most 1/4. These assertions apply to the exact full fields, two correlated material-normal sources, all multiplicities, high angular tails and the whole fluid shell. They do not assert general N or CB.'
if (-not $proofText.Contains($oldStatement)) {
    throw 'Expected pre-freeze full-statement insertion point is absent.'
}
$proofText = $proofText.Replace($oldStatement, "<!-- BEGIN COMPLETE MATHEMATICAL STATEMENT -->`n" + $statementText + "`n<!-- END COMPLETE MATHEMATICAL STATEMENT -->")
[IO.File]::WriteAllText($proofPath, $proofText, $utf8NoBom)

$sourceNames = @('STATEMENT.md', 'PROOF.md', 'DEPENDENCIES.md')
for ($packetIndex = 0; $packetIndex -lt $sourceNames.Count; $packetIndex++) {
    Copy-Item -LiteralPath (Join-Path $packetRoot $sourceNames[$packetIndex]) -Destination (Join-Path $packetRoot $packetNames[$packetIndex])
}
Copy-Item -LiteralPath $proofPath -Destination (Join-Path $packetRoot 'blueprint.md')

$frozenAt = [DateTime]::UtcNow.ToString('o')
$packetFiles = @()
foreach ($packetName in $packetNames) {
    $packetPath = Join-Path $packetRoot $packetName
    $packetFiles += [ordered]@{
        path = "results/c137/$packetName"
        bytes = (Get-Item -LiteralPath $packetPath).Length
        sha256 = (Get-FileHash -LiteralPath $packetPath -Algorithm SHA256).Hash.ToLowerInvariant()
    }
}

$state = [ordered]@{
    problem_id = 'c137'
    run_id = 'C137_20261015T031630Z'
    RH_MODE = 'RETHLAS_ONLY'
    HISTORY_VISIBILITY = 'V2_FULL_HISTORY'
    T0_utc = '2026-10-15T03:16:30.3391200Z'
    new_request_freeze_utc = '2026-10-15T06:06:30Z'
    hard_stop_utc = '2026-10-15T07:16:30.3391200Z'
    author_freeze_utc = $frozenAt
    requested_model = 'gpt-6-astra'
    requested_reasoning_effort = 'ultra'
    requested_service_tier = 'priority'
    independently_exposed_backend_identity = 'UNKNOWN'
    terminal_verdict = 'CHECKPOINT'
    author_stage = 'FROZEN_COMPLETE_LOCAL_CANDIDATE_HANDOFF'
    source_estimate = 'AUTHOR_CANDIDATE_COMPLETE'
    original_plane_exclusion = 'AUTHOR_CANDIDATE_COMPLETE_WITHIN_PAID_SCOPE'
    nonconfocal_multiple_resonance = 'AUTHOR_CANDIDATE_COMPLETE_WITH_EXPLICIT_POSITIVE_PARAMETER_INTERVAL'
    reference_kernel = 'EXACTLY_COMPLEX_DIMENSION_3; FULL_KERNEL; P0=(z+2)^3'
    actual_kernel = 'ENTIRE_E_F; DIMENSION_AT_LEAST_3_ON_CALIBRATED_FAMILY'
    general_N = 'OPEN'
    general_CB = 'OPEN'
    first_open_arrow = 'For an arbitrary original admissible strictly nested pair outside the paid neighborhood, exclude e in its entire Dirichlet shell kernel with S_+ partial_nu+ e = p throughout D_+.'
    threshold_evidence = 'STRICTLY_POSITIVE_SYMBOLIC_REFERENCE_CONSTANT_FORMULA; UNEVALUATED'
    exterior_inverse_evidence = 'FIXED_REFERENCE_FULL_DTN_INVERSE_PROVED_FINITE; NORM_UNEVALUATED'
    numerical_certificate = $false
    mathematical_computation_run = $false
    formalization = 'NOT_RUN; NO_LEAN_CLAIM'
    independent_verification = 'PENDING_OUTER_COORDINATOR_SUBMISSION'
    new_actual_verdict = $null
    author_verifier_submissions = 0
    author_subagents = 0
    author_horizon_runs = 0
    native_memory_init = 'REJECTED_ONCE; NO_BYPASS'
    native_theorem_search = 'REJECTED_ONCE; NO_BYPASS'
    ordinary_math_artifact_fallback = 'EXPLICIT_USER_AUTHORIZATION'
    publication_owner = 'OUTER_COORDINATOR'
    author_git_operations = 0
    author_goal_operations = 0
    immutable_packet_files = $packetFiles
    done_when_author_assessment = [ordered]@{
        whole_actual_kernel_source_estimate = $true
        independent_original_plane_response_bound = $true
        explicit_positive_nonzero_deformation_range = $true
        actual_nonconfocal_multiplicity_at_least_three = $true
        independent_acceptance_received = $false
        general_CB_completed = $false
    }
}
[IO.File]::WriteAllText((Join-Path $packetRoot 'STATE_DELTA.json'), ($state | ConvertTo-Json -Depth 12) + "`n", $utf8NoBom)

$ready = [ordered]@{
    problem_id = 'c137'
    packet_id = 'packet001'
    status = 'READY_FOR_INDEPENDENT_NATIVE_REVIEW'
    frozen_at_utc = $frozenAt
    evidence_level = 'AUTHOR_CANDIDATE; NO_NEW_ACTUAL_VERDICT'
    candidate_complete = $true
    files = $packetFiles
    statement_path = 'results/c137/STATEMENT_PACKET_001.md'
    proof_path = 'results/c137/PROOF_PACKET_001.md'
    dependencies_path = 'results/c137/DEPENDENCIES_PACKET_001.md'
    original_complete_input_path = 'results/c137/ORIGINAL_TASK.md'
    blueprint_path = 'results/c137/blueprint.md'
    submission_owner = 'OUTER_COORDINATOR_SINGLE_WRITER'
    author_must_not_submit = $true
    existing_verifier = '8092 API; outer coordinator only'
    native_timeout_seconds = 3600
    max_inflight_native_verifications = 1
    requested_model = 'gpt-6-astra'
    requested_reasoning_effort = 'ultra'
    requested_service_tier = 'priority'
    backend_identity = 'UNKNOWN_UNLESS_SERVICE_INDEPENDENTLY_EXPOSES_IT'
    scope = 'Complete quantitative local source/physical certificate plus a paid actual nonconfocal at-least-threefold resonant family; not general N/CB.'
    symbolic_constants = 'M_ext and kernel/geometry constants are precisely defined and proved finite, not numerically evaluated.'
    immutable_policy = 'Do not alter these packet bytes. Any repaired submission must be a new numbered packet.'
}
[IO.File]::WriteAllText((Join-Path $packetRoot 'REVIEW_READY.json'), ($ready | ConvertTo-Json -Depth 12) + "`n", $utf8NoBom)

$checks = @()
for ($packetIndex = 0; $packetIndex -lt $sourceNames.Count; $packetIndex++) {
    $sourceHash = (Get-FileHash -LiteralPath (Join-Path $packetRoot $sourceNames[$packetIndex]) -Algorithm SHA256).Hash.ToLowerInvariant()
    $checks += [ordered]@{ source=$sourceNames[$packetIndex]; packet=$packetNames[$packetIndex]; byte_identical=($sourceHash -eq $packetFiles[$packetIndex].sha256) }
}
$inputHash = (Get-FileHash -LiteralPath (Join-Path $packetRoot '../../data/c137.md') -Algorithm SHA256).Hash.ToLowerInvariant()
$savedInputHash = (Get-FileHash -LiteralPath (Join-Path $packetRoot 'ORIGINAL_TASK.md') -Algorithm SHA256).Hash.ToLowerInvariant()
$checks += [ordered]@{ source='data/c137.md'; packet='ORIGINAL_TASK.md'; byte_identical=($inputHash -eq $savedInputHash) }
$checks += [ordered]@{ source='PROOF_PACKET_001.md'; packet='blueprint.md'; byte_identical=($packetFiles[1].sha256 -eq (Get-FileHash -LiteralPath (Join-Path $packetRoot 'blueprint.md') -Algorithm SHA256).Hash.ToLowerInvariant()) }
if (@($checks | Where-Object { -not $_.byte_identical }).Count -gt 0) { throw 'Packet byte check failed.' }
[IO.File]::WriteAllText((Join-Path $packetRoot 'PACKET_CHECK_001.json'), ($checks | ConvertTo-Json -Depth 8) + "`n", $utf8NoBom)

$logText = "Frozen at $frozenAt`nNo verifier submitted by the author.`n" + (($packetFiles | ConvertTo-Json -Depth 8)) + "`nAll source/packet, original-input and blueprint byte checks passed.`n"
[IO.File]::WriteAllText((Join-Path $packetRoot 'FREEZE_001.log'), $logText, $utf8NoBom)
$checksumLines = foreach ($artifact in (Get-ChildItem -LiteralPath $packetRoot -File -Recurse | Sort-Object FullName)) {
    if ($artifact.Name -eq 'CHECKSUMS.sha256') { continue }
    $relativeName = $artifact.FullName.Substring($packetRoot.Length + 1).Replace('\','/')
    $digest = (Get-FileHash -LiteralPath $artifact.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    "$digest  $relativeName"
}
[IO.File]::WriteAllText((Join-Path $packetRoot 'CHECKSUMS.sha256'), (($checksumLines -join "`n") + "`n"), $utf8NoBom)
$ready | ConvertTo-Json -Depth 12
