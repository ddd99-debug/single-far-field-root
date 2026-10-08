$ErrorActionPreference='Stop'
$taskBase=(Resolve-Path 'results/c018_topology/T033').Path
$taskLineage=Join-Path $taskBase 'prompt_lineage'
$taskRows=@()
$taskMap=@{
 A='route_A'; A2='route_A/second_author'; A3='route_A/third_author';
 B='route_B'; B2='route_B/second_author'; C='route_C'; C2='route_C/second_author';
 D2='route_D/second_author'; S1='route_A/source_author_S1';
 S2='route_D/fresnel_author_S2'; S3='route_A/shape_moment_author_S3';
 S4='route_D/profile_author_S4'; S5='route_B/static_author_S5'; Q1='reviews/Q1'; Q2='reviews/Q2'; Q3='reviews/Q3';
 FINAL_R1='final_reviews/R1'; FINAL_R2='final_reviews/R2'; FINAL_R3='final_reviews/R3'; FINAL_R4='final_reviews/R4'
}
foreach($taskFile in (Get-ChildItem -LiteralPath $taskLineage -File | Where-Object {$_.Name -match 'spawn.*return.*\.json$'} | Sort-Object Name)) {
 $taskJ=Get-Content -Raw -LiteralPath $taskFile.FullName | ConvertFrom-Json
 $taskReturn=$taskJ
 if($taskJ.actual_return){$taskReturn=$taskJ.actual_return}
 $taskPrefix=$taskFile.Name -replace '_spawn.*$',''
 $taskClose=@(Get-ChildItem -LiteralPath $taskLineage -File | Where-Object {$_.Name -like ($taskPrefix+'_normal_close*_return.json')} | Sort-Object Name)
 $taskStatus='NO_CURRENT_CLOSE_RECEIPT'
 if($taskClose.Count -gt 0){
  $taskCJ=Get-Content -Raw -LiteralPath $taskClose[-1].FullName | ConvertFrom-Json
  if($taskCJ.actual_return){$taskCJ=$taskCJ.actual_return}
  $taskStatus=$taskCJ.previous_status
 }
 if(-not $taskReturn.agent_id){throw ('Unresolved actual child ID in '+$taskFile.Name)}
 $taskRows += [pscustomobject]@{role=$taskPrefix;agent_id=$taskReturn.agent_id;nickname=$taskReturn.nickname;output_directory=$taskMap[$taskPrefix];spawn_receipt=('prompt_lineage/'+$taskFile.Name);spawn_receipt_sha256=(Get-FileHash -LiteralPath $taskFile.FullName -Algorithm SHA256).Hash.ToLower();close_receipts=@($taskClose|ForEach-Object {'prompt_lineage/'+$_.Name});previous_status_at_close=$taskStatus;completed_normal_close=($null -ne $taskStatus.completed);missing_full_spawn_return=($taskFile.Name -eq 'B_spawn_return_recovery001.json')}
}
$taskRequests=@()
foreach($taskFile in (Get-ChildItem -LiteralPath $taskLineage -File | Where-Object {$_.Name -like '*_args.json'} | Sort-Object Name)){
 $taskArg=Get-Content -Raw -LiteralPath $taskFile.FullName | ConvertFrom-Json
 $taskKind='UNCLASSIFIED'
 if($taskArg.agent_type -or $null -ne $taskArg.fork_context){$taskKind='spawn_agent'}
 elseif($taskArg.targets){$taskKind='wait_agent'}
 elseif($taskArg.target -and $taskArg.message){$taskKind='send_input'}
 elseif($taskArg.target){$taskKind='close_agent'}
 $taskIssued=$true
 if($taskFile.Name -in @('C2_spawn_args.json','FINAL_R4_planned_spawn_args.json')){$taskIssued=$false}
 $taskReturnName=$taskFile.Name -replace '_args.json$','_return.json'
 if($taskFile.Name -eq 'C2_spawn_revision001_args.json'){$taskReturnName='C2_spawn_actual_return.json'}
 if($taskFile.Name -eq 'B_spawn_args.json'){$taskReturnName='B_spawn_return_recovery001.json'}
 $taskReturnPath=Join-Path $taskLineage $taskReturnName
 $taskRequests += [pscustomobject]@{argument_path=('prompt_lineage/'+$taskFile.Name);argument_sha256=(Get-FileHash -LiteralPath $taskFile.FullName -Algorithm SHA256).Hash.ToLower();kind=$taskKind;issued=$taskIssued;return_path= $(if(Test-Path -LiteralPath $taskReturnPath){'prompt_lineage/'+$taskReturnName}else{$null});return_sha256=$(if(Test-Path -LiteralPath $taskReturnPath){(Get-FileHash -LiteralPath $taskReturnPath -Algorithm SHA256).Hash.ToLower()}else{$null});model=$taskArg.model;effort=$taskArg.reasoning_effort;fork_context=$taskArg.fork_context;qualification=$(if($taskFile.Name -eq 'B_spawn_args.json'){'Full actual return MISSING; recovery records actual ID only'}elseif(-not $taskIssued){'Preserved plan, not an additional issued request'}else{$null})}
}
$taskOut=[ordered]@{created_utc=[DateTime]::UtcNow.ToString('o');scope='Saved visible current-stage native requests and actual closures; no hidden backend count';unique_children=$taskRows.Count;normal_completed_closes=@($taskRows|Where-Object completed_normal_close).Count;roles=$taskRows;requests=$taskRequests;issued_counts=@($taskRequests|Where-Object issued|Group-Object kind|ForEach-Object {[pscustomobject]@{kind=$_.Name;count=$_.Count}});actual_peak_including_main=4;global_queue='UNKNOWN';legacy34478='UNKNOWN_UNTOUCHED';backend='UNKNOWN';fresh_requests_issued=0;fresh_requests_pending=0;fresh_status='NOT_SUBMITTED';formalization='NOT_FORMALIZED';goal_api_operations_by_math_roles=0;publication_by_math_roles=0}
$taskTarget=Join-Path $taskBase 'TASK_TO_RESULT_RECEIPTS_004.json'
if(Test-Path -LiteralPath $taskTarget){throw 'Snapshot already exists; preserve it and use a new version'}
$taskOut|ConvertTo-Json -Depth 14|Set-Content -LiteralPath $taskTarget -Encoding utf8
[pscustomobject]@{children=$taskOut.unique_children;normal_completed_closes=$taskOut.normal_completed_closes;unclosed=@($taskRows|Where-Object {-not $_.completed_normal_close}|Select-Object role,agent_id);counts=$taskOut.issued_counts;unclassified=@($taskRequests|Where-Object {$_.issued -and $_.kind -eq 'UNCLASSIFIED'}).Count;missing_returns=@($taskRequests|Where-Object {$_.issued -and -not $_.return_path}|Select-Object argument_path)}|ConvertTo-Json -Depth 6


