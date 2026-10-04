$ErrorActionPreference = 'Stop'
$stage = [IO.Path]::GetFullPath('results/c018_topology/T016')
$utf8 = [Text.UTF8Encoding]::new($false)
function Save-Text([string]$relative, [string]$body) {
  $target = [IO.Path]::GetFullPath((Join-Path $stage $relative))
  if (-not $target.StartsWith($stage + [IO.Path]::DirectorySeparatorChar)) { throw 'Outside current stage' }
  [IO.File]::WriteAllText($target, $body + "`n", $utf8)
}
$names = @('ROLE_REGISTRY','REQUEST_LEDGER','COMPUTATION_ACCOUNT','ROLE_EXPOSURE','ROUTE_SELF_REVIEW')
$preserved = @()
foreach ($name in $names) {
  $source = Join-Path $stage ($name + '.md')
  $backup = Join-Path $stage ('execution001/' + $name + '_PRE_FINAL.md')
  if (Test-Path -LiteralPath $backup) { throw "Backup already exists: $backup" }
  Copy-Item -LiteralPath $source -Destination $backup
  $preserved += @{ source=($name+'.md'); preserved=('execution001/'+$name+'_PRE_FINAL.md'); sha256=(Get-FileHash -LiteralPath $backup -Algorithm SHA256).Hash.ToLowerInvariant() }
}
$roles = [IO.File]::ReadAllText((Join-Path $stage 'ROLE_REGISTRY.md'))
$roles = $roles.Replace('Dispatched after all authors closed; packet001 only; first report pending.', 'First report frozen and final returned; actual close_agent returned completed. See execution001/REVIEW_CLOSE_ACTUAL.json and reviews/R1/FIRST_REPORT_BINDING.json.')
$roles = $roles.Replace('Dispatched after all authors closed; same packet001; first report pending.', 'First report frozen and final returned; actual close_agent returned completed. See execution001/REVIEW_CLOSE_ACTUAL.json and reviews/R2/FREEZE.json.')
$roles = $roles.Replace('current reviewer phase has three including lead.', 'all five children are now closed; only the lead remains for safe closeout.')
$roles = $roles.Replace('No verifier call has yet been made at this snapshot.', 'One actual verifier call subsequently returned approval denial, without a mathematical verdict; no retry or owned pending request.')
Save-Text 'ROLE_REGISTRY.md' $roles
$requests = [IO.File]::ReadAllText((Join-Path $stage 'REQUEST_LEDGER.md'))
$requests = $requests.Replace('review-phase snapshot', 'final returned/closed snapshot')
$requests = $requests.Replace('Actually spawned; first report pending', 'First report frozen; final and close_agent returned completed')
$requests = $requests.Replace('| verify_proof_service | ZERO actual calls at this snapshot | verification_preparation001 is PREPARED_NOT_CALLED only |', '| verify_proof_service | ONE actual call; returned approval denial; no mathematical verdict; retries0 | verification001/ACTUAL_ARGUMENTS.json, ACTUAL_RETURN.json, ACTUAL_CALL_BINDING.json. Earlier preparation remains historically PREPARED_NOT_CALLED. |')
$requests = $requests.Replace('Reviewer-owned actual commands/requests remain the responsibility of their separately saved reports until they return; do not invent their pending count or global queue state.', 'Both reviewer finals have returned and declare no pending requests. Their reproduction commands and failures are saved in their own directories. Owned pending count is zero; hidden global queue remains UNKNOWN.')
$requests = $requests.Replace('After both first reports and any exact repair coverage, a single actual existing-channel request is authorized.', 'After both first reports and lead adjudication, the single actual existing-channel request was made and returned approval denial. No carrying repair or resubmission occurred.')
Save-Text 'REQUEST_LEDGER.md' $requests
$computation = [IO.File]::ReadAllText((Join-Path $stage 'COMPUTATION_ACCOUNT.md'))
$old = 'At this snapshot two actual independent review requests are running on packet001; their commands and outputs belong in their own reproduction directories. No verify_proof_service call has yet been made. The final service account will use actual return status only; timeout/approval refusal cannot be relabeled mathematical wrong or correct. Hidden backend/global queue UNKNOWN.'
$new = 'Both independent reviews returned and were closed. Their byte-copy reproductions ran only in new reviewer-owned directories and matched both mathematical outputs byte-for-byte. R1 records741 exact checks and15 lineage checks; R2 records691 structural/exact checks. Their checker/shell/wrapper errors are preserved separately from mathematics, with no change to packet001. One subsequent actual verify_proof_service call returned approval denial at2026-10-04T16:17:06Z. It produced no mathematical verdict; no retry or bypass was attempted. verification001 binds exact arguments and literal return. All owned commands/requests have returned; pending0. Hidden backend/global queue UNKNOWN.'
if (-not $computation.Contains($old)) { throw 'Computation pre-final text mismatch' }
Save-Text 'COMPUTATION_ACCOUNT.md' ($computation.Replace($old,$new))
$exposure = [IO.File]::ReadAllText((Join-Path $stage 'ROLE_EXPOSURE.md'))
$exposure = $exposure.Replace('Actual reviewer exposure and coverage will be bound to their returned first reports, not guessed in advance.', 'Actual reviewer exposure and coverage are now bound to reviews/R1/FIRST_REPORT_BINDING.json and reviews/R2/FREEZE.json and their source/exposure registries. Both first reports preceded any peer or service verdict; no later carrying edit occurred.')
Save-Text 'ROLE_EXPOSURE.md' $exposure
$self = [IO.File]::ReadAllText((Join-Path $stage 'ROUTE_SELF_REVIEW.md'))
Save-Text 'ROUTE_SELF_REVIEW.md' ($self + "`n## Final evidence addendum`n`nBoth fresh nonauthor reports independently support the exact local M1/M2 theorem and require no carrying repair. The actual service request returned only approval denial, so service acceptance remains absent. The earlier candidate-stage wording above is retained as chronological lead reasoning; RESULT and EVIDENCE_STATUS give final scope. All five child contexts are actually closed. No M3 or original-plane endpoint follows, and no automatic next stage is authorized.`n")
Save-Text 'execution001/FINAL_METADATA_CORRECTION.json' (@{ recorded_at=[DateTime]::UtcNow.ToString('o'); scope='Nonmathematical process/evidence synchronization only; frozen packet, reports and service bytes unchanged'; preserved=$preserved; service_actual_calls=1; service_mathematical_verdict=$null; child_contexts_created=5; child_contexts_closed=5; owned_pending=0 } | ConvertTo-Json -Depth 8)
$delta = @{
 stage='C111'; problem_id='c018_topology/T016'; predecessor='c018_topology/T015'; same_goal_native='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'; baseline='cbaa32ae53820cfde99cb9facde4fa1bc324070b'; terminal_verdict='CHECKPOINT';
 mathematical_scope=@{ M1='Actual complete-source N>108 and strict determinant derivative, independently reconstructed'; M2='Local complete SECTION-generated physical residual correction; geometry O(E), source/field O(E/t), paid legal margins'; M3='NOT_ESTABLISHED'; original_plane_pair_or_near_root='NOT_ESTABLISHED'; CB='UNRESOLVED'; SC='UNRESOLVED'; first_open_arrow='Protected actual zero-control range beyond OLD SECTION with complete source/field/geometry costs'; topology='Selected distinct strict-nested analytic ball-like materials; whole boundary and own exterior connected, SC and CB'; auxiliary_incident_remaining=$true };
 evidence=@{ packet='packet001'; independent_reports=2; report_verdicts=@('PROVED_AT_DECLARED_LOCAL_SCOPE','PROVED_AT_DECLARED_LOCAL_SCOPE'); service_actual_calls=1; service_status='RETURNED_APPROVAL_DENIAL'; service_verdict=$null; service_acceptance=$false; service_retries=0; formalization='NOT_FORMALIZED'; full_corpus_firstness='UNKNOWN'; backend='UNKNOWN' };
 process=@{ authors_created=3; authors_closed=3; reviewers_created=2; reviewers_closed=2; owned_pending=0; hidden_global_queue='UNKNOWN'; memory_init='RETURNED_APPROVAL_DENIAL'; file_research_after_denial='EXPLICITLY_AUTHORIZED'; goal_actions=0; git_actions=0; publication_actions=0; automatic_C112=$false };
 next_decision='Only under separate explicit finite authorization, test a protected actual zero-control region beyond OLD SECTION; no preverified inverse prerequisite.'
}
Save-Text 'STATE_DELTA.json' ($delta | ConvertTo-Json -Depth 10)
'Final metadata synchronized; frozen mathematics, reviews and service bytes untouched.'
