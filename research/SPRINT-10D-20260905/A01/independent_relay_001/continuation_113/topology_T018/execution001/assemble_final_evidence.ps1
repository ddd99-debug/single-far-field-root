$ErrorActionPreference='Stop'
$stage=(Resolve-Path -LiteralPath 'results/c018_topology/T018').Path
$packet=Join-Path $stage 'review_packet002'
foreach($name in @('STATEMENT.md','PROOF.md')){
 $dest=Join-Path $stage $name
 if(Test-Path -LiteralPath $dest){throw "Refuse to overwrite alias $name"}
 Copy-Item -LiteralPath (Join-Path $packet $name) -Destination $dest
}
$bindPaths=@('review_packet001/BINDING.json','review_packet001/PROOF.md','review_packet002/BINDING.json','review_packet002/STATEMENT.md','review_packet002/PROOF.md','review_packet002/REPAIR_TEXT_DIFF.json','STATEMENT.md','PROOF.md','reviews/R1/FIRST_REPORT.md','reviews/R1/PACKET002_ADDENDUM.md','reviews/R2/FIRST_REPORT.md','reviews/R2/PACKET002_ADDENDUM.md')
$bindings=@($bindPaths|ForEach-Object{$f=Get-Item -LiteralPath (Join-Path $stage $_);[pscustomobject]@{path=$_;bytes=$f.Length;sha256=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}})
[IO.File]::WriteAllText((Join-Path $stage 'EVIDENCE_BINDINGS.json'),([pscustomobject]@{selected_packet='review_packet002';utc=[DateTime]::UtcNow.ToString('o');scope='limited independent informal reconstruction, not service acceptance or new protected range';files=$bindings}|ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
$aliasDir=Join-Path $stage 'evidence_text'
New-Item -ItemType Directory -Path $aliasDir -ErrorAction Stop | Out-Null
$aliases=@(foreach($role in @('R1','R2')){
 foreach($f in (Get-ChildItem -LiteralPath (Join-Path $stage "reviews/$role") -File | Where-Object Extension -eq '.log')){
  $dest=Join-Path $aliasDir ($role+'_'+$f.Name+'.txt')
  Copy-Item -LiteralPath $f.FullName -Destination $dest
  $h=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
  $a=(Get-FileHash -LiteralPath $dest -Algorithm SHA256).Hash.ToLowerInvariant()
  if($h -ne $a){throw 'Alias mismatch'}
  [pscustomobject]@{source=$f.FullName.Substring($stage.Length+1).Replace('\','/');alias=$dest.Substring($stage.Length+1).Replace('\','/');bytes=$f.Length;source_sha256=$h;alias_sha256=$a;scope='exact reviewer packet hash/byte check output, not numeric scattering certificate or private model stream'}
 }
})
[IO.File]::WriteAllText((Join-Path $stage 'MATHEMATICAL_LOG_ALIASES.json'),($aliases|ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
$roles=@(
 [pscustomobject]@{role='A';kind='AUTHOR';id='01a10a60-c6df-7a32-aa8f-f94c4b88aecc';receipt='execution001/AUTHOR_A_CLOSE_ACTUAL.json'},
 [pscustomobject]@{role='B';kind='AUTHOR';id='01a10a60-c7d2-7531-ab2c-59a6597e6d8c';receipt='execution001/AUTHOR_B_CLOSE_ACTUAL.json'},
 [pscustomobject]@{role='C';kind='AUTHOR';id='01a10a60-c992-7743-be80-f76dc1c496f0';receipt='execution001/AUTHOR_C_CLOSE_ACTUAL.json'},
 [pscustomobject]@{role='R1';kind='NONAUTHOR';id='01a10a9a-c989-7561-8bd9-430d6c8b8b8b';receipt='execution001/REVIEW_R1_CLOSE_ACTUAL.json'},
 [pscustomobject]@{role='R2';kind='NONAUTHOR';id='01a10a9a-caa6-72e1-9bce-9708d65c7be2';receipt='execution001/REVIEW_R2_CLOSE_ACTUAL.json'}
)
$roleRows=@(foreach($r in $roles){$ret=Get-Content -LiteralPath (Join-Path $stage $r.receipt) -Raw|ConvertFrom-Json;if($null -eq $ret.actual_return.previous_status.completed){throw "Unclosed $($r.role)"}; [pscustomobject]@{role=$r.role;kind=$r.kind;id=$r.id;requested_model='gpt-6-astra';requested_reasoning_effort='ultra';fork_context=$false;actual_backend='UNKNOWN';returned=$true;closed=$true;close_receipt=$r.receipt;descendants_reported=0}})
$request=[pscustomobject]@{stage='C113/T018';native_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';RH_MODE='RETHLAS_ONLY';roles=$roleRows;authors_issued=3;authors_returned_closed=3;reviewers_issued=2;reviewers_returned_closed=2;new_child_contexts=5;peak_including_lead=4;owned_pending=0;service_requests=0;memory_requests=0;actual_service_status='NOT_EXECUTED/NO_MATHEMATICAL_VERDICT';hidden_global_queue='UNKNOWN';Goal_actions=0;dispatch_receipts=@('execution001/AUTHOR_DISPATCH_ACTUAL.json','execution001/REVIEW_DISPATCH001_ACTUAL.json','execution001/REVIEW_PACKET002_REQUESTS_ACTUAL.json');receipt_inventory=@(Get-ChildItem -LiteralPath (Join-Path $stage 'execution001') -File -Filter '*.json'|Sort-Object Name|ForEach-Object{$_.Name})}
[IO.File]::WriteAllText((Join-Path $stage 'REQUEST_RECORD.json'),($request|ConvertTo-Json -Depth 10),[Text.UTF8Encoding]::new($false))
$state=[pscustomobject]@{stage='C113';problem_id='c018_topology/T018';baseline='eac923c9d14d15485c5b3537ae128502d3cd7ca2';native_goal_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';terminal_verdict='CHECKPOINT';terminal_contribution='NO_NEW_TERMINAL_BRIDGE';CB='UNRESOLVED';SC='UNRESOLVED';new_exact_zero_control_states=0;new_protected_intervals=0;old_sufficient_coverage_enlarged=$false;auxiliary_incident_removed=$false;selected_packet='review_packet002';selected_evidence='INDEPENDENT_INFORMAL_RECONSTRUCTION_OF_EXPLICIT_CONDITIONAL_CLAIMS';first_packet_literal_finding='unsupported ancillary V_P nonvanishing; R2 AUDIT_FAILED, R1 miss acknowledged';repair='withdraw assertion and clarify D_t/R_t/outer recovery norm scope; originals preserved';independent_reviewers_returned_closed=2;authors_returned_closed=3;owned_pending=0;service_calls=0;service_status='NOT_EXECUTED/NO_MATHEMATICAL_VERDICT';formalization='NOT_FORMALIZED';memory_retry_or_bypass=0;Goal_status='NOT_ATTESTED_BY_MATH_ROLE';Goal_actions=0;archive_actions=0;backend='UNKNOWN';hidden_global_queue='UNKNOWN';automatic_next_stage=$false;first_open_arrow='actual constrained full responses -> favorable signed complete joint feedback on a demonstrably new protected region, with transport/low/constant/center and full domain costs';decision='Stop automatic expansion at this researched boundary; any separately authorized discovery can test the actual signed estimate without assuming a preverified new inverse';recorded_at_utc=[DateTime]::UtcNow.ToString('o')}
[IO.File]::WriteAllText((Join-Path $stage 'STATE_DELTA.json'),($state|ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
[pscustomobject]@{evidence_files=$bindings.Count;exact_log_aliases=$aliases.Count;closed_roles=$roleRows.Count;pending=0;selected_proof_sha256=($bindings|Where-Object path -eq 'review_packet002/PROOF.md').sha256;utc=[DateTime]::UtcNow.ToString('o')}|ConvertTo-Json
