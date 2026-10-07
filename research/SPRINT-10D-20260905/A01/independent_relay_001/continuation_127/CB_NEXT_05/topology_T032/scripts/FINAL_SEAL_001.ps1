$ErrorActionPreference='Stop'
$taskStage=(Resolve-Path -LiteralPath 'results/c018_topology/T032').Path
$utf8=[Text.UTF8Encoding]::new($false)
$required=@('RESULT.md','STATE_DELTA.json','RESUME.md','PAUSE_HANDOFF.md','ROUTE_SELF_REVIEW.md','ROUTE_SELF_REVIEW_FINAL_ADDENDUM.md','DEPENDENCY_GRAPH.mmd','ROLE_REGISTRY.json','REQUEST_RECORD.json','TASK_TO_RESULT.md','REVIEW_COVERAGE.md','LOCAL_ONLY_INVENTORY_001.json','ARCHIVE_SCOPE.md','ARCHIVE_SCOPE_FINAL_ADDENDUM.md','COMPUTATION_ACCOUNT.md','FINAL_INTEGRITY_AUDIT_002.json','FINAL_SCOPE_ADJUDICATION_003.md','candidate002/STATEMENT.md','candidate002/PROOF.md','candidate002/DEPENDENCIES.md','candidate002/FROZEN_BINDING.json','reviews/R1/INITIAL_REPORT.md','reviews/R2/INITIAL_REPORT.md','reviews/R1/ADDENDUM_001.md','reviews/R2/ADDENDUM_001.md')
function Digest([string]$path){(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()}
function WriteNew([string]$name,[string]$content){
  $p=Join-Path $taskStage $name
  if(Test-Path -LiteralPath $p){throw "Refuse overwrite $name"}
  [IO.File]::WriteAllText($p,$content,$utf8)
}
foreach($n in $required){if(-not (Test-Path -LiteralPath (Join-Path $taskStage $n))){throw "Missing required $n"}}
foreach($n in @('FINAL_READY.json','CHECKSUMS.sha256','FINAL_SEAL_EXECUTION.json')){if(Test-Path -LiteralPath (Join-Path $taskStage $n)){throw "Already sealed or partial prior seal: $n"}}
$roles=Get-Content -LiteralPath (Join-Path $taskStage 'ROLE_REGISTRY.json') -Raw | ConvertFrom-Json
if($roles.owned_live_roles -ne 0 -or $roles.owned_pending_requests -ne 0){throw 'Owned work not safe'}
if(@($roles.roles).Count -ne 5){throw 'Unexpected role count'}
foreach($r in $roles.roles){if(-not $r.completed_observed -or -not $r.normally_closed -or $null -eq $r.actual_close_return.previous_status.completed){throw 'Missing real completed close'}}
$req=Get-Content -LiteralPath (Join-Path $taskStage 'REQUEST_RECORD.json') -Raw | ConvertFrom-Json
if($req.owned_pending -ne 0 -or $req.fresh_calls_pending -ne 0){throw 'Pending request'}
$loc=Get-Content -LiteralPath (Join-Path $taskStage 'LOCAL_ONLY_INVENTORY_001.json') -Raw | ConvertFrom-Json
foreach($e in $loc.entries){
  $p=Join-Path $taskStage $e.path
  if((Digest $p) -ne $e.sha256 -or (Get-Item -LiteralPath $p).Length -ne $e.bytes){throw "LOCAL_ONLY binding mismatch $($e.path)"}
}
$integrity=Get-Content -LiteralPath (Join-Path $taskStage 'FINAL_INTEGRITY_AUDIT_002.json') -Raw | ConvertFrom-Json
if($integrity.candidate_mismatch_count -ne 0 -or $integrity.review_mismatch_count -ne 0){throw 'Earlier integrity mismatch'}
$ex=[ordered]@{
  recorded_utc=[DateTime]::UtcNow.ToString('o')
  script='scripts/FINAL_SEAL_001.ps1'
  script_sha256=(Digest (Join-Path $taskStage 'scripts/FINAL_SEAL_001.ps1'))
  execution_scope='Metadata and safe-process seal only, not mathematical verification'
  required_files_present=$required.Count
  owned_roles_completed_closed=5
  owned_pending=0
  local_only_entries_rechecked=@($loc.entries).Count
  checksum_policy='All stage files except root CHECKSUMS.sha256 and root FINAL_READY.json; no self-hash cycle'
  old_bytes_not_modified=$true
}
WriteNew 'FINAL_SEAL_EXECUTION.json' ((ConvertTo-Json -InputObject $ex -Depth 6)+[Environment]::NewLine)
$files=@(Get-ChildItem -LiteralPath $taskStage -File -Recurse | Where-Object {$_.FullName -ne (Join-Path $taskStage 'CHECKSUMS.sha256') -and $_.FullName -ne (Join-Path $taskStage 'FINAL_READY.json')} | Sort-Object FullName)
$lines=@()
foreach($f in $files){
  $relative=[IO.Path]::GetRelativePath($taskStage,$f.FullName).Replace('\','/')
  $lines += (Digest $f.FullName)+'  '+$relative
}
WriteNew 'CHECKSUMS.sha256' (($lines -join [char]10)+[char]10)
$verified=0
foreach($line in (Get-Content -LiteralPath (Join-Path $taskStage 'CHECKSUMS.sha256'))){
  if($line -notmatch '^([a-f0-9]{64})  (.+)$'){throw 'Malformed final checksum'}
  $expected=$Matches[1];$name=$Matches[2]
  if((Digest (Join-Path $taskStage $name)) -ne $expected){throw "Final checksum mismatch $name"}
  $verified++
}
$bindings=@()
foreach($n in $required){
  $p=Join-Path $taskStage $n
  $bindings += [ordered]@{path=$n;bytes=(Get-Item -LiteralPath $p).Length;sha256=(Digest $p)}
}
$now=[DateTime]::UtcNow
if($now -ge [DateTime]::Parse('2026-10-07T21:07:39Z').ToUniversalTime()){throw 'Hard deadline exceeded before marker'}
$ready=[ordered]@{
  problem_id='c018_topology/T032'
  stage='CB-NEXT-05'
  same_lead_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
  recorded_utc=$now.ToString('o')
  T0_utc='2026-10-07T18:07:39Z'
  elapsed_seconds=[Math]::Round(($now-[DateTime]::Parse('2026-10-07T18:07:39Z').ToUniversalTime()).TotalSeconds,3)
  safe_to_pause=$true
  meaning='Owned work complete, saved and normally closed; main may return normally for ROOT-supported pause/readback/archive'
  goal_control='ROOT-reported paused; no Goal API, activation, resume or completion by mathematical lead'
  main_turn='Ready to return normally; no exit code claimed before actual return'
  terminal_verdict='CHECKPOINT'
  CB='UNRESOLVED'
  SC='UNRESOLVED'
  scoped_object='candidate002, with two independent native reviews and separately bound clarification addenda'
  new_matched_state=$false
  new_protected_matching_range=$false
  original_equal_data_endpoint=$false
  first_open_arrow='Useful correction of the actual complete two-wall residual from the same source-constrained real motions with full moving-wall and strong nonlinear costs'
  next_decision='Stop automatic corrugation-to-matching expansion at the tested boundary; retain the exact local tool and failed target tests'
  owned_roles_spawned=5
  owned_roles_completed_normally_closed=5
  owned_live_roles=0
  owned_pending_requests=0
  local_native_call_counts=$req.call_counts_issued
  proof_service=[ordered]@{issued=0;returned=0;pending=0;status='NOT_SUBMITTED';known_denials_not_retried=$true}
  formalization='NOT_FORMALIZED'
  backend_identity='UNKNOWN'
  global_queue='UNKNOWN'
  legacy34478='UNKNOWN_UNTOUCHED'
  no_next_batch=$true
  archive_and_goal_owner='ROOT'
  publication_performed_by_math_lead=$false
  checksum_file='CHECKSUMS.sha256'
  checksum_sha256=(Digest (Join-Path $taskStage 'CHECKSUMS.sha256'))
  checksum_entries_verified=$verified
  checksum_exclusions=@('CHECKSUMS.sha256 self','FINAL_READY.json written last')
  local_only_count=@($loc.entries).Count
  required_bindings=$bindings
}
WriteNew 'FINAL_READY.json' ((ConvertTo-Json -InputObject $ready -Depth 20)+[Environment]::NewLine)
[ordered]@{safe_to_pause=$true;owned_closed=5;pending=0;checksum_entries_verified=$verified;checksum_sha256=$ready.checksum_sha256;final_ready_sha256=(Digest (Join-Path $taskStage 'FINAL_READY.json'));recorded_utc=$ready.recorded_utc;stage_verdict='CHECKPOINT';proof_service='NOT_SUBMITTED'} | ConvertTo-Json -Depth 4
