$ErrorActionPreference = 'Stop'
$packetRoot = $PSScriptRoot
$workspaceRoot = (Resolve-Path -LiteralPath (Join-Path $packetRoot '../..')).Path
$utf8NoBom = [Text.UTF8Encoding]::new($false)
$sourceNames = @('STATEMENT.md', 'PROOF.md', 'DEPENDENCIES.md')
$packetNames = @('STATEMENT_PACKET_002.md', 'PROOF_PACKET_002.md', 'DEPENDENCIES_PACKET_002.md')
foreach ($name in ($packetNames + @('REVIEW_READY_002.json', 'PACKET_CHECK_002.json', 'FREEZE_002.log'))) {
    if (Test-Path -LiteralPath (Join-Path $packetRoot $name)) { throw "Refusing to overwrite repair freeze artifact: $name" }
}
function Get-ArtifactBinding([string]$relativePath) {
    $path = Join-Path $workspaceRoot $relativePath
    return [ordered]@{
        path = $relativePath
        bytes = (Get-Item -LiteralPath $path).Length
        sha256 = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    }
}
function Assert-Binding($expected, [string]$relativePath) {
    $actual = Get-ArtifactBinding $relativePath
    if ($actual.bytes -ne $expected.bytes -or $actual.sha256 -ne $expected.sha256) {
        throw "Protected bytes changed: $relativePath"
    }
    return [ordered]@{path=$relativePath;bytes=$actual.bytes;sha256=$actual.sha256;unchanged=$true}
}

$baseline = Get-Content -Raw -LiteralPath (Join-Path $packetRoot 'PRE_REPAIR_BINDING_002.json') | ConvertFrom-Json
$preservation = @()
foreach ($item in $baseline.protected_originals) { $preservation += Assert-Binding $item $item.path }
$snapshots = @()
foreach ($item in $baseline.mutable_snapshots) { $snapshots += Assert-Binding $item $item.snapshot }
$actualReturn = Get-Content -Raw -LiteralPath (Join-Path $packetRoot 'review_001/ACTUAL_RESPONSE.json') | ConvertFrom-Json
if ($actualReturn.verdict -ne 'wrong') { throw 'Expected preserved actual wrong return is absent.' }

# The only proof-body edits outside the final embedded statement are in Lemma 7.
$proofPath = Join-Path $packetRoot 'PROOF.md'
$proofText = [IO.File]::ReadAllText($proofPath)
$oldProof = [IO.File]::ReadAllText((Join-Path $packetRoot 'snapshots/pre_repair_002/PROOF.md'))
$lemma1 = '# Lemma 1.'
$lemma7 = '# Lemma 7.'
$oldCore = $oldProof.Substring($oldProof.IndexOf($lemma1), $oldProof.IndexOf($lemma7)-$oldProof.IndexOf($lemma1)).Replace("`r`n", "`n")
$newCore = $proofText.Substring($proofText.IndexOf($lemma1), $proofText.IndexOf($lemma7)-$proofText.IndexOf($lemma1)).Replace("`r`n", "`n")
if ($oldCore -cne $newCore) { throw 'Unintended change to Lemmas 1-6.' }

$statementText = [IO.File]::ReadAllText((Join-Path $packetRoot 'STATEMENT.md'))
$oldStatement = [IO.File]::ReadAllText((Join-Path $packetRoot 'snapshots/pre_repair_002/STATEMENT.md'))
$generalStart = '## Fixed physical and reference data'
$specialStart = '## An actual nonconfocal family paying the threshold at multiplicity at least three'
$oldGeneral = $oldStatement.Substring($oldStatement.IndexOf($generalStart), $oldStatement.IndexOf($specialStart)-$oldStatement.IndexOf($generalStart)).Replace("`r`n", "`n")
$newGeneral = $statementText.Substring($statementText.IndexOf($generalStart), $statementText.IndexOf($specialStart)-$statementText.IndexOf($generalStart)).Replace("`r`n", "`n")
if ($oldGeneral -cne $newGeneral) { throw 'Unintended change to general confocal statement.' }

