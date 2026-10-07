$ErrorActionPreference='Stop'
$workspacePath=(Get-Location).Path.TrimEnd('\','/')
$bridgePath=(Resolve-Path -LiteralPath 'results/c018_topology/T027/resume_bridge001').Path.TrimEnd('\','/')
$utf8=[System.Text.UTF8Encoding]::new($false)
function Source-Path([string]$rel) {
 $full=[System.IO.Path]::GetFullPath((Join-Path $workspacePath $rel))
 if(-not $full.StartsWith($workspacePath+[System.IO.Path]::DirectorySeparatorChar,[System.StringComparison]::OrdinalIgnoreCase)){throw 'Source outside workspace'}
 return $full
}
function Out-Path([string]$rel) {
 $full=[System.IO.Path]::GetFullPath((Join-Path $bridgePath $rel))
 if(-not $full.StartsWith($bridgePath+[System.IO.Path]::DirectorySeparatorChar,[System.StringComparison]::OrdinalIgnoreCase)){throw 'Output outside bridge'}
 return $full
}
function Read-Json([string]$rel) { Get-Content -LiteralPath (Out-Path $rel) -Raw | ConvertFrom-Json }
function SHA([string]$path) { (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant() }
function Write-NewJson([string]$rel,$obj) {
 $p=Out-Path $rel
 if(Test-Path -LiteralPath $p){throw ('Refuse overwrite: '+$rel)}
 [System.IO.File]::WriteAllText($p,($obj|ConvertTo-Json -Depth 30),$utf8)
}
$now=[DateTime]::UtcNow.ToString('o')
$initial=Read-Json 'REVIEW_BINDING_INITIAL.json'
$sourceMap=@{}
foreach($item in @($initial.current_inputs)+@($initial.frozen_files)+@(Read-Json 'P/SOURCE_BINDINGS.json')){
 $key=$item.path.Replace('\','/')
 if($sourceMap.ContainsKey($key) -and $sourceMap[$key].sha256 -ne $item.sha256){throw ('Conflicting source pins '+$key)}
 $sourceMap[$key]=$item
}
$sourceChecks=@()
foreach($key in ($sourceMap.Keys|Sort-Object)){
 $item=$sourceMap[$key];$p=Source-Path $key
 $actual=SHA $p;$size=(Get-Item -LiteralPath $p).Length
 if($actual -ne $item.sha256 -or $size -ne $item.bytes){throw ('Immutable source mismatch '+$key)}
 $sourceChecks += [pscustomobject]@{path=$key;sha256=$actual;bytes=$size;matches_pin=$true;semantic_read_not_implied=$true}
}
$reports=@(
 [pscustomobject]@{role='R1';hash='ddacd8f304c1816829501d1981b8cba8390136a67c3d5eab5e22de7834948cd7';binding='R1/INITIAL_REPORT_BINDING.json';read_scope='R1/READ_SCOPE.md'},
 [pscustomobject]@{role='R2';hash='6b3a09a4ea3f97f9b226ac55d24cc8bd01d1fcb297db99dd3dd601686df654a3';binding='R2/REVIEW_BINDING.json';read_scope='R2/READ_SCOPE.json'},
 [pscustomobject]@{role='R3';hash='79dc5bd3e151e2f4d0e9de900684b50f44d9d7b663507ac365dac3a72932b381';binding='R3/INITIAL_FREEZE.json';read_scope='R3/READ_SCOPE.json'}
)
$reportRecords=@()
foreach($r in $reports){
 $rel=$r.role+'/INITIAL_REPORT.md';$p=Out-Path $rel
 if((SHA $p) -ne $r.hash){throw ('Report changed '+$rel)}
 $reportRecords += [pscustomobject]@{role=$r.role;path=$rel;bytes=(Get-Item -LiteralPath $p).Length;sha256=$r.hash;binding_path=$r.binding;binding_sha256=(SHA (Out-Path $r.binding));read_scope_path=$r.read_scope;read_scope_sha256=(SHA (Out-Path $r.read_scope));lead_semantic_read='FULL_FINAL_REPORT';reviewer_declared_peer_or_forbidden_opinion_before_initial=$false;lead_supplied_peer_verdicts=$false;T1='SUPPORTED_IN_EXACT_SCOPE';T2='SUPPORTED_IN_EXACT_SCOPE';T3='SUPPORTED_IN_EXACT_SCOPE';new_carrying_repair=$false}
}
$roles=@()
foreach($role in @('R1','R2','P','R3')){
 $argsRel='prompt_lineage/spawn_'+$role+'_args.json'
 $returnRel='prompt_lineage/spawn_'+$role+'_return.json'
 $closeRel='prompt_lineage/close_'+$role+'_return.json'
 $requestArgs=Read-Json $argsRel;$ret=Read-Json $returnRel;$close=Read-Json $closeRel
 if($requestArgs.model -ne 'gpt-6-astra' -or $requestArgs.reasoning_effort -ne 'max' -or $requestArgs.fork_context -ne $false){throw ('Wrong request pair '+$role)}
 if(-not ($close.actual_return.previous_status.PSObject.Properties.Name -contains 'completed')){throw ('Unsafe closure '+$role)}
 $closeTime=$close.returned_utc
 if(-not $closeTime){$closeTime=$close.returned_at.current_time}
 $roles += [pscustomobject]@{role=$role;type=$(if($role -eq 'P'){'AUTHOR'}else{'NEW_NONAUTHOR'});uuid=$ret.actual_return.agent_id;nickname=$ret.actual_return.nickname;model=$requestArgs.model;reasoning_effort=$requestArgs.reasoning_effort;fork_context=$requestArgs.fork_context;spawn_requested_utc=$ret.requested_at.current_time;spawn_returned_utc=$ret.returned_at.current_time;spawn_args_path=$argsRel;spawn_args_sha256=(SHA (Out-Path $argsRel));spawn_return_path=$returnRel;spawn_return_sha256=(SHA (Out-Path $returnRel));status='COMPLETED_THEN_NORMALLY_CLOSED';close_previous_status='completed';close_returned_utc=$closeTime;close_return_path=$closeRel;close_return_sha256=(SHA (Out-Path $closeRel));owned_pending_requests=@();queued_followups=0;descendants=0;backend='UNKNOWN'}
}
$waitFiles=@(Get-ChildItem -LiteralPath (Out-Path 'prompt_lineage') -Filter 'wait*_return.json' -File)
$waits=@()
foreach($f in $waitFiles){
 $obj=Get-Content -LiteralPath $f.FullName -Raw|ConvertFrom-Json
 $payload=$obj.actual_return
 if(-not $payload){$payload=$obj}
 $waits += [pscustomobject]@{path=('prompt_lineage/'+$f.Name);sha256=(SHA $f.FullName);timed_out=$payload.timed_out;actual_status=$payload.status}
}
$registry=[ordered]@{stage='C122-BRIDGE-01';problem_id='c018_topology/T027/resume_bridge001';same_lead_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';recorded_utc=$now;roles=$roles;actual_spawn_calls=4;prepared_R3_args_not_an_extra_call=$true;actual_close_calls=4;send_input_calls=0;actual_wait_calls=$waits.Count;wait_returns=$waits;peak_contexts_including_lead=4;current_owned_live_contexts=0;optional_author_A_dispatched=$false;owned_pending_requests=@();service_calls=0;service_status='NOT_SUBMITTED';formalization='NOT_FORMALIZED';backend_and_global_queues='UNKNOWN';legacy34478='UNKNOWN_UNTOUCHED';historical_B1='CLOSE_PREVIOUS_RUNNING_AFTER_QUEUED_STEER_THEN_NOT_FOUND; final reactivation activity UNKNOWN';goal_api_calls=0;git_publication_calls=0}
Write-NewJson 'NATIVE_REQUEST_REGISTRY.json' $registry
Write-NewJson 'REVIEW_BINDING.json' ([ordered]@{recorded_utc=$now;object='results/c018_topology/T027/frozen_user_stop001';supplied_immutable_archive='609bc2a1521f1570cff4396a03b8b1db42061381';archive_receipt_not_a_lead_git_query=$true;old_frozen_source_checks=$initial.frozen_files;reports=$reportRecords;independent_native_reports=3;carrying_repairs=0;old_packet_edited=$false;noncarrying_qualification='SCOPE_QUALIFICATION_001.md';new_author_work_not_covered=@('P/001_ACTUAL_MOMENTUM_AND_FINITE_FEEDBACK.md','P/002_SOURCE_PARITY_AND_MECHANISM_BOUNDARY.md','lead/002_ACTUAL_SOURCE_PAIRING_AND_MECHANISM_BOUNDARY.md','lead/003_ACTUAL_WEIGHTED_STRESS_FOLLOWTHROUGH.md');service='NOT_SUBMITTED';formalization='NOT_FORMALIZED';CB='UNRESOLVED';SC='UNRESOLVED'})
Write-NewJson 'MATH_SOURCE_INTEGRITY.json' ([ordered]@{checked_utc=$now;checked_source_count=$sourceChecks.Count;all_matched=$true;sources=$sourceChecks;semantic_FULL_not_inferred_from_hash=$true;global_old_workspace_byte_identity_outside_list='NOT_CLAIMED';all_owned_writes_contract='CURRENT_B_ONLY';role_reports=$reportRecords})
Write-NewJson 'STATE_DELTA.json' ([ordered]@{stage='C122-BRIDGE-01';problem_id='c018_topology/T027/resume_bridge001';recorded_utc=$now;terminal_verdict='CHECKPOINT';CB='UNRESOLVED';SC='UNRESOLVED';old_T1_T3='THREE_NEW_INDEPENDENT_NATIVE_RECONSTRUCTIONS_SUPPORT_EXACT_SCOPE';old_statement_or_proof_changed=$false;new_carrying_repair=$false;new_geometry_coverage_in_bridge=0;new_original_p_matched_states=0;new_controlled_near_roots=0;new_protected_ranges=0;P_M_new_calculations='AUTHOR_RESEARCH_NO_USEFUL_COHERENT_FEEDBACK_BOUND';broader_novelty='UNKNOWN';first_open_arrow='Useful source-coherent control of the actual E and geometric/radiation terms in complete F17';unique_next_decision='PAUSE_AUTOMATIC_FINITE_TORUS_TRANSPORT_AT_DOCUMENTED_MECHANISM_BOUNDARY';service='NOT_SUBMITTED';formalization='NOT_FORMALIZED';owned_live_contexts=0;owned_pending_requests=@();backend_global_legacy='UNKNOWN_UNTOUCHED';goal_status_source='OWNER_SUPPLIED_PAUSED_NOT_QUERIED_BY_M';finite_turn_completion='TO_RETURN_NORMALLY_AFTER_INTEGRITY';root_archive='ROOT_OWNED_NOT_PERFORMED_BY_M';automatic_next_stage=$false})
Write-Output ('Checked unchanged source pins: '+$sourceChecks.Count)
Write-Output ('Bound final reports: '+$reportRecords.Count)
Write-Output ('Actual owned contexts completed/closed: '+$roles.Count)
Write-Output ('Actual wait calls: '+$waits.Count)
Write-Output 'Final evidence/lifecycle JSON bindings written. FINAL_READY not yet created.'

