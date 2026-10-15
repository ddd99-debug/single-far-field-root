$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$resultDir = Join-Path $workspace 'results/c138'
$utf8 = New-Object System.Text.UTF8Encoding($false)
$newNames = @('ACCEPTANCE.json','DECISION.json','RESULT_INDEX.md','RESULT_INDEX.json','STATE_DELTA.json','RESULT.md','blueprint_verified.md','ACCEPTED_OBJECTS_BINDING.json','ACCEPTED_OBJECTS.sha256','CLOSEOUT_EVIDENCE_CHECK.json','FINAL_DOSSIER_BINDING.json','CHECKSUMS.sha256')
foreach ($name in $newNames) {
    if (Test-Path -LiteralPath (Join-Path $resultDir $name)) { throw "Existing artifact preserved: $name" }
}
function Write-NewJson($name, $value) {
    $path = Join-Path $resultDir $name
    if (Test-Path -LiteralPath $path) { throw "Refusing overwrite: $name" }
    [System.IO.File]::WriteAllText($path, ($value | ConvertTo-Json -Depth 16) + "`n", $utf8)
}
function File-Record($relativePath) {
    $absolutePath = Join-Path $workspace $relativePath
    [ordered]@{path=$relativePath.Replace('\','/');bytes=(Get-Item -LiteralPath $absolutePath).Length;sha256=(Get-FileHash -LiteralPath $absolutePath -Algorithm SHA256).Hash.ToLowerInvariant()}
}
$expected = [ordered]@{
    'results/c138/STATEMENT_PACKET_001.md'='6137ec5b92f79eeeb28d51deb0fb99ee4ab556e69043ba7a322762aa02fda7cc'
    'results/c138/PROOF_PACKET_001.md'='6fd1dc3cc48cf400c0e66e8fe6f14358fb47c9016987279a136274cb925255a4'
    'results/c138/DEPENDENCIES_PACKET_001.md'='151b5c6f9feeb4380b19981c2d15533a78564412c30eb4eb210e755402e1d990'
    'results/c138/STATEMENT_PACKET_002.md'='4df7710f1c3388b1d50f8fd613899ecca5793bb3161eb619b71c05f1417cba52'
    'results/c138/PROOF_PACKET_002.md'='07160da7b0e4de73b6176d5bddda194389a9e5d4a0ef2e7cca6e8af35badeb9c'
    'results/c138/DEPENDENCIES_PACKET_002.md'='986d19086794e31ae0119ebc195598a86661a140a4cf287e855a07169f07dfdf'
    'results/c138/review_002/REQUEST.json'='e60770d6027939447eba87e4f7bdebf6a562c06f1de3be0660e7bd0139fc55cb'
    'results/c138/review_002/ACTUAL_RESPONSE.json'='aa2bb4faf233d243516229a6ae13a9d1343c974d8062c10abf81dce51229239d'
    'results/c138/review_002/NATIVE_VERIFICATION.json'='5f6b0b217459b911655fae856227dafc49e7327a18a4cbdcdb6f365a59a5fe3b'
    'results/c138/review_001/ACTUAL_RESPONSE.json'='4ac15e05aa549dad901442496e6469505678036ece60d7da76a962cbd78feb30'
    'data/c138.refs/C059_S.md'='2817cfe8f1eae4928b4462a44939ce5a32795bda9532db29654f3c8bdef8780a'
    'data/c138.refs/C059_P.md'='21aded9459babc1f89dfe2ec16436cddbfc14f5b497980458fa635b9c4bdff93'
    'data/c138.refs/C059_P_BODY.md'='b30accf8c6d5b25cfd5410b40ad9b8b468cf295c9ac23fc62f38db0cca2b2454'
    'results/c138/TASK.md'='e3274f232208331fc670522e5f3209dd30508194f238e5893d99680048b0f7fa'
}
$checks = foreach ($path in $expected.Keys) {
    $record = File-Record $path
    if ($record.sha256 -ne $expected[$path]) { throw "Hash mismatch: $path" }
    [ordered]@{path=$path;bytes=$record.bytes;sha256=$record.sha256;expected_match=$true}
}
$response = Get-Content -LiteralPath (Join-Path $resultDir 'review_002/ACTUAL_RESPONSE.json') -Raw | ConvertFrom-Json
$native = Get-Content -LiteralPath (Join-Path $resultDir 'review_002/NATIVE_VERIFICATION.json') -Raw | ConvertFrom-Json
if ($response.verdict -ne 'correct' -or @($response.verification_report.critical_errors).Count -ne 0 -or @($response.verification_report.gaps).Count -ne 0) { throw 'Unexpected actual review verdict' }
if ($response.verdict -ne $native.verdict -or $response.verification_report.summary -cne $native.verification_report.summary -or @($native.verification_report.critical_errors).Count -ne 0 -or @($native.verification_report.gaps).Count -ne 0) { throw 'Native/API semantic mismatch' }
$request = Get-Content -LiteralPath (Join-Path $resultDir 'review_002/REQUEST.json') -Raw | ConvertFrom-Json
$statementText = [System.IO.File]::ReadAllText((Join-Path $resultDir 'STATEMENT_PACKET_002.md'))
$proofText = [System.IO.File]::ReadAllText((Join-Path $resultDir 'PROOF_PACKET_002.md'))
$depsText = [System.IO.File]::ReadAllText((Join-Path $resultDir 'DEPENDENCIES_PACKET_002.md'))
if ($request.statement -cne $statementText -or -not $request.proof.Contains($proofText) -or -not $request.proof.Contains($depsText)) { throw 'Request does not contain exact packet text' }
$copyChecks = foreach ($packet in @('001','002')) {
    foreach ($kind in @('STATEMENT','PROOF','DEPENDENCIES')) {
        $name = $kind + '_PACKET_' + $packet + '.md'
        $rootHash = (Get-FileHash -LiteralPath (Join-Path $resultDir $name)).Hash
        $reviewHash = (Get-FileHash -LiteralPath (Join-Path $resultDir ('review_' + $packet + '/' + $name))).Hash
        if ($rootHash -ne $reviewHash) { throw "Frozen review copy mismatch: $name" }
        [ordered]@{file=$name;review_copy_unchanged=$true}
    }
}
$observedAt = [DateTime]::UtcNow.ToString('o')
Write-NewJson 'CLOSEOUT_EVIDENCE_CHECK.json' ([ordered]@{tool_execution_check_time_utc=$observedAt;not_a_process_stop_time=$true;checks=@($checks);review_copy_checks=@($copyChecks);request_contains_exact_statement_proof_dependencies=$true;native_api_semantic_match=$true;actual_verdict='correct';critical_errors=@();gaps=@();new_verification_calls=0})
$qualification = 'review002 named historical C059 files were unavailable in its verifier workspace; it did NOT authenticate historical hashes or prior acceptance metadata. It directly checked their displayed mathematical content, including radiation and physical identification. No prior acceptance label carries its verdict. Historical byte provenance belongs to this run source bindings/checks and review001 explicit local C059 S/P authentication, not review002.'
$scope = 'For every k>0, d in S2, a>0, c in R3 and every bounded C-infinity admissible CB sound-soft D with connected own exterior, c in D and closure(D) compactly inside B_a(c), D and B_a(c) have unequal complete complex far fields for the same coefficient-one exp(ik d dot x).'
$projectArrow = 'A proved replacement for sphere-specific axisymmetry and correlated full-series bounds for general nonspherical outer obstacles; not established and not a newly authorized task.'
Write-NewJson 'ACCEPTANCE.json' ([ordered]@{
    problem_id='c138';verdict='PROVED';evidence_level='RETHLAS_VERIFIED';scope=$scope;accepted_packet='002';actual_native_verdict='correct';critical_errors=@();gaps=@();actual_return_utc='2026-10-15T06:45:20.624528Z';native_run_id='20261015T063721Z_4df7710f1c33';native_thread_id='01a13e47-a93b-7901-8072-c469b502f1ae';request_sha256=$expected['results/c138/review_002/REQUEST.json'];response_sha256=$expected['results/c138/review_002/ACTUAL_RESPONSE.json'];source_evidence_qualification=$qualification;packet001='RETHLAS_VERIFIED, restricted algebraic-open-patch theorem only';helper_and_postfreeze_tests='AUTHOR_RESEARCH, not additional accepted premises';general_N='UNRESOLVED';general_CB='UNRESOLVED';pointwise_nonvanishing_claimed=$false;formalized=$false;Horizon_used=$false;world_first_claimed=$false;canonical_updated=$false;source_and_return_binding='ACCEPTED_OBJECTS_BINDING.json';requested_model='gpt-6-astra';requested_effort='ultra';requested_tier='priority';backend_identity='UNKNOWN';native_prompt_match='Exact after recorded Windows newline translation, not identical logical raw bytes';final_nonauthor_project_adjudication_claimed=$false
})
Write-NewJson 'DECISION.json' ([ordered]@{
    problem_id='c138';verdict='PROVED';decision='FINITE_STAGE_CLOSEOUT';RH_MODE='RETHLAS_ONLY';T_sph='RETHLAS_VERIFIED';remaining_stage_mathematical_obligation=$null;general_N_CB='UNRESOLVED';first_remaining_project_arrow=$projectArrow;new_research_authorized=$false;new_roles_authorized=$false;automatic_successor=$false;T0_utc='2026-10-15T04:52:35.0712709Z';hard_end_utc='2026-10-15T08:52:35.0712709Z';author_action='Save final dossier and return; no filling unused time';coordinator_pending=@('Final nonmodel archive and exact readback','Actual process-stop confirmation','Final old-Goal read if required');final_dossier_commit=$null;actual_final_process_stop_utc=$null;author_goal_mutations=0;author_verifier_calls=0;helper_reactivation=$false;new_Horizon_launches=0;prior_refusals_preserved=$true
})
Write-NewJson 'STATE_DELTA.json' ([ordered]@{
    verdict='PROVED';problem_id='c138';RH_MODE='RETHLAS_ONLY';prior_target_status='UNRESOLVED_PENDING_NATIVE_REVIEW_002';current_target_status='RETHLAS_VERIFIED';trigger='Actual review002 correct, empty critical_errors and gaps, bound to immutable packet002';new_mathematical_scope=$scope;source_evidence_qualification=$qualification;packet001_scope_unchanged=$true;postfreeze_and_helper_level='AUTHOR_RESEARCH';general_N_CB='UNRESOLVED';first_remaining_project_arrow=$projectArrow;canonical_changes=@();git_writes=0;new_model_roles=0;new_research_directions=0;clock_reset=$false;old_artifacts_overwritten=$false
})
Copy-Item -LiteralPath (Join-Path $resultDir 'PROOF_PACKET_002.md') -Destination (Join-Path $resultDir 'blueprint_verified.md')
Copy-Item -LiteralPath (Join-Path $resultDir 'FINAL_RESULT.md') -Destination (Join-Path $resultDir 'RESULT.md')
$acceptedPaths = @(
    'results/c138/STATEMENT_PACKET_001.md','results/c138/PROOF_PACKET_001.md','results/c138/DEPENDENCIES_PACKET_001.md',
    'results/c138/STATEMENT_PACKET_002.md','results/c138/PROOF_PACKET_002.md','results/c138/DEPENDENCIES_PACKET_002.md',
    'results/c138/PACKET_BINDING_001.json','results/c138/PACKET_BINDING_002.json','results/c138/ACCEPTANCE_PACKET_001.json','results/c138/blueprint_verified.md',
    'results/c138/SOURCE_CHECK_001.json','results/c138/DEPENDENCY_SOURCE_LINKS_001.md',
    'data/c138.refs/SOURCE_BINDINGS_001.json','data/c138.refs/SOURCE_BINDINGS_002.json',
    'data/c138.refs/C059_S.md','data/c138.refs/C059_P.md','data/c138.refs/C059_P_BODY.md','data/c138.refs/C059_ACCEPT.md','data/c138.refs/C059_DEPENDENCIES.json','data/c138.refs/C059_REQUEST_BINDING.json','data/c138.refs/C059_RESPONSE_BINDING.json','data/c138.refs/C059_FINAL_BINDING.json','data/c138.refs/C059_resp1_obj.json'
)
foreach ($packet in @('001','002')) {
    $acceptedPaths += Get-ChildItem -LiteralPath (Join-Path $resultDir ('review_' + $packet)) -File | ForEach-Object { 'results/c138/review_' + $packet + '/' + $_.Name }
}
$acceptedRecords = @($acceptedPaths | Sort-Object -Unique | ForEach-Object { File-Record $_ })
Write-NewJson 'ACCEPTED_OBJECTS_BINDING.json' ([ordered]@{generated_at_utc=$observedAt;scope='Exact accepted packet001 restricted theorem and packet002 T_sph objects, actual requests/returns, and separately attributed C059 source provenance';not_all_listed_metadata_is_mathematical_acceptance=$true;C059_provenance_qualification=$qualification;files=$acceptedRecords})
[System.IO.File]::WriteAllText((Join-Path $resultDir 'ACCEPTED_OBJECTS.sha256'), (($acceptedRecords | ForEach-Object {$_.sha256 + '  ' + $_.path}) -join "`n") + "`n", $utf8)
$indexText = @'
# C138 final result index

Verdict: PROVED for T_sph, evidence level RETHLAS_VERIFIED. General N/CB remains UNRESOLVED. The dossier is local; final archive/readback and actual process-stop confirmation belong to the coordinator.

| Object | Purpose / evidence level |
| --- | --- |
| [FINAL_RESULT.md](FINAL_RESULT.md), [RESULT.md](RESULT.md) | Exact final scope, carrying arrow, actual verdict and limitations |
| [ACCEPTANCE.json](ACCEPTANCE.json), [DECISION.json](DECISION.json), [STATE_DELTA.json](STATE_DELTA.json) | Scoped acceptance and finite-closeout decision; no canonical update |
| [STATEMENT_PACKET_002.md](STATEMENT_PACKET_002.md) | Immutable full T_sph statement, RETHLAS_VERIFIED |
| [PROOF_PACKET_002.md](PROOF_PACKET_002.md), [blueprint_verified.md](blueprint_verified.md) | Exact reviewed full proof; verified blueprint is a byte copy |
| [DEPENDENCIES_PACKET_002.md](DEPENDENCIES_PACKET_002.md) | Exact reviewed dependency boundary; historical labels preserved |
| [review_002/ACTUAL_RESPONSE.json](review_002/ACTUAL_RESPONSE.json) | Actual correct verdict and explicit C059 historical-file limitation |
| [review_002/REQUEST.json](review_002/REQUEST.json) and request/response/native/final bindings | Exact submitted content, native provenance and unchanged-packet checks |
| [ACCEPTED_OBJECTS_BINDING.json](ACCEPTED_OBJECTS_BINDING.json), [ACCEPTED_OBJECTS.sha256](ACCEPTED_OBJECTS.sha256) | All accepted statement/proof/dependency/request/return objects, source provenance separately qualified |
| Packet001, [ACCEPTANCE_PACKET_001.json](ACCEPTANCE_PACKET_001.json), review_001/ | RETHLAS_VERIFIED restricted algebraic-open-patch result; review001 authenticated local C059 S/P |
| [DEPENDENCY_SOURCE_LINKS_001.md](DEPENDENCY_SOURCE_LINKS_001.md), [SOURCE_CHECK_001.json](SOURCE_CHECK_001.json) | Fixed remote sources and run-local byte checks; not falsely attributed to review002 |
| [TASK_RESULT_MAP.md](TASK_RESULT_MAP.md), [TASK.md](TASK.md), coordinator_prompt_lineage_001/ | Human task, actual public native dispatch lineage and outcome mapping |
| [RESUME.md](RESUME.md), [RUNTIME_CORRECTION_003.md](RUNTIME_CORRECTION_003.md) | No automatic research resume; precise runtime and stop boundary |
| [DEPENDENCY_GRAPH.mmd](DEPENDENCY_GRAPH.mmd) | Carrying mathematical arrows and separate provenance edges |
| [POST_FREEZE_CURVE_STRESS_TEST_002.md](POST_FREEZE_CURVE_STRESS_TEST_002.md), [POST_FREEZE_ENVELOPE_AUDIT_002.md](POST_FREEZE_ENVELOPE_AUDIT_002.md) | AUTHOR_RESEARCH hostile checks, not extra accepted premises |
| helper_stream/, [FAILED_PATHS_001.md](FAILED_PATHS_001.md), countertests and draft notes | Preserved AUTHOR_RESEARCH alternatives/failures; no target claim from helper results |
| [RESULT_INDEX.json](RESULT_INDEX.json) | Machine-readable categorized inventory and archive references |
| [FINAL_DOSSIER_BINDING.json](FINAL_DOSSIER_BINDING.json), [CHECKSUMS.sha256](CHECKSUMS.sha256) | Exact final dossier hash binding; manifests exclude their own self-hash |

No Horizon/Lean formalization, pointwise nonvanishing or world-first claim is made. First remaining project arrow: a proved replacement for sphere-specific axisymmetry and correlated full-series bounds for general nonspherical outer obstacles. This is not a new task.
'@
[System.IO.File]::WriteAllText((Join-Path $resultDir 'RESULT_INDEX.md'), $indexText + "`n", $utf8)
$inventory = Get-ChildItem -LiteralPath $resultDir -File -Recurse | Sort-Object FullName | ForEach-Object {
    $relative = $_.FullName.Substring($resultDir.Length + 1).Replace('\','/')
    $level = 'AUTHOR_RESEARCH_OR_HISTORICAL_OPERATIONAL_RECORD'
    if ($relative -match '^(STATEMENT|PROOF|DEPENDENCIES)_PACKET_002.md$' -or $relative -eq 'blueprint_verified.md') { $level='RETHLAS_VERIFIED_T_SPH' }
    elseif ($relative -match '^(STATEMENT|PROOF|DEPENDENCIES)_PACKET_001.md$') { $level='RETHLAS_VERIFIED_RESTRICTED_ONLY' }
    elseif ($relative -match '^review_00[12]/') { $level='ACTUAL_REVIEW_EVIDENCE_WITH_PACKET_SPECIFIC_SCOPE' }
    elseif ($relative -match '^(FINAL_RESULT|RESULT|ACCEPTANCE|DECISION|RESULT_INDEX|TASK_RESULT_MAP|RESUME|RUNTIME_CORRECTION_003|STATE_DELTA|DEPENDENCY_GRAPH|CLOSEOUT_EVIDENCE_CHECK|ACCEPTED_OBJECTS)') { $level='FINAL_DOSSIER_OR_BINDING' }
    [ordered]@{path=$relative;bytes=$_.Length;evidence_class=$level}
}
Write-NewJson 'RESULT_INDEX.json' ([ordered]@{
    problem_id='c138';verdict='PROVED';evidence_level='RETHLAS_VERIFIED';scope=$scope;qualification=$qualification;main_proof='PROOF_PACKET_002.md';verified_blueprint='blueprint_verified.md';actual_report='review_002/ACTUAL_RESPONSE.json';accepted_object_binding='ACCEPTED_OBJECTS_BINDING.json';final_dossier_binding='FINAL_DOSSIER_BINDING.json';general_N_CB='UNRESOLVED';first_remaining_project_arrow=$projectArrow;remote_archives=[ordered]@{task_first='f5ae874e8d6d08d732f41d0a31f0e84c8b9f8d3c';accepted001='6b99fe8d441eb7dcf13890cb84825cfb8de0a12b';packet002_and_request='3fd85a7beefa9ea899c3cf16798695786a1e44bc';branch='author/rethlas-c138-sphere-interior-20261015';final_dossier=$null;readback_authority='outer coordinator'};inventory_snapshot=@($inventory);inventory_exclusions='This index and subsequently created final binding/checksum files are separately named here; no self-hash cycle.'
})
$dossierNames = @('FINAL_RESULT.md','RESULT.md','ACCEPTANCE.json','DECISION.json','STATE_DELTA.json','RESULT_INDEX.md','RESULT_INDEX.json','TASK_RESULT_MAP.md','RESUME.md','RUNTIME_CORRECTION_003.md','DEPENDENCY_GRAPH.mmd','CLOSEOUT_EVIDENCE_CHECK.json','ACCEPTED_OBJECTS_BINDING.json','ACCEPTED_OBJECTS.sha256','blueprint_verified.md','finalize_dossier_001.ps1')
$dossierRecords = @($dossierNames | ForEach-Object { File-Record ('results/c138/' + $_) })
Write-NewJson 'FINAL_DOSSIER_BINDING.json' ([ordered]@{generated_at_utc=[DateTime]::UtcNow.ToString('o');generation_time_is_not_process_stop=$true;problem_id='c138';verdict='PROVED';evidence_level='RETHLAS_VERIFIED';scope='T_sph only';accepted_objects_binding='ACCEPTED_OBJECTS_BINDING.json';files=$dossierRecords;final_remote_commit=$null;actual_final_process_stop_utc=$null;coordinator_pending='Final nonmodel archive/readback and actual stop confirmation';self_hash_excluded=$true})
$allRecords = @($acceptedRecords) + @($dossierRecords) + @(File-Record 'results/c138/FINAL_DOSSIER_BINDING.json')
$allRecords = @($allRecords | Sort-Object path -Unique)
[System.IO.File]::WriteAllText((Join-Path $resultDir 'CHECKSUMS.sha256'), (($allRecords | ForEach-Object {$_.sha256 + '  ' + $_.path}) -join "`n") + "`n", $utf8)
[ordered]@{verdict='PROVED';evidence_level='RETHLAS_VERIFIED';accepted_object_count=$acceptedRecords.Count;dossier_file_count=$dossierRecords.Count;checksum_object_count=$allRecords.Count;source_qualification_preserved=$true;frozen_packets_unchanged=$true;new_model_calls=0;final_stop_claimed=$false;final_commit_claimed=$false;generation_observed_utc=[DateTime]::UtcNow.ToString('o')} | ConvertTo-Json
