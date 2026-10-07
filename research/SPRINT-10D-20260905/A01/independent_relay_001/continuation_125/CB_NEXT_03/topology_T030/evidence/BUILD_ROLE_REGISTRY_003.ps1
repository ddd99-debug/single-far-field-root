$ErrorActionPreference='Stop'
$stage=(Resolve-Path -LiteralPath 'results/c018_topology/T030').Path
$pd=Join-Path $stage 'prompt_lineage'
$roles=@()
foreach($role in @('A','B','C','R1','R2')){
 $a=Get-Content -Raw -LiteralPath (Join-Path $pd ($role+'_spawn_args.json'))|ConvertFrom-Json
 $s=Get-Content -Raw -LiteralPath (Join-Path $pd ($role+'_spawn_return.json'))|ConvertFrom-Json
 $c=Get-Content -Raw -LiteralPath (Join-Path $pd ($role+'_close_return.json'))|ConvertFrom-Json
 $sr=if($s.PSObject.Properties.Name -contains 'actual_return'){$s.actual_return}else{$s.return}
 $cr=if($c.PSObject.Properties.Name -contains 'actual_return'){$c.actual_return}else{$c.return}
 if(-not($cr.previous_status.PSObject.Properties.Name -contains 'completed')){throw ('Not completed before close: '+$role)}
 $ct=if($c.PSObject.Properties.Name -contains 'observed_time'){$c.observed_time.current_time}else{$c.time.current_time}
 $st=if($s.PSObject.Properties.Name -contains 'at'){$s.at.current_time}else{$s.time.current_time}
 $roles+=[pscustomobject]@{role=$role;kind=$(if($role.StartsWith('R')){'NONAUTHOR'}else{'AUTHOR'});agent_id=$sr.agent_id;nickname=$sr.nickname;requested_model=$a.model;requested_reasoning_effort=$a.reasoning_effort;fork_context=$a.fork_context;spawn_return_time=$st;final_native_status='completed';close_previous_status='completed';normal_close_return_time=$ct;pending_owned=0;descendants_reported=0;spawn_args_file=('prompt_lineage/'+$role+'_spawn_args.json');spawn_return_file=('prompt_lineage/'+$role+'_spawn_return.json');close_return_file=('prompt_lineage/'+$role+'_close_return.json')}
}
$lineage=@(Get-ChildItem -LiteralPath $pd -File|Sort-Object Name|ForEach-Object {[pscustomobject]@{path=('prompt_lineage/'+$_.Name);bytes=$_.Length;sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}})
[pscustomobject]@{recorded_utc=[DateTime]::UtcNow.ToString('o');stage='c018_topology/T030';same_goal_native_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';binding_owner='ROOT';RH_MODE='RETHLAS_ONLY';roles=$roles;current_owned_contexts_open=0;current_owned_requests_pending=0;current_service_requests=0;observed_native_peak_including_M=4;backend_identity='UNKNOWN';global_queue='UNKNOWN';legacy34478='UNKNOWN_UNTOUCHED';visible_prompt_lineage=$lineage} | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $stage 'ROLE_REGISTRY.json') -Encoding utf8
[pscustomobject]@{roles=$roles.Count;completed_normal_closes=$roles.Count;lineage_files=$lineage.Count;pending=0}|ConvertTo-Json
