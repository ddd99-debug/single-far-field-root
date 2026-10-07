$ErrorActionPreference='Stop'
$stage=Join-Path (Get-Location).Path 'results/c018_topology/T028'
$utf8=New-Object System.Text.UTF8Encoding($false)
$roles=@()
foreach($role in @('A','B','C','R1','R2')){
 $spawnRaw=Get-Content -LiteralPath (Join-Path $stage ('prompt_lineage/'+$role+'_spawn_args.json')) -Raw|ConvertFrom-Json
 $spawn=$spawnRaw
 if($spawnRaw.PSObject.Properties.Name -contains 'args'){$spawn=$spawnRaw.args}
 $spawnReturnRaw=Get-Content -LiteralPath (Join-Path $stage ('prompt_lineage/'+$role+'_spawn_return.json')) -Raw|ConvertFrom-Json
 $spawnReturn=$spawnReturnRaw
 if($spawnReturnRaw.PSObject.Properties.Name -contains 'return'){$spawnReturn=$spawnReturnRaw.return}
 $closeRaw=Get-Content -LiteralPath (Join-Path $stage ('prompt_lineage/'+$role+'_close_return.json')) -Raw|ConvertFrom-Json
 $closeReturn=$closeRaw.return
 if(-not ($closeReturn.previous_status.PSObject.Properties.Name -contains 'completed')){throw ('Incomplete close '+$role)}
 if($spawn.model -ne 'gpt-6-astra' -or $spawn.reasoning_effort -ne 'max' -or $spawn.fork_context -ne $false){throw ('Unexpected dispatch settings '+$role)}
 $roles += [ordered]@{role=$role;kind=$(if($role.StartsWith('R')){'NONAUTHOR'}else{'AUTHOR'});agent_id=$spawnReturn.agent_id;nickname=$spawnReturn.nickname;requested_model=$spawn.model;requested_effort=$spawn.reasoning_effort;fork_context=$spawn.fork_context;status='ACTUAL_COMPLETED_OBSERVED_THEN_NORMALLY_CLOSED';close_receipt=('prompt_lineage/'+$role+'_close_return.json');previous_status=$closeReturn.previous_status;owned_descendants=0;owned_pending_requests=0;backend='UNKNOWN'}
}
$registry=[ordered]@{problem_id='c018_topology/T028';stage='CB-NEXT-01';RH_MODE='RETHLAS_ONLY';finalized_utc=[DateTime]::UtcNow.ToString('o');owner_supplied_native_goal_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';goal_state='LAST_ROOT_REPORTED_PAUSED_NOT_RECHECKED_BY_M';goal_operations_by_math=0;roles=$roles;distinct_child_contexts=5;author_contexts=3;nonauthor_contexts=2;native_peak_including_lead=4;currently_owned_open_contexts=0;requested_backend_attested=$false;global_backend_and_queue='UNKNOWN';legacy34478='UNKNOWN_UNTOUCHED';historical_B1='Previous running -> close -> not_found qualification unchanged; final queued reactivation activity UNKNOWN';history_counters_reset=$false;next_batch_authorized=$false}
[IO.File]::WriteAllText((Join-Path $stage 'ROLE_REGISTRY.json'),($registry|ConvertTo-Json -Depth 10),$utf8)
$files=Get-ChildItem -LiteralPath (Join-Path $stage 'prompt_lineage') -File|Sort-Object Name
$records=@()
foreach($f in $files){$records += [ordered]@{file=('prompt_lineage/'+$f.Name);bytes=$f.Length;sha256=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}}
$spawns=@($files|Where-Object {$_.Name -match '_spawn_args\.json$'})
$sends=@($files|Where-Object {$_.Name -match '_steer\d+_args\.json$|_CLARIFICATION002_ARGS\.json$'})
$closes=@($files|Where-Object {$_.Name -match '_close_args\.json$'})
$paired=@()
foreach($f in @($spawns)+@($sends)+@($closes)){
 $ret=$f.Name -replace '_args\.json$','_return.json'
 if($f.Name -cmatch '_ARGS\.json$'){$ret=$f.Name -creplace '_ARGS\.json$','_RETURN.json'}
 if(-not (Test-Path -LiteralPath (Join-Path $f.DirectoryName $ret))){throw ('Missing native return '+$ret)}
 $paired += [ordered]@{request=$f.Name;return=$ret}
}
$request=[ordered]@{at_utc=[DateTime]::UtcNow.ToString('o');scope='ACTUAL_VISIBLE_CURRENT_STAGE_NATIVE_RECEIPTS_NOT_BACKEND_REQUEST_COUNT';native_spawn_calls=$spawns.Count;native_send_calls=$sends.Count;native_close_calls=$closes.Count;all_dispatch_send_close_have_returns=$true;paired=$paired;wait_receipts='All actual timed-out/completed waits retained; WAIT_AUTHORS_001 is a combined after-call record rather than a pre-call file. No timeout is a mathematical rejection.';issued_owned_verifier_service_calls=0;returned_owned_verifier_service_calls=0;pending_owned_verifier_service_calls=0;known_denied_memory_search_fresh='NOT_RETRIED';owned_pending_role_requests=0;actual_backend_request_count='UNKNOWN';legacy_and_hidden_queue='UNKNOWN_UNTOUCHED';file_records=$records}
[IO.File]::WriteAllText((Join-Path $stage 'REQUEST_RECORD.json'),($request|ConvertTo-Json -Depth 10),$utf8)
[ordered]@{roles=$roles|ForEach-Object { [ordered]@{role=$_.role;id=$_.agent_id;status=$_.status}};spawn_calls=$spawns.Count;send_calls=$sends.Count;close_calls=$closes.Count;receipt_files=$records.Count}|ConvertTo-Json -Depth 5
