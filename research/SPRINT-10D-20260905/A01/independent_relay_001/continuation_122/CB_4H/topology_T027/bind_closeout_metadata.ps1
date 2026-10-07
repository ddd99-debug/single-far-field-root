$ErrorActionPreference='Stop'
$workspace=(Get-Location).Path
$taskRoot=Join-Path $workspace 'results/c018_topology/T027'
$lineage=Join-Path $taskRoot 'prompt_lineage'
function Relative([string]$path) {$path.Substring($taskRoot.Length+1).Replace('\','/')}
function FileRecord([string]$path) { [ordered]@{path=(Relative $path);bytes=(Get-Item -LiteralPath $path).Length;sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()} }
$spawn=@()
foreach($name in @('A1','B1','C1','A2','B2','C2')){
  $argsPath=Join-Path $lineage "spawn_$($name)_args.json"
  $returnPath=Join-Path $lineage "spawn_$($name)_return.json"
  $a=Get-Content -LiteralPath $argsPath -Raw | ConvertFrom-Json
  $r=Get-Content -LiteralPath $returnPath -Raw | ConvertFrom-Json
  if($a.model -ne 'gpt-6-astra' -or $a.reasoning_effort -ne 'max' -or $a.fork_context -ne $false){throw "Request mismatch: $name"}
  $spawn += [ordered]@{role=$name;request=(FileRecord $argsPath);actual_return=(FileRecord $returnPath);agent_id=$r.actual_return.agent_id;requested_at=$r.requested_at;model=$a.model;reasoning_effort=$a.reasoning_effort;fork_context=$a.fork_context}
}
$steers=@()
foreach($f in Get-ChildItem -LiteralPath $lineage -Filter 'steer*_args.json' -File | Sort-Object Name){
  $retPath=Join-Path $lineage ($f.Name.Replace('_args.json','_return.json'))
  if(-not (Test-Path -LiteralPath $retPath)){throw "Missing actual steer return $retPath"}
  $steers += [ordered]@{request=(FileRecord $f.FullName);actual_return=(FileRecord $retPath)}
}
$closes=@()
foreach($name in @('A1','B1','C1','A2','C2')){
  $rp=Join-Path $lineage "close_$($name)_return.json"
  $r=Get-Content -LiteralPath $rp -Raw | ConvertFrom-Json
  $prev=if($null -ne $r.actual_return){$r.actual_return.previous_status}else{$r.previous_status}
  $closes += [ordered]@{role=$name;request=(FileRecord (Join-Path $lineage "close_$($name)_args.json"));actual_return=(FileRecord $rp);previous_status=$prev}
}
$r=Get-Content -LiteralPath (Join-Path $lineage 'user_stop_close_B2_return.json') -Raw | ConvertFrom-Json
$closes += [ordered]@{role='B2';request=(FileRecord (Join-Path $lineage 'user_stop_close_B2_request.json'));actual_return=(FileRecord (Join-Path $lineage 'user_stop_close_B2_return.json'));previous_status=$r.actual_return.previous_status}
$waits=@()
foreach($name in @('wait_B1_postclose_record.json','wait_A2_C2_critical_return.json','user_stop_wait_B2_return.json')){
 $waits+=FileRecord (Join-Path $lineage $name)
}
$requestRecord=[ordered]@{
 created_at_utc=[DateTime]::UtcNow.ToString('o')
 record_scope='Actual saved visible native request/return receipts, not hidden backend call accounting'
 author_spawns=$spawn; steer_receipts=$steers; close_receipts=$closes; wait_return_receipts=$waits
 counts=[ordered]@{author_spawn_requests=$spawn.Count;visible_steer_requests=$steers.Count;close_requests=$closes.Count;recorded_wait_calls=$waits.Count;reviewer_spawns=0;verifier_requests=0;current_owned_open_roles=0;observed_peak_live_children=3;peak_including_lead=4;actual_backend_request_count='UNKNOWN'}
 B1_qualification='Close previous_status running after queued steer03; subsequent wait not_found. Final reactivation activity UNKNOWN. Not relabeled completed.'
 reviews='INDEPENDENT_REVIEW_NOT_RUN_USER_STOP'
 denied_endpoints='NOT_RETRIED'
 global_queue='UNKNOWN';legacy34478='UNKNOWN_UNTOUCHED';actual_goal_api_status='NOT_READ_OR_CHANGED_BY_MATH'
}
$requestRecord | ConvertTo-Json -Depth 25 | Set-Content -LiteralPath (Join-Path $taskRoot 'REQUEST_RECORD.json') -Encoding utf8NoBOM
$packet=Join-Path $taskRoot 'frozen_user_stop001'
if(Test-Path -LiteralPath (Join-Path $packet 'FROZEN_BINDING.json')){throw 'Packet already bound'}
$packetFiles=@(Get-ChildItem -LiteralPath $packet -Recurse -File | Sort-Object FullName | ForEach-Object {
 [ordered]@{path=$_.FullName.Substring($packet.Length+1).Replace('\','/');bytes=$_.Length;sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}
})
[ordered]@{frozen_at_utc=[DateTime]::UtcNow.ToString('o');evidence='AUTHOR_RESEARCH';review='INDEPENDENT_REVIEW_NOT_RUN_USER_STOP';original_candidate_bytes_unchanged=$true;source_scope='SOURCE_BINDING.json';files=$packetFiles;note='Hashing is preservation, not semantic validation; no mathematics after stop.'} | ConvertTo-Json -Depth 20 | Set-Content -LiteralPath (Join-Path $packet 'FROZEN_BINDING.json') -Encoding utf8NoBOM
$lines=@(Get-ChildItem -LiteralPath $packet -Recurse -File | Where-Object {$_.Name -ne 'CHECKSUMS.sha256'} | Sort-Object FullName | ForEach-Object{
 (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$_.FullName.Substring($packet.Length+1).Replace('\','/')
})
[IO.File]::WriteAllLines((Join-Path $packet 'CHECKSUMS.sha256'),$lines,[Text.UTF8Encoding]::new($false))
$package=@()
foreach($f in Get-ChildItem -LiteralPath $taskRoot -Recurse -File | Sort-Object FullName){
 $rel=Relative $f.FullName
 $classification='STAGE_MATH_OR_VISIBLE_OPERATIONAL_EVIDENCE_FOR_ROOT_PRIVATE_ARCHIVE'
 if($rel -match 'PUBLIC_RETRIEVAL|PUBLIC_QUERY_RESPONSE|PUBLIC_QUERY_001'){ $classification='LOCAL_ONLY_PUBLIC_RETRIEVAL_PAYLOAD'}
 if($f.Extension -eq '.log'){ $classification='ORIGINAL_MATH_LOG_LOCAL_RETAIN; exact_txt_alias_is_archive_evidence'}
 if($rel -eq 'USAGE_LEDGER.jsonl'){ $classification='LOCAL_OPERATIONAL_LEDGER; final_qualification_md_is_archive_summary'}
 $package += [ordered]@{path=$rel;bytes=$f.Length;sha256=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant();packaging_scope=$classification}
}
[ordered]@{created_at_utc=[DateTime]::UtcNow.ToString('o');note='Scope inventory before final seal; no publication done by mathematical lead. No private model streams or full public corpora exported. Root applies final guard.';files=$package} | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $taskRoot 'PACKAGING_INVENTORY.json') -Encoding utf8NoBOM
[ordered]@{status='METADATA_BOUND';authors=$spawn.Count;steers=$steers.Count;closes=$closes.Count;reviewers=0;verifier=0;packet_file_count=$packetFiles.Count;packet_checksums_sha256=(Get-FileHash -LiteralPath (Join-Path $packet 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant()} | ConvertTo-Json

