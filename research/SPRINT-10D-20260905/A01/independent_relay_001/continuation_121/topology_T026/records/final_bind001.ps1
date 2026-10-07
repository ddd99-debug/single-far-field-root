$ErrorActionPreference='Stop'
$taskRoot=(Get-Location).Path
$taskStage=Join-Path $taskRoot 'results/c018_topology/T026'
$taskPrefix=$taskRoot+[IO.Path]::DirectorySeparatorChar
$taskEnc=[Text.UTF8Encoding]::new($false)
function Write-NewJson([string]$relative,$value){
 $dest=Join-Path $taskStage $relative
 if(Test-Path -LiteralPath $dest){throw "Refuse overwrite $relative"}
 [IO.File]::WriteAllText($dest,($value|ConvertTo-Json -Depth 14),$taskEnc)
}
function BoundFile([string]$path){
 $f=Get-Item -LiteralPath $path
 [ordered]@{path=$f.FullName.Substring($taskRoot.Length+1).Replace('\','/');bytes=$f.Length;sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLower()}
}
$roles=@()
foreach($label in @('A','B','C')){
 $argPath=Join-Path $taskStage ('prompt_lineage/spawn_'+$label+'_args.json')
 $retPath=Join-Path $taskStage ('prompt_lineage/spawn_'+$label+'_return.json')
 $closePath=Join-Path $taskStage ('prompt_lineage/close_'+$label+'_return.json')
 $a=Get-Content -LiteralPath $argPath -Raw|ConvertFrom-Json
 $b=Get-Content -LiteralPath $retPath -Raw|ConvertFrom-Json
 $c=Get-Content -LiteralPath $closePath -Raw|ConvertFrom-Json
 if($a.model -ne 'gpt-6-astra' -or $a.reasoning_effort -ne 'ultra' -or $a.fork_context -ne $false){throw 'Role request mismatch'}
 if(-not $c.previous_status.completed){throw "Role $label has no completed close return"}
 $ca=Get-Content -LiteralPath (Join-Path $taskStage ('prompt_lineage/close_'+$label+'_args.json')) -Raw|ConvertFrom-Json
 if($ca.target -ne $b.agent_id){throw 'Close ID mismatch'}
 $roles+=[ordered]@{role="AUTHOR_$label";agent_id=$b.agent_id;nickname=$b.nickname;requested_model=$a.model;requested_effort=$a.reasoning_effort;fork_context=$a.fork_context;backend='UNKNOWN';status='COMPLETED_THEN_ACTUALLY_CLOSED';spawn_args=(BoundFile $argPath);spawn_return=(BoundFile $retPath);close_return=(BoundFile $closePath);descendants_created=0;independent_reviewer=$false}
}
$requests=@()
$lineage=Join-Path $taskStage 'prompt_lineage'
foreach($f in (Get-ChildItem -LiteralPath $lineage -Filter '*_args.json' -File|Sort-Object Name)){
 $returnName=$f.Name.Replace('_args.json','_return.json')
 $returnPath=Join-Path $lineage $returnName
 if(-not(Test-Path -LiteralPath $returnPath)){throw "Missing return $returnName"}
 $requests+=[ordered]@{id=$f.BaseName.Replace('_args','');arguments=(BoundFile $f.FullName);actual_return=(BoundFile $returnPath);status='RETURNED';per_call_utc='NOT_RECORDED_IN_LITERAL_NATIVE_RETURN';local_argument_save_utc=$f.LastWriteTimeUtc.ToString('o')}
}
Write-NewJson 'ROLE_REGISTRY.json' ([ordered]@{problem_id='c018_topology/T026';same_supplied_lead_goal_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';initial_contract='at most three complementary authors; two possible later nonauthors';actual_authors=$roles;actual_authors_count=3;actual_reviewers=@();reviewers_status='NOT_DISPATCHED_NO_CARRYING_OBJECT';peak_owned_native_including_lead=4;owned_pending=0;global_backend_and_queues='UNKNOWN';legacy34478='UNKNOWN_UNTOUCHED';goal_control_status='NOT_QUERIED_BY_MATH_ROLE';no_new_goal_or_lead_created=$true})
Write-NewJson 'REQUEST_RECORD.json' ([ordered]@{scope='Actual native author-management requests with literal argument/return bytes';requests=$requests;issued=$requests.Count;returned=$requests.Count;pending=0;verifier_requests=0;memory_service_requests=0;known_denial_retries=0;wrapper_error_before_spawn='records/002_START_WRAPPER_ERROR.md';hidden_retries_and_global_queue='UNKNOWN'})
$lines=@('# Actual owned role/request record','','All three authors returned and were normally closed. No reviewer or service request was made. Per-call UTC is not invented from file timestamps; literal args/returns and their local save timestamps are bound separately.','','| Request | Status | Actual return |','|---|---|---|')
foreach($q in $requests){$rel=$q.actual_return.path.Replace('results/c018_topology/T026/','');$lines+="| $($q.id) | RETURNED | [$rel]($rel) |"}
$lines+=@('','','Native requests issued/returned: '+$requests.Count+' / '+$requests.Count+'; pending 0. Backend/global queues and legacy34478 UNKNOWN. No Goal status is attested.')
$doc=Join-Path $taskStage 'REQUEST_RECORD.md'
if(Test-Path -LiteralPath $doc){throw 'Request markdown exists'}
[IO.File]::WriteAllText($doc,($lines -join [Environment]::NewLine),$taskEnc)
$m=Get-Content -LiteralPath 'INPUT_MANIFEST_C121.json' -Raw|ConvertFrom-Json
$checks=@();$failures=@()
foreach($e in $m.entries){
 $p=[IO.Path]::GetFullPath((Join-Path $taskRoot $e.staged_path))
 if(-not $p.StartsWith($taskPrefix,[StringComparison]::OrdinalIgnoreCase)){throw 'Input outside workspace'}
 if(-not(Test-Path -LiteralPath $p)){$failures+="Missing $($e.staged_path)";continue}
 $f=Get-Item -LiteralPath $p;$h=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()
 $ok=($f.Length -eq $e.bytes -and $h -eq $e.sha256)
 if(-not $ok){$failures+="Mismatch $($e.staged_path)"}
 $checks+=[ordered]@{path=$e.staged_path;bytes=$f.Length;sha256=$h;match=$ok;semantic_read='NOT_IMPLIED_BY_BYTE_CHECK'}
}
Write-NewJson 'records/FINAL_INPUT_READBACK.json' ([ordered]@{utc=[DateTime]::UtcNow.ToString('o');baseline=$m.baseline;entries=$checks.Count;failures=$failures;checks=$checks;no_git_operation=$true;scope='Read-only staged-byte integrity, not semantic corpus audit'})
$rootNote=Join-Path $taskRoot 'inputs/c121/CURRENT_DISPATCH/root_observation001.md'
Write-NewJson 'records/ROOT_OBSERVATION_BINDING.json' ([ordered]@{source=(BoundFile $rootNote);semantic_scope='FULL lead read';provenance='ROOT_AUTHOR_COORDINATION_NOT_INDEPENDENT_REVIEW';use='Phase checkpoint retained; complete source/real-wall follow-through performed'})
$tasks=@(
 [ordered]@{role='LEAD';outputs=@('lead/001_PHASE_FIELD_START.md','lead/002_PHASE_LIFT_ATTACK.md','lead/003_COMPLETE_FACTOR_AND_SOURCE_TEST.md','lead/004_VOLUME_SOURCE_JOINT_RETURN.md','lead/005_JOINT_RANGE_COST_AND_RESEARCH_BOUNDARY.md','lead/006_FINITE_REAL_UPDATE_AND_COST_TEST.md');outcome='E/M; no new pair or paid real correction'},
 [ordered]@{role='AUTHOR_A';task='Joint original-p complete construction';outputs=@('authors/A/003_COMPLETE_SOURCE_GENERATOR.md','authors/A/004_ALL_ORDER_SOURCE_AND_CAUCHY_TAILS.md','authors/A/005_EXACT_NORMAL_RETURN_CANCELLATION.md','authors/A/007_JOINT_REAL_WALL_SOURCE_GAIN.md');outcome='Full generator and finite update; simultaneous source/residual gain unproved'},
 [ordered]@{role='AUTHOR_B';task='Actual source-specific rigidity competition';outputs=@('authors/B/004_ALGEBRAIC_PHASE_OBSTRUCTION_DRAFT.md','authors/B/005_RADIATION_PHASE_RIGIDITY_AND_GENERATOR_TEST.md','authors/B/006_DIRECT_TEST_OF_A003_COMPLETE_SOURCE.md','authors/B/008_A003_RANGE_BOUNDARY_AND_PRIOR_COMPARISON.md');outcome='Noncarrying author phase screens; unrestricted generator not excluded'},
 [ordered]@{role='AUTHOR_C';task='Physics, priors, independent actual mechanism attack';outputs=@('authors/C/002_FULL_MOMENTS_AND_SHELL_TRANSFER.md','authors/C/007_A003_ACTUAL_VOLUME_SOURCE_AND_FULL_TAIL.md','authors/C/008_REAL_WALL_VARIATION_AND_SOURCE_RETURN.md');outcome='Full moment/source costs and actual representation tests; no matching gain'}
)
foreach($t in $tasks){$bound=@();foreach($p in $t.outputs){$bound+=BoundFile (Join-Path $taskStage $p)};$t.output_bindings=$bound}
Write-NewJson 'TASK_TO_RESULT.json' $tasks
if($failures.Count -ne 0){throw 'Final input mismatches'}
[ordered]@{authors_completed_closed=3;native_requests_issued=$requests.Count;native_requests_returned=$requests.Count;native_pending=0;reviewers=0;verifier_requests=0;frozen_input_entries=$checks.Count;frozen_input_mismatches=$failures.Count;mathematical_numeric_runs=0;stage_verdict='CHECKPOINT'}|ConvertTo-Json

