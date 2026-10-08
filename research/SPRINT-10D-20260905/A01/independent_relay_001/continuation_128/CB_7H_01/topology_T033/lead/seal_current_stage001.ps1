$ErrorActionPreference='Stop'
$taskBase=(Resolve-Path 'results/c018_topology/T033').Path
function TaskHash([string]$rel){(Get-FileHash -LiteralPath (Join-Path $taskBase $rel) -Algorithm SHA256).Hash.ToLower()}
function WriteNew([string]$rel,[string]$s){$p=Join-Path $taskBase $rel;if(Test-Path -LiteralPath $p){throw ('Preserve existing '+$rel)};[IO.File]::WriteAllText($p,$s+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))}
foreach($rel in @('RESULT.md','RESUME.md','PAUSE_HANDOFF.md','ROUTE_SELF_REVIEW.md','STATE_DELTA.json','ROLE_REGISTRY.json','REQUEST_RECORD.json','TASK_TO_RESULT.md','REVIEW_COVERAGE.md','FINAL_REVIEW_BINDING_001.json','FINAL_BOUND_INPUT_READBACK_001.json','LOCAL_ONLY_INVENTORY_002.json','ARCHIVE_SCOPE_FINAL_002.md')){if(-not(Test-Path -LiteralPath (Join-Path $taskBase $rel))){throw ('Missing '+$rel)}}
$roles=Get-Content -Raw -LiteralPath (Join-Path $taskBase 'ROLE_REGISTRY.json')|ConvertFrom-Json
if($roles.child_count -ne 20 -or -not $roles.all_owned_children_completed_then_closed -or $roles.owned_pending_children -ne 0){throw 'Owned lifecycle not safe'}
foreach($role in $roles.roles){foreach($rel in $role.close_receipts){$c=Get-Content -Raw -LiteralPath (Join-Path $taskBase $rel)|ConvertFrom-Json;if($c.actual_return){$c=$c.actual_return};if($null -eq $c.previous_status.completed){throw ('Closure lacks completed '+$role.role)}}}
$local=Get-Content -Raw -LiteralPath (Join-Path $taskBase 'LOCAL_ONLY_INVENTORY_002.json')|ConvertFrom-Json
$excluded=[Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
foreach($f in $local.files){if((TaskHash $f.path) -ne $f.sha256){throw ('LOCAL_ONLY file changed '+$f.path)};[void]$excluded.Add($f.path)}
foreach($f in @('CHECKSUMS.sha256','FINAL_READY.json','SEAL_READBACK_001.json')){[void]$excluded.Add($f)}
$lines=@();$included=@()
foreach($f in (Get-ChildItem -LiteralPath $taskBase -File -Recurse|Sort-Object FullName)){
 $rel=[IO.Path]::GetRelativePath($taskBase,$f.FullName).Replace('\','/')
 if($excluded.Contains($rel)){continue}
 $hash=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLower()
 $lines += $hash+'  '+$rel
 $included += [ordered]@{path=$rel;bytes=$f.Length;sha256=$hash}
}
WriteNew 'CHECKSUMS.sha256' ($lines -join "`n")
$n=0
foreach($line in (Get-Content -LiteralPath (Join-Path $taskBase 'CHECKSUMS.sha256'))){if($line -notmatch '^([0-9a-f]{64})  (.+)$'){throw 'Invalid checksum line'};$expected=$Matches[1];$rel=$Matches[2];if((TaskHash $rel) -ne $expected){throw ('Readback mismatch '+$rel)};$n++}
$review=Get-Content -Raw -LiteralPath (Join-Path $taskBase 'FINAL_REVIEW_BINDING_001.json')|ConvertFrom-Json
foreach($r in $review.inputs){if((TaskHash ('final_candidate002/'+$r.path)) -ne $r.sha256){throw 'Frozen input mismatch at seal'}}
foreach($r in $review.reviews){foreach($a in $r.artifacts){if((TaskHash $a.path) -ne $a.sha256){throw 'Review mismatch at seal'}}}
$jsonCount=0
foreach($f in $included|Where-Object {$_.path.EndsWith('.json')}){Get-Content -Raw -LiteralPath (Join-Path $taskBase $f.path)|ConvertFrom-Json|Out-Null;$jsonCount++}
$now=[DateTime]::UtcNow
$elapsed=($now-[DateTime]::Parse('2026-10-07T21:11:19Z').ToUniversalTime()).TotalMinutes
$readback=[ordered]@{created_utc=$now.ToString('o');checksum_files_verified=$n;local_only_files_verified=$local.files.Count;included_json_files_parsed=$jsonCount;checksum_sha256=(TaskHash 'CHECKSUMS.sha256');frozen_payload_verified=15;review_artifacts_verified=16;owned_completed_normal_closes=20;exact_task_elapsed_minutes=[Math]::Round($elapsed,3);scope='Filesystem integrity and actual lifecycle only, not a new proof verdict or remote archive';excluded_to_avoid_self_reference=@('CHECKSUMS.sha256','FINAL_READY.json','SEAL_READBACK_001.json');local_only_inventory_sha256=(TaskHash 'LOCAL_ONLY_INVENTORY_002.json')}
WriteNew 'SEAL_READBACK_001.json' ($readback|ConvertTo-Json -Depth 6)
$keyHashes=@()
foreach($rel in @('RESULT.md','RESUME.md','PAUSE_HANDOFF.md','STATE_DELTA.json','ROLE_REGISTRY.json','REQUEST_RECORD.json','TASK_TO_RESULT_RECEIPTS_004.json','FINAL_REVIEW_BINDING_001.json','FINAL_BOUND_INPUT_READBACK_001.json','LOCAL_ONLY_INVENTORY_002.json','ARCHIVE_SCOPE_FINAL_002.md','CHECKSUMS.sha256','SEAL_READBACK_001.json')){$keyHashes += [ordered]@{path=$rel;sha256=(TaskHash $rel)}}
$ready=[ordered]@{created_utc=[DateTime]::UtcNow.ToString('o');problem_id='c018_topology/T033';stage='CB-7H-01';same_native_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';T0='2026-10-07T21:11:19Z';hard_end='2026-10-08T04:11:19Z';stop_reason='RESEARCH_BOUNDARY';safe_to_pause=$true;terminal_verdict='CHECKPOINT';CB='UNRESOLVED';SC='UNRESOLVED';scoped_independent_review='Four whole-chain independent native reports on unchanged final_candidate002 only';new_matched_state_or_protected_range=$false;all_owned_children_completed_then_normally_closed=$true;owned_children_issued=20;owned_children_closed=20;owned_children_pending=0;proof_service_issued=0;proof_service_returned=0;proof_service_pending=0;proof_service='NOT_SUBMITTED';formalization='NOT_FORMALIZED';backend_global_queue='UNKNOWN';legacy34478='UNKNOWN_UNTOUCHED';goal_state='ROOT last reported control-plane paused; no Goal API by M';main_turn='Current finite main turn returning normally after this safe seal';root_archive='NOT_PERFORMED_BY_M; ROOT owns publication/readback';automatic_next_batch=$false;frozen_binding_sha256=$review.frozen_binding_sha256;hashes=$keyHashes;checksum_file_count=$n;local_only_file_count=$local.files.Count;integrity_is_not_mathematical_promotion=$true}
WriteNew 'FINAL_READY.json' ($ready|ConvertTo-Json -Depth 8)
$roundtrip=Get-Content -Raw -LiteralPath (Join-Path $taskBase 'FINAL_READY.json')|ConvertFrom-Json
if(-not $roundtrip.safe_to_pause -or $roundtrip.owned_children_pending -ne 0){throw 'Final marker readback failed'}
[ordered]@{final_ready_sha256=(TaskHash 'FINAL_READY.json');safe_to_pause=$roundtrip.safe_to_pause;curated_files_verified=$n;local_only_files_verified=$local.files.Count;json_files_parsed=$jsonCount;owned_completed_closes=20;elapsed_minutes=$readback.exact_task_elapsed_minutes;final_ready_created_utc=$roundtrip.created_utc}|ConvertTo-Json
