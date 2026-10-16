$ErrorActionPreference = 'Stop'
$c143Workspace=(Get-Location).Path
$c143Result=Join-Path $c143Workspace 'results/c143'
$c143Utf8=[System.Text.UTF8Encoding]::new($false)
$c143NewNames=@('STATEMENT_PACKET_006.md','PROOF_PACKET_006.md','DEPENDENCIES_PACKET_006.md','REVIEW_READY_006.json','PACKET_006_CHECKSUMS.sha256')
foreach($name in $c143NewNames){if(Test-Path -LiteralPath (Join-Path $c143Result $name)){throw "Refusing to overwrite $name"}}
$c143OldChecked=0
foreach($version in 1..5){
  $tag=$version.ToString('000')
  $manifestName=if($version -eq 1){'REVIEW_READY.json'}else{"REVIEW_READY_$tag.json"}
  $old=Get-Content -LiteralPath (Join-Path $c143Result $manifestName) -Raw | ConvertFrom-Json
  $oldMain=@($old.files | Where-Object {$_.path -match ('/(STATEMENT|PROOF|DEPENDENCIES)_PACKET_'+$tag+'\.md$')})
  if($oldMain.Count -ne 3){throw "Expected three original frozen files for $tag"}
  foreach($entry in $oldMain){
    $file=Join-Path $c143Workspace $entry.path
    if((Get-Item -LiteralPath $file).Length -ne $entry.bytes){throw "Old bytes changed: $($entry.path)"}
    if((Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash.ToLowerInvariant() -ne $entry.sha256){throw "Old hash changed: $($entry.path)"}
    $c143OldChecked++
  }
}
if((Get-FileHash -LiteralPath (Join-Path $c143Workspace 'data/c143.refs/C048_P.md') -Algorithm SHA256).Hash.ToLowerInvariant() -ne '869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd'){throw 'C048 binding changed'}
$c143Pairs=@(
 @('METHOD_TESTS_STATEMENT_WORKING_006.md','STATEMENT_PACKET_006.md'),
 @('METHOD_TESTS_PROOF_WORKING_006.md','PROOF_PACKET_006.md'),
 @('METHOD_TESTS_DEPENDENCIES_WORKING_006.md','DEPENDENCIES_PACKET_006.md')
)
foreach($pair in $c143Pairs){[System.IO.File]::Copy((Join-Path $c143Result $pair[0]),(Join-Path $c143Result $pair[1]),$false)}
$c143Records=[System.Collections.Generic.List[object]]::new()
function c143BindFile([string]$relative,[string]$role,[string]$extent){
  $file=Join-Path $c143Workspace $relative
  $c143Records.Add([ordered]@{path=$relative;bytes=(Get-Item -LiteralPath $file).Length;sha256=(Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash.ToLowerInvariant();role=$role;read_or_used_extent=$extent})
}
foreach($name in @('STATEMENT_PACKET_006.md','PROOF_PACKET_006.md','DEPENDENCIES_PACKET_006.md')){c143BindFile "results/c143/$name" 'carrying_packet' 'complete'}
c143BindFile 'data/c143.refs/C048_P.md' 'carrying_prior_full_proof' 'COMPLETE Appendix F section2 read again and reproduced in new proof; whole original file bound; later confocal argument not imported; fixed_ref6a5d2a2dc566e78aaf92dfedae0cbd329ba58848'
foreach($name in @('028_later_glancing_exterior_footprint_countertest.md','029_quartic_commutator_actual_plane_test.md','030_full_tangent_flow_ellipticity_obstruction.md')){c143BindFile "results/c143/journal/$name" 'complete_author_derivation' 'complete; all carrying arguments reproduced with explicit scope in new proof; original bytes retained'}
foreach($name in @('check_later_glancing_028_v2.ps1','LATER_GLANCING_028_EXACT_V2.json')){c143BindFile "results/c143/computation/$name" 'exact_arithmetic_reproducibility' 'complete; actual version2 exit0/all15 rational comparisons; no continuation certificate'}
foreach($name in @('check_later_glancing_028.ps1','LATER_GLANCING_028_EXECUTION_ERROR_001.txt')){c143BindFile "results/c143/computation/$name" 'preserved_failed_execution' 'original failure artifact retained; not rerun or overwritten; no successful check claimed'}
c143BindFile 'results/c143/FAILURE_PROVENANCE_NOTE_006.md' 'provenance_correction' 'complete; empty-file availability and same-activation interruption distinctions'
c143BindFile 'results/c143/journal/027_tangency_predecessor_contribution_correction.md' 'novelty_boundary' 'complete; old tangency application is not a new contribution or carrying theorem'
foreach($name in @('COORDINATOR_TANGENCY_PREDECESSOR_029.md','COORDINATOR_GLANCING_SCOPE_031.md','HISTORY_C136_RESULT_032.md','COORDINATOR_FINITE_KERNEL_PREDECESSOR_033.md','COORDINATOR_TANGENT_FLOW_DISCOVERY_034.md','COORDINATOR_FULL_FLOW_ELLIPTICITY_036.md')){c143BindFile "data/c143.refs/$name" 'research_provenance_not_imported_theorem' 'complete read; no coauthor check or old verdict inherited;036 zeta=2 endpoint is distinct and noncarrying'}
c143BindFile 'data/c143.md' 'original_target_context' 'complete'
foreach($name in @('TASK.md','MATH_NOTE.md','SOURCES.md','START_AUTHORIZATION.md','RUN_CONTRACT.json','SOURCE_BINDINGS.json')){c143BindFile "data/c143.refs/$name" 'contract_context' 'complete read; supplied predecessor availability is not reading or import of all46 proofs'}
foreach($name in @('build_method_tests_006.ps1','freeze_packet_006.ps1')){c143BindFile "results/c143/computation/$name" 'archival_reproducibility_only' 'complete; text assembly and byte/hash binding only, no model or mathematical computation'}
foreach($name in @('RECOVERY_DECISION.json','RECOVERY_BINDING.json.md')){c143BindFile "results/c143/ops_recovery_002/$name" 'same_activation_incident_provenance' 'complete read; coordinator recovery under original user authorization, no new activation or reset'}
foreach($name in @('TOOL_REFUSALS.json','DOWNLOAD_REFUSAL_001.json')){c143BindFile "results/c143/logs/$name" 'preserved_permission_refusal' 'read previously; unchanged, no retry or bypass'}
$c143Manifest=[ordered]@{
 problem_id='c143';packet_version='006';created_utc=[DateTime]::UtcNow.ToString('o');workspace=$c143Workspace
 verdict='CHECKPOINT';review_target='T_three_method_countertests_Q1'
 principal_increment='Three precise failed-method tests: later exterior glancing rim, nonzero actual quartic differential wall defect, complete tangent-flow nonellipticity and ordinary-Sobolev obstruction'
 exact_scope='Only statement A/B/C; no new competitor exclusion, actual singularity or universal continuation impossibility'
 ready_for_independent_review=$true;independent_acceptance=$false;prior_verdicts_inherited=$false;author_submitted_verification=$false
 reviewer_dispatch_owner='outer coordinator';max_native_reviews_inflight=1;T_Q1='UNRESOLVED';general_CB='UNRESOLVED';new_excluded_competitor_class=$false
 phase_status='AUTHOR_RESEARCH_CONTINUES_AFTER_FREEZE';T0='2026-10-16T02:24:04.326263Z';HARD_END='2026-10-16T12:24:04.326263Z'
 requested_model='gpt-6-astra';requested_effort='ultra';requested_service_tier='priority';backend_identity='UNKNOWN'
 excluded=@('physical nonuniqueness counterexample','actual same-data realization of glancing point','actual solution singularity','failure of every continuation map','later source-cycle or far-branch identity','universal elliptic pullback','all-Q continuation','old tangency as new progress','new finite-kernel interface claim','hidden-start accessibility','T_Q1','general CB uniqueness','global novelty','Lean proof')
 first_open_arrow='actual post-first-contact full zero-wall germ -> paid later source-cycle/branch law with its own original-plane far estimate'
 carrying_dependency_policy='Every carrying file and complete reused proof supplied with exact path/bytes/SHA256; C048 full Appendix F reproduced; no previous verdict is a premise'
 old_packet_001_005_three_file_bytes_checked_unchanged=$true;old_frozen_files_checked=$c143OldChecked
 interruption_lineage='Same original native author thread and activation; coordinator recovery implements original user authorization; original clock unchanged'
 flow_endpoint='Author partC target z=x=2; distinct from coordinator036 zeta=2; eta=0 throughout'
 files=$c143Records
}
$c143Ready=Join-Path $c143Result 'REVIEW_READY_006.json'
[System.IO.File]::WriteAllText($c143Ready,($c143Manifest|ConvertTo-Json -Depth 12)+"`n",$c143Utf8)
$c143Lines=[System.Collections.Generic.List[string]]::new()
foreach($entry in $c143Records){$c143Lines.Add($entry.sha256+'  '+$entry.path)}
$c143ReadyHash=(Get-FileHash -LiteralPath $c143Ready -Algorithm SHA256).Hash.ToLowerInvariant()
$c143Lines.Add($c143ReadyHash+'  results/c143/REVIEW_READY_006.json')
[System.IO.File]::WriteAllLines((Join-Path $c143Result 'PACKET_006_CHECKSUMS.sha256'),$c143Lines,$c143Utf8)
foreach($entry in $c143Records){
 $file=Join-Path $c143Workspace $entry.path
 if((Get-Item -LiteralPath $file).Length -ne $entry.bytes -or (Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash.ToLowerInvariant() -ne $entry.sha256){throw "Freeze readback mismatch $($entry.path)"}
}
[ordered]@{created_utc=$c143Manifest.created_utc;ready='results/c143/REVIEW_READY_006.json';ready_bytes=(Get-Item -LiteralPath $c143Ready).Length;ready_sha256=$c143ReadyHash;bound_files=$c143Records.Count;old_frozen_files_unchanged=$c143OldChecked;independent_acceptance=$false;author_verifier_launched=$false;files=@($c143Records|Select-Object -First 3)}|ConvertTo-Json -Depth 6