$beginMarker = '<!-- BEGIN COMPLETE MATHEMATICAL STATEMENT -->'
$endMarker = '<!-- END COMPLETE MATHEMATICAL STATEMENT -->'
$beginAt = $proofText.IndexOf($beginMarker)
$endAt = $proofText.IndexOf($endMarker)
if ($beginAt -lt 0 -or $endAt -le $beginAt -or $proofText.LastIndexOf($beginMarker) -ne $beginAt -or $proofText.LastIndexOf($endMarker) -ne $endAt) { throw 'Statement embedding markers are missing or ambiguous.' }
$proofText = $proofText.Substring(0, $beginAt+$beginMarker.Length) + "`n" + $statementText + "`n" + $proofText.Substring($endAt)
[IO.File]::WriteAllText($proofPath, $proofText, $utf8NoBom)
$embeddedStart = $proofText.IndexOf($beginMarker)+$beginMarker.Length
$embeddedEnd = $proofText.IndexOf($endMarker)
$embeddedText = $proofText.Substring($embeddedStart, $embeddedEnd-$embeddedStart)
if ($embeddedText -cne ("`n"+$statementText+"`n")) { throw 'Complete revised statement embedding mismatch.' }

for ($i=0; $i -lt $sourceNames.Count; $i++) {
    Copy-Item -LiteralPath (Join-Path $packetRoot $sourceNames[$i]) -Destination (Join-Path $packetRoot $packetNames[$i])
}
Copy-Item -LiteralPath $proofPath -Destination (Join-Path $packetRoot 'blueprint.md')
$packetFiles = @($packetNames | ForEach-Object { Get-ArtifactBinding "results/c137/$_" })
$checks = @()
for ($i=0; $i -lt $sourceNames.Count; $i++) {
    $source = Get-ArtifactBinding "results/c137/$($sourceNames[$i])"
    $matches = $source.sha256 -eq $packetFiles[$i].sha256 -and $source.bytes -eq $packetFiles[$i].bytes
    if (-not $matches) { throw 'Source and frozen packet differ.' }
    $checks += [ordered]@{source=$source.path;packet=$packetFiles[$i].path;byte_identical=$matches}
}
$originalInput = Get-ArtifactBinding 'data/c137.md'
$savedInput = Get-ArtifactBinding 'results/c137/ORIGINAL_TASK.md'
if ($originalInput.sha256 -ne $savedInput.sha256) { throw 'Original input changed.' }
$blueprint = Get-ArtifactBinding 'results/c137/blueprint.md'
if ($blueprint.sha256 -ne $packetFiles[1].sha256) { throw 'Working blueprint mismatch.' }
foreach ($item in $baseline.protected_originals) { $null = Assert-Binding $item $item.path }

