$ErrorActionPreference='Stop'
$root=(Get-Location).Path
$stage=Join-Path $root 'results/c018_topology/T026'
$enc=[Text.UTF8Encoding]::new($false)
$check=Get-Content -LiteralPath (Join-Path $stage 'records/SAFE_CLOSE_CHECK.json') -Raw|ConvertFrom-Json
if($check.owned_pending -ne 0 -or $check.authors_actually_closed -ne 3 -or $check.input_mismatches -ne 0){throw 'Unsafe stage'}
$checksumPath=Join-Path $stage 'CHECKSUMS.sha256'
$readyPath=Join-Path $stage 'FINAL_READY.json'
if((Test-Path -LiteralPath $checksumPath) -or (Test-Path -LiteralPath $readyPath)){throw 'Refuse reseal'}
$entries=@()
foreach($f in (Get-ChildItem -LiteralPath $stage -Recurse -File|Sort-Object FullName)){
 $rel=$f.FullName.Substring($stage.Length+1).Replace('\','/')
 if($rel -eq 'CHECKSUMS.sha256' -or $rel -eq 'FINAL_READY.json'){continue}
 $entries+=[ordered]@{path=$rel;bytes=$f.Length;sha256=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLower()}
}
$lines=@($entries|ForEach-Object {$_.sha256+'  '+$_.path})
[IO.File]::WriteAllText($checksumPath,($lines -join [Environment]::NewLine)+[Environment]::NewLine,$enc)
foreach($e in $entries){
 $h=(Get-FileHash -LiteralPath (Join-Path $stage $e.path) -Algorithm SHA256).Hash.ToLower()
 if($h -ne $e.sha256){throw "Changed while sealing: $($e.path)"}
}
$bindings=@()
foreach($n in @('RESULT.md','STATE_DELTA.json','ROLE_REGISTRY.json','REQUEST_RECORD.json','TASK_TO_RESULT.json','records/SAFE_CLOSE_CHECK.json','records/FINAL_INPUT_READBACK.json')){
 $f=Get-Item -LiteralPath (Join-Path $stage $n)
 $bindings+=[ordered]@{path=$n;bytes=$f.Length;sha256=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLower()}
}
$ready=[ordered]@{
 schema='c121-t026-finite-safe-boundary-v1'
 utc=[DateTime]::UtcNow.ToString('o')
 problem_id='c018_topology/T026'
 stage='C121'
 same_native_goal_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
 baseline='185919ed65a9bdb18bc7a0320cd3ee3e62a50ed3'
 safe_to_pause=$true
 terminal_verdict='CHECKPOINT'
 scientific_scope='E unclosed full original-p construction; noncarrying author M screens; NO_NEW_TERMINAL_BRIDGE'
 CB='UNRESOLVED'
 SC='UNRESOLVED'
 actual_pair_or_controlled_nearroot=$false
 new_state_or_geometric_coverage=$false
 evidence='AUTHOR_RESEARCH'
 authors_completed_and_actually_closed=3
 independent_reviewers=0
 review_status='NOT_DISPATCHED_NO_NEW_CARRYING_OBJECT'
 verifier_requests=0
 verifier_status='NOT_SUBMITTED'
 formalization='NOT_FORMALIZED'
 native_owned_issued=21
 native_owned_returned=21
 owned_pending_requests=0
 pending_admin_processes=0
 hidden_backend_and_global_queues='UNKNOWN'
 legacy34478='UNKNOWN_UNTOUCHED'
 goal_actions_by_math_role=0
 goal_status='NOT_QUERIED_OR_ATTESTED'
 lifecycle_handoff='Outer root owns supported same-Goal pause/readback; this marker does not perform it'
 archive_actions_by_math_role=0
 automatic_C122=$false
 next_decision='Freeze automatic source-only repair; future separately authorized discovery may test a concrete joint REAL-wall correction without a prevalidated inverse requirement'
 checksum_file='CHECKSUMS.sha256'
 checksum_sha256=(Get-FileHash -LiteralPath $checksumPath -Algorithm SHA256).Hash.ToLower()
 checksum_entries=$entries.Count
 checksum_exclusions=@('CHECKSUMS.sha256','FINAL_READY.json')
 exact_scope_bindings=$bindings
}
[IO.File]::WriteAllText($readyPath,($ready|ConvertTo-Json -Depth 10),$enc)
[ordered]@{safe_to_pause=$true;checksum_entries=$entries.Count;checksum_sha256=$ready.checksum_sha256;final_ready_sha256=(Get-FileHash -LiteralPath $readyPath -Algorithm SHA256).Hash.ToLower();owned_pending=0;CB='UNRESOLVED';SC='UNRESOLVED';verdict='CHECKPOINT'}|ConvertTo-Json

