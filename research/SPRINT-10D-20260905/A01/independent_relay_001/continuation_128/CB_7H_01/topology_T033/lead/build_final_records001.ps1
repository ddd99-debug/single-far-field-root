$ErrorActionPreference='Stop'
$taskBase=(Resolve-Path 'results/c018_topology/T033').Path
function Write-TaskNew([string]$relative,[string]$content){
  $p=Join-Path $taskBase $relative
  if(Test-Path -LiteralPath $p){throw ('Preserve existing '+$relative)}
  [IO.File]::WriteAllText($p,$content+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
}
function TaskHash([string]$relative){(Get-FileHash -LiteralPath (Join-Path $taskBase $relative) -Algorithm SHA256).Hash.ToLower()}
$life=Get-Content -Raw -LiteralPath (Join-Path $taskBase 'TASK_TO_RESULT_RECEIPTS_004.json')|ConvertFrom-Json
if($life.unique_children -ne 20 -or $life.normal_completed_closes -ne 20){throw 'Owned lifecycle not closed'}
if(@($life.roles|Where-Object {-not $_.completed_normal_close}).Count){throw 'Open owned role'}
$spawns=@($life.requests|Where-Object {$_.issued -and $_.kind -eq 'spawn_agent'})
if(@($spawns|Where-Object {$_.model -ne 'gpt-6-astra' -or $_.effort -ne 'ultra' -or $_.fork_context}).Count){throw 'Unexpected recorded spawn settings'}
$review=Get-Content -Raw -LiteralPath (Join-Path $taskBase 'FINAL_REVIEW_BINDING_001.json')|ConvertFrom-Json
$checked=@()
foreach($r in $review.inputs){
 $rel='final_candidate002/'+$r.path
 if((TaskHash $rel) -ne $r.sha256){throw ('Frozen input changed '+$rel)}
 $checked += [ordered]@{path=$rel;sha256=$r.sha256;matches=$true}
}
foreach($r in $review.reviews){
 foreach($a in $r.artifacts){
  if((TaskHash $a.path) -ne $a.sha256){throw ('Review artifact changed '+$a.path)}
  $checked += [ordered]@{path=$a.path;sha256=$a.sha256;matches=$true}
 }
 if((TaskHash $r.normal_close) -ne $r.close_sha256){throw ('Review closure changed '+$r.role)}
}
if((TaskHash 'final_candidate002/FROZEN_BINDING.json') -ne $review.frozen_binding_sha256){throw 'Frozen binding changed'}
$s5dir=Join-Path $taskBase 'route_B/static_author_S5'
$s5checks=Get-Content -LiteralPath (Join-Path $s5dir 'CHECKSUMS.sha256')
$s5n=0
foreach($line in $s5checks){
 if($line -match '^([0-9a-fA-F]{64})\s+\*?(.+)$'){
  $p=Join-Path $s5dir $Matches[2]
  if((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() -ne $Matches[1].ToLower()){throw 'S5 checksum changed'}
  $s5n++
 }
}
$roles=[ordered]@{created_utc=[DateTime]::UtcNow.ToString('o');problem_id='c018_topology/T033';stage='CB-7H-01';main='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';child_count=20;author_count=13;early_scoped_reviewers=3;final_whole_chain_reviewers=4;logical_contexts_including_main=21;actual_peak_including_main=4;roles=$life.roles;all_owned_children_completed_then_closed=$true;owned_pending_children=0;legacy34478='UNKNOWN_UNTOUCHED';hidden_global_queue='UNKNOWN';requested_model='gpt-6-astra';requested_effort='ultra';backend='UNKNOWN';speed='FAST_UNCONFIRMED';no_descendants_authorized=$true;native_receipt_inventory='TASK_TO_RESULT_RECEIPTS_004.json';qualification='B original full spawn return MISSING; recovery is actual ID only. Historical unrelated B1 running-close-not_found remains historical UNKNOWN, not one of these current closures.'}
Write-TaskNew 'ROLE_REGISTRY.json' ($roles|ConvertTo-Json -Depth 12)
$md=@('# Actual role-to-result ledger','', 'All current20 child roles completed before their normal close. This is not a hidden backend request count.','', '| Role | Native UUID | Output | Actual close |','|---|---|---|---|')
foreach($r in $life.roles){$md += ('| '+$r.role+' | '+$r.agent_id+' | '+$r.output_directory+' | completed -> normal close |')}
$md += @('','Saved exact dispatch/update/wait/close arguments and returns are bound in TASK_TO_RESULT_RECEIPTS_004.json. Every actually issued spawn requested Astra/ultra and fork_context=false. The C2 original and FINAL_R4 planned argument files are preserved UNISSUED plans, not extra requests. B original full return is MISSING; its actual child ID recovery is explicitly qualified.','', 'S5 followed its one queued M instruction through004–006 and returned normally; wait005 and normal_close001 are the completion/closure source. Reports or file existence alone were not used to close it. Earlier Q reviews cover only review_candidate001; R1–R4 cover all of final_candidate002 and supplement, not later author work.')
Write-TaskNew 'TASK_TO_RESULT.md' ($md -join "`n")
$request=[ordered]@{created_utc=[DateTime]::UtcNow.ToString('o');inventory='TASK_TO_RESULT_RECEIPTS_004.json';inventory_sha256=(TaskHash 'TASK_TO_RESULT_RECEIPTS_004.json');issued_counts=$life.issued_counts;total_visible_native_calls=94;current_owned_model_contexts_open=0;current_proof_service_issued=0;current_proof_service_returned=0;current_proof_service_pending=0;proof_service='NOT_SUBMITTED_KNOWN_DENIAL_NOT_RETRIED';memory='NOT_INITIALIZED_KNOWN_DENIAL_NOT_RETRIED';formalization='NOT_FORMALIZED';goal_git_account_operations_by_M=0;backend_requests='UNKNOWN';current_shell_background_requests_pending=0;unrelated_legacy_status='UNKNOWN_UNTOUCHED';missing_evidence='B original full successful spawn return MISSING; actual ID retained in recovery. No missing file is called a mathematical rejection.'}
Write-TaskNew 'REQUEST_RECORD.json' ($request|ConvertTo-Json -Depth 7)
$state=[ordered]@{created_utc=[DateTime]::UtcNow.ToString('o');problem_id='c018_topology/T033';stage='CB-7H-01';terminal_verdict='CHECKPOINT';report_labels=@('SCOPED_THEOREM_ONLY','NO_NEW_TERMINAL_BRIDGE');stop_reason='RESEARCH_BOUNDARY';CB='UNRESOLVED';SC='UNRESOLVED';fixed_original_incident_preserved=$true;exact_distinct_equal_data_pair=$false;full_CB_uniqueness=$false;controlled_nondiagonal_near_root=$false;new_protected_matched_range=$false;physical_increment=@('Qualitative actual finite lawful residual decrease when one whole member is a ball and residual is nonzero','Exact finite positive-radius generally disconnected original-plane configurations realizing full transverse response and cost limits');frozen_correctness='Four independent native whole-chain reports and separate M adjudication; no carrying gap or repair';frozen_packet='final_candidate002';frozen_binding_sha256=$review.frozen_binding_sha256;later_author_work='S4/M source-angle, deformed receiver, low-frequency sign, and S5 source/cut attempts are AUTHOR_RESEARCH outside packet';targeted_novelty='Only against fully read named originals; old shielding coverage retained; corpus/world firstness UNKNOWN';first_open_arrow='Same actual source/normal response on coupled nonspherical whole-CB materials implies a finite legal matching correction with complete tails, nonlinear and protected non-diagonal strong-geometry costs';unique_next_decision='Stop automatic tested-route extension; only a separately authorized finite discovery may attack the stated arrow without a preexisting inverse or near-root prerequisite';usage_latest_observed_utc='2026-10-08T01:51:31Z';usage_latest_weekly_used_percent=74;shared_increment_from_15_pp=59;exact_task_billing='UNKNOWN';all_owned_children_completed_then_closed=$true;owned_children=20;native_peak_with_main=4;proof_service='NOT_SUBMITTED';formalization='NOT_FORMALIZED';goal_control='ROOT reported paused; M performed no lifecycle API';root_archive='NOT_PERFORMED_BY_M';canonical_modified=$false;automatic_next_batch=$false;legacy34478='UNKNOWN_UNTOUCHED';global_queue='UNKNOWN'}
Write-TaskNew 'STATE_DELTA.json' ($state|ConvertTo-Json -Depth 8)
$readRows=@()
foreach($f in @('RESULT.md','SOURCE_READS.md','REQUEST_RECORD.md','STATE_DELTA.json','ROLE_REGISTRY.json','CLOSEOUT.json','CHECKSUMS.sha256')){
 $rel='route_B/static_author_S5/'+$f
 $readRows += [ordered]@{path=$rel;bytes=(Get-Item -LiteralPath (Join-Path $taskBase $rel)).Length;sha256=(TaskHash $rel);semantic_scope=$(if($f -in @('CLOSEOUT.json','CHECKSUMS.sha256')){'Integrity parse/check, not mathematical dependency'}else{'FULL in tool11dca3'})}
}
Write-TaskNew 'SOURCE_READS_M_011.json' ([ordered]@{created_utc=[DateTime]::UtcNow.ToString('o');reader='M';records=$readRows;S5_public_bodies='UNREAD by M, no theorem imported, hash inventory LOCAL_ONLY';note='The truncated broad rg output02d29a is PARTIAL navigation only.'}|ConvertTo-Json -Depth 7)
$localFiles=@(Get-ChildItem -LiteralPath (Join-Path $taskBase 'public_local_only') -File -Recurse)
$localFiles+=@(Get-ChildItem -LiteralPath (Join-Path $s5dir 'sources') -File -Recurse)
$localFiles+=@(Get-ChildItem -LiteralPath $taskBase -File | Where-Object {$_.Name -like 'USAGE_OBSERVATION_*.json' -or $_.Name -eq 'USAGE_LEDGER.jsonl'})
$localRows=@($localFiles|Sort-Object FullName -Unique|ForEach-Object {[ordered]@{path=[IO.Path]::GetRelativePath($taskBase,$_.FullName).Replace('\','/');bytes=$_.Length;sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLower();reason=$(if($_.Name -like 'USAGE*'){'Detailed aggregate account observation; LOCAL_ONLY; final report preserves dated scientific aggregate'}else{'Public source/retrieval body or raw retrieval/error evidence; LOCAL_ONLY'})}})
Write-TaskNew 'LOCAL_ONLY_INVENTORY_002.json' ([ordered]@{created_utc=[DateTime]::UtcNow.ToString('o');scope='Final current-stage public bodies and detailed quota observations; originals remain local and immutable';supersedes_for_archive='LOCAL_ONLY_INVENTORY_001.json retained unchanged';files=$localRows;semantic_read='Hash inventory is not semantic proof reading';private_hidden_transcripts_exported=$false}|ConvertTo-Json -Depth 6)
Write-TaskNew 'ARCHIVE_SCOPE_FINAL_002.md' @'
# Final archive qualification

Use ARCHIVE_SCOPE.md with LOCAL_ONLY_INVENTORY_002.json for the final exclusion list. The old001 inventory and all originals remain unchanged. S5 added three public retrieval/error files; detailed quota observations and ledger are also kept local. RESULT and STATE_DELTA retain only the dated aggregate needed to explain the finite budget; no task-specific billing attribution is invented.

Include all scoped mathematical proofs, failed derivations, author reports, exact cold reports/exposure/bindings, computation sources and literal outputs, privacy-safe visible prompts and actual lifecycle receipts, task/read/result maps and integrity records. No public source body, private hidden session, credentials or configuration dump is exported. Public-query descriptions and their local hashes remain reproducible. Source download failures are operational evidence, not mathematical rejection.

M has performed no publication. ROOT owns the additive private archive and its actual readback, using the existing policy. This final inventory is not a remote archive receipt or evidence of mathematical firstness. S5 public literature is diagnostic only and does not enter the four-review carrying corpus.
'@
Write-TaskNew 'FINAL_BOUND_INPUT_READBACK_001.json' ([ordered]@{checked_utc=[DateTime]::UtcNow.ToString('o');frozen_payload_files_checked=$review.inputs.Count;review_artifacts_checked=16;checks=$checked;frozen_binding_matches=$true;all_four_close_hashes_match=$true;S5_artifact_checksums_verified=$s5n;owned_completed_closes=20;mathematical_scope='Integrity only; full proof adjudication recorded separately';safe_to_seal_current_outputs=$true}|ConvertTo-Json -Depth 7)
[ordered]@{owned_children=20;completed_normal_closes=20;frozen_payload_verified=$review.inputs.Count;review_artifacts_verified=16;S5_hashes_verified=$s5n;local_only_files=$localRows.Count;new_records_written=9}|ConvertTo-Json