$frozenAt = [DateTime]::UtcNow.ToString('o')
$reviewHistory = [ordered]@{
    packet_id='packet001'
    actual_verdict='wrong'
    native_run_id='20261015T034829Z_009ff7db7299'
    actual_response_path='results/c137/review_001/ACTUAL_RESPONSE.json'
    native_return_binding_path='results/c137/review_001/NATIVE_RETURN_BINDING.json'
    files_preserved=$true
    no_subtheorem_acceptance_inherited=$true
}
$state = [ordered]@{
    problem_id='c137'; run_id='C137_20261015T031630Z'; RH_MODE='RETHLAS_ONLY'; HISTORY_VISIBILITY='V2_FULL_HISTORY'
    T0_utc='2026-10-15T03:16:30.3391200Z'; new_request_freeze_utc='2026-10-15T06:06:30Z'; hard_stop_utc='2026-10-15T07:16:30.3391200Z'
    author_freeze_utc=$frozenAt; packet_id='packet002'; terminal_verdict='CHECKPOINT'
    author_stage='FROZEN_COMPLETE_REPAIRED_LOCAL_CANDIDATE_HANDOFF'
    requested_model='gpt-6-astra'; requested_reasoning_effort='ultra'; requested_service_tier='priority'; independently_exposed_backend_identity='UNKNOWN'
    source_estimate='REPAIRED_AUTHOR_CANDIDATE_PENDING_SECOND_ACTUAL_RETURN'
    original_plane_exclusion='REPAIRED_AUTHOR_CANDIDATE_WITHIN_PAID_SCOPE_PENDING_SECOND_ACTUAL_RETURN'
    nonconfocal_multiple_resonance='REPAIRED_AUTHOR_CANDIDATE_WITH_EXPLICIT_POSITIVE_INTERVAL_PENDING_SECOND_ACTUAL_RETURN'
    special_reference_normalization=[ordered]@{c=0;alpha_1=0;alpha_2=0;alpha_3=0;s_minus='rho^2';s_plus='4rho^2'}
    reference_kernel='FULL_COMPLEX_DIMENSION_3; NORMALIZED_K0=DELTA_S2; P0=(z+2)^3; PENDING_SECOND_REVIEW'
    actual_kernel='ENTIRE_E_F; DIMENSION_AT_LEAST_3_ON_CALIBRATED_FAMILY; PENDING_SECOND_REVIEW'
    general_confocal_parameters='UNCHANGED_ARBITRARY_ORIGINAL_PARAMETERS'
    general_N='OPEN'; general_CB='OPEN'
    first_open_arrow='For an arbitrary original admissible strictly nested pair outside the paid neighborhood, exclude e in its entire Dirichlet shell kernel with S_+ partial_nu+ e = p throughout D_+.'
    threshold_evidence='SYMBOLIC_FIXED_REFERENCE_FORMULA; UNEVALUATED; REPAIRED_CANDIDATE_PENDING_SECOND_REVIEW'
    exterior_inverse_evidence='FIXED_REFERENCE_FULL_DTN_INVERSE_FINITE_BY_INCLUDED_ARGUMENT; NORM_UNEVALUATED; PENDING_SECOND_REVIEW'
    numerical_certificate=$false; mathematical_computation_run=$false; formalization='NOT_RUN; NO_LEAN_CLAIM'
    independent_verification='PACKET002_PENDING_SECOND_ACTUAL_INDEPENDENT_RETURN'
    current_packet_actual_verdict=$null; previous_actual_reviews=@($reviewHistory)
    verification_scheduling_reserve_seconds=3600; installed_service_effective_timeout_seconds=$null
    installed_service_effective_timeout_status='NOT_INDEPENDENTLY_EXPOSED'; author_changed_service_timeout=$false
    author_verifier_submissions=0; author_subagents=0; author_horizon_runs=0; author_git_operations=0; author_goal_operations=0
    native_memory_init='REJECTED_ONCE; NO_RETRY_OR_BYPASS'; native_theorem_search='REJECTED_ONCE; NO_RETRY_OR_BYPASS'
    ordinary_math_artifact_fallback='EXPLICIT_USER_AUTHORIZATION'; publication_owner='OUTER_COORDINATOR'
    repair_report='results/c137/REPAIR_002.md'; immutable_packet_files=$packetFiles
    pre_repair_binding='results/c137/PRE_REPAIR_BINDING_002.json'; protected_originals_unchanged=$true
    done_when_author_assessment=[ordered]@{whole_actual_kernel_source_estimate_candidate=$true;original_plane_response_bound_candidate=$true;positive_nonzero_deformation_interval_candidate=$true;actual_nonconfocal_multiplicity_at_least_three_candidate=$true;independent_acceptance_received=$false;general_CB_completed=$false}
}
[IO.File]::WriteAllText((Join-Path $packetRoot 'STATE_DELTA.json'), ($state|ConvertTo-Json -Depth 12)+"`n", $utf8NoBom)
$checkReport = [ordered]@{
    checked_at_utc=$frozenAt; packet_id='packet002'; evidence='PROVENANCE_AND_SCOPE_CHECKS_ONLY; NOT_MATHEMATICAL_ACCEPTANCE'
    source_packet_checks=$checks; entire_revised_statement_embedded_exactly=$true
    original_input_byte_identical=$true; working_blueprint_byte_identical=$true
    lemmas_1_through_6_text_unchanged_except_line_endings=$true; general_confocal_statement_unchanged_except_line_endings=$true
    protected_originals=$preservation; pre_repair_snapshots=$snapshots; all_checks_passed=$true
}
[IO.File]::WriteAllText((Join-Path $packetRoot 'PACKET_CHECK_002.json'), ($checkReport|ConvertTo-Json -Depth 12)+"`n", $utf8NoBom)
$ready = [ordered]@{
    problem_id='c137'; run_id='C137_20261015T031630Z'; packet_id='packet002'; frozen_at_utc=$frozenAt
    status='READY_FOR_SECOND_INDEPENDENT_NATIVE_REVIEW'; evidence_level='REPAIRED_AUTHOR_CANDIDATE; PENDING_SECOND_ACTUAL_RETURN'; candidate_complete=$true
    files=$packetFiles
    statement_path='results/c137/STATEMENT_PACKET_002.md'; proof_path='results/c137/PROOF_PACKET_002.md'; dependencies_path='results/c137/DEPENDENCIES_PACKET_002.md'
    original_complete_input_path='results/c137/ORIGINAL_TASK.md'; blueprint_path='results/c137/blueprint.md'
    repair_report=(Get-ArtifactBinding 'results/c137/REPAIR_002.md'); preservation_binding=(Get-ArtifactBinding 'results/c137/PRE_REPAIR_BINDING_002.json')
    previous_actual_review=$reviewHistory; original_review_ready_preserved=$true; no_subtheorem_acceptance_inherited=$true
    submission_owner='OUTER_COORDINATOR_SINGLE_WRITER'; author_must_not_submit=$true; existing_verifier='8092 API; outer coordinator only'; max_inflight_native_verifications=1
    verification_scheduling_reserve_seconds=3600; installed_service_effective_timeout_seconds=$null; installed_service_effective_timeout_status='NOT_INDEPENDENTLY_EXPOSED'; author_changed_service_timeout=$false
    timeout_metadata_clarification='3600 seconds is the run scheduling reserve, not an independently exposed effective installed-service timeout. Original packet001 metadata is preserved; see REPAIR_002.md.'
    requested_model='gpt-6-astra'; requested_reasoning_effort='ultra'; requested_service_tier='priority'; backend_identity='UNKNOWN'
    T0_utc='2026-10-15T03:16:30.3391200Z'; new_request_freeze_utc='2026-10-15T06:06:30Z'; hard_stop_utc='2026-10-15T07:16:30.3391200Z'
    scope='Complete quantitative local source/physical certificate plus a paid actual nonconfocal at-least-threefold resonant family with explicitly zero special confocal parameters; not general N/CB.'
    symbolic_constants='M_ext and kernel/geometry constants have included definitions and finiteness arguments; symbolic and unevaluated.'
    numerical_certificate=$false; lean_claim=$false; general_N='OPEN'; general_CB='OPEN'
    immutable_policy='Do not alter any packet001/review_001/original REVIEW_READY.json bytes or these new packet002 bytes. A later repair requires another numbered packet.'
}
[IO.File]::WriteAllText((Join-Path $packetRoot 'FREEZE_002.log'), "Frozen at $frozenAt`nComplete repaired packet002 pending a second actual independent return.`nActual packet001 verdict wrong preserved.`nNo author verifier submission.`nAll source, embedding, scope, snapshot and protected-byte checks passed.`n"+($packetFiles|ConvertTo-Json -Depth 8)+"`n", $utf8NoBom)
[IO.File]::WriteAllText((Join-Path $packetRoot 'REVIEW_READY_002.json'), ($ready|ConvertTo-Json -Depth 12)+"`n", $utf8NoBom)
$checksumPath = Join-Path $packetRoot 'CHECKSUMS.sha256'
$checksumLines = foreach ($artifact in (Get-ChildItem -LiteralPath $packetRoot -File -Recurse | Sort-Object FullName)) {
    if ($artifact.FullName -eq $checksumPath) { continue }
    $relativeName = $artifact.FullName.Substring($packetRoot.Length+1).Replace('\','/')
    $digest = (Get-FileHash -LiteralPath $artifact.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    "$digest  $relativeName"
}
[IO.File]::WriteAllText($checksumPath, ($checksumLines -join "`n")+"`n", $utf8NoBom)
$ready | ConvertTo-Json -Depth 12
