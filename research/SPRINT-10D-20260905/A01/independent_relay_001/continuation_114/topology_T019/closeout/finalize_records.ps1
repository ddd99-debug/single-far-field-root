$ErrorActionPreference='Stop'
$stage=(Resolve-Path (Join-Path $PSScriptRoot '..')).Path
function Sha([string]$p){(Get-FileHash -Algorithm SHA256 -LiteralPath $p).Hash.ToLowerInvariant()}
function ReadJson([string]$rel){Get-Content -Raw -LiteralPath (Join-Path $stage $rel)|ConvertFrom-Json}
function NewJson([string]$rel,$obj){$p=Join-Path $stage $rel;if(Test-Path -LiteralPath $p){throw "Refusing overwrite: $rel"};[IO.Directory]::CreateDirectory((Split-Path -Parent $p))|Out-Null;[IO.File]::WriteAllText($p,($obj|ConvertTo-Json -Depth 30),[Text.UTF8Encoding]::new($false))}
$now=[DateTime]::UtcNow.ToString('o')
$closes=@(ReadJson 'closeout/ACTUAL_REVIEW_CLOSE_RETURNS.json')
if($closes.Count -ne 2){throw 'Two actual reviewer close receipts required'}
foreach($row in $closes){if(-not $row.ret.previous_status.completed){throw 'Reviewer was not completed at closure'}}
$reviewRows=@()
foreach($role in @('R1','R2')){
 $binding=ReadJson ('reviews/'+$role+'/PACKET002_BINDING.json')
 $entries=if($role -eq 'R1'){$binding.sources}else{$binding.input_files}
 $checked=@()
 foreach($entry in $entries){
  $rel=if($role -eq 'R1'){$entry.relative_to_stage}elseif($entry.name -in @('PACKET002_CHANGE_SCOPE.md','PACKET002_EXACT_REPLACEMENTS.json')){'closeout/'+$entry.name}else{'review_packet002/'+$entry.name}
  $actual=Sha (Join-Path $stage $rel)
  if($actual -ne $entry.sha256){throw "Reviewer input binding mismatch: $role $rel"}
  $checked+=@{path=$rel;sha256=$actual;match=$true}
 }
 $reportRel='reviews/'+$role+'/PACKET002_ADDENDUM.md'
 if((Sha (Join-Path $stage $reportRel))-ne $binding.addendum.sha256){throw 'Revised report changed'}
 $priors=if($role -eq 'R1'){$binding.immutable_original_records}else{$binding.immutable_prior_outputs}
 foreach($prior in $priors){$name=if($role -eq 'R1'){$prior.file}else{$prior.name};if((Sha (Join-Path $stage ('reviews/'+$role+'/'+$name)))-ne $prior.sha256){throw "First report/binding changed: $role $name"}}
 $reviewRows+=@{role=$role;first_verdict='AUDIT_FAILED';revised_verdict='PROVED';scope='Limited conditional Claims I-II and explicitly assumed OLD reduced-system identity only';report=$reportRel;report_sha256=$binding.addendum.sha256;binding_sha256=(Sha (Join-Path $stage ('reviews/'+$role+'/PACKET002_BINDING.json')));seven_inputs=$checked;original_records_unchanged=$true;service_verdict=$false}
}
$aliasRows=@()
foreach($name in @('STATEMENT.md','PROOF.md','DEFINITIONS.md','DEPENDENCIES.md')){
 $src=Join-Path $stage ('review_packet002/'+$name);$dst=Join-Path $stage $name
 if(Test-Path -LiteralPath $dst){throw "Refusing alias overwrite: $name"}
 [IO.File]::Copy($src,$dst,$false)
 if((Sha $src)-ne (Sha $dst)){throw 'Alias mismatch'}
 $aliasRows+=@{alias=$name;source=('review_packet002/'+$name);sha256=(Sha $src);byte_exact=$true}
}
$lineage=ReadJson 'prompt_lineage/manifest.json'
$messageChecks=@()
$checkPairs=@($lineage.message_checks)+@(@{prompt='027_reviewer_R1_packet002.txt';payload='027_reviewer_R1_packet002.payload.json'},@{prompt='028_reviewer_R2_packet002.txt';payload='028_reviewer_R2_packet002.payload.json'})
foreach($pair in $checkPairs){
 $txt=Get-Content -Raw -LiteralPath (Join-Path $stage ('prompt_lineage/'+$pair.prompt))
 $payload=ReadJson ('prompt_lineage/'+$pair.payload)
 if($txt -cne $payload.message){throw "Actual visible-message mismatch: $($pair.payload)"}
 $messageChecks+=@{prompt=$pair.prompt;payload=$pair.payload;payload_sha256=(Sha (Join-Path $stage ('prompt_lineage/'+$pair.payload)));exact_message_equal=$true}
}
$rootBinding=ReadJson 'prompt_lineage/ROOT_SUPPLIED_005_ACTUAL_BINDING.json'
$rootPrompt=Join-Path $stage 'prompt_lineage/ROOT_SUPPLIED_005_ACTUAL_ORIGINAL.txt'
if((Sha $rootPrompt)-ne $rootBinding.prompt_sha256){throw 'Root recovered prompt hash mismatch'}
if((Get-Item -LiteralPath $rootPrompt).Length -ne $rootBinding.prompt_bytes){throw 'Root recovered prompt length mismatch'}
$registry=ReadJson 'ROLE_REGISTRY_PENDING_REPAIR.json'
foreach($role in $registry.authors){$rec=ReadJson $role.close_receipt;if(-not $rec.ret.previous_status.completed){throw 'Author close was not completed'}}
foreach($role in $registry.reviewers){$role.status='COMPLETED_AND_CLOSED';$role.closed=$true;$role.payload_file='prompt_lineage/'+$(if($role.role -eq 'R1'){'023_reviewer_R1.payload.json'}else{'024_reviewer_R2.payload.json'});$role|Add-Member -NotePropertyName revised_report -NotePropertyValue ('reviews/'+$role.role+'/PACKET002_ADDENDUM.md');$role|Add-Member -NotePropertyName close_receipt -NotePropertyValue ('closeout/ACTUAL_'+$role.role+'_CLOSE_RETURN.json')}
$registry.pending_owned_reviews=0
$registry|Add-Member -NotePropertyName recorded_at_utc -NotePropertyValue $now
$registry|Add-Member -NotePropertyName all_owned_contexts_closed -NotePropertyValue $true
$registry|Add-Member -NotePropertyName owned_pending_requests -NotePropertyValue 0
NewJson 'ROLE_REGISTRY.json' $registry
$docBinding=@{captured_utc=$now;selected_packet='review_packet002';selected_packet_manifest_sha256=(Sha (Join-Path $stage 'review_packet002/CHECKSUMS.sha256'));aliases=$aliasRows;reviews=$reviewRows;message_checks=$messageChecks;recovered_root005=@{path='prompt_lineage/ROOT_SUPPLIED_005_ACTUAL_ORIGINAL.txt';sha256=(Sha $rootPrompt);bytes=(Get-Item -LiteralPath $rootPrompt).Length;root_binding_sha256=(Sha (Join-Path $stage 'prompt_lineage/ROOT_SUPPLIED_005_ACTUAL_BINDING.json'));matches_supplied_binding=$true;external_receipt_read=$false;provenance='ROOT_REPORTED_ACTUAL_ARGUMENT; local staged bytes independently hashed';legacy_missing_field='Superseded for steering005 only; original semantic/MISSING records unchanged'};scope='Exact object/receipt binding, not independent mathematical or global novelty certification'}
NewJson 'closeout/FINAL_DOCUMENT_BINDINGS.json' $docBinding
NewJson 'SELECTED_OBJECT_BINDING.json' @{captured_utc=$now;selected_packet='review_packet002';aliases=$aliasRows;packet_manifest_sha256=$docBinding.selected_packet_manifest_sha256;review_bindings=$reviewRows;no_later_math_edits=$true;initial_packet='review_packet001';initial_status='AUDIT_FAILED_LITERAL_OBJECT_PRESERVED';verification_service_calls=0;mathematical_scope='Conditional estimates and OLD reduced identity; no new physical correction or state';stage_verdict='CHECKPOINT'}
NewJson 'STATE_DELTA.json' @{stage='C114';problem_id='c018_topology/T019';predecessor='c018_topology/T018';baseline='530ad1819a9bc56dcca462e87eecbfc4a9a47748';same_native_goal='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';recorded_at_utc=$now;terminal_verdict='CHECKPOINT';CB='UNRESOLVED';SC='UNRESOLVED';new_original_plane_pair=$false;certified_near_root=$false;new_attained_states=0;new_protected_tubes=0;new_range_increment=0;new_t_half_state=$false;original_p_endpoint=$false;limited_object=@{packet='review_packet002';independent_assessments=@('PROVED_CONDITIONAL_ONLY','PROVED_CONDITIONAL_ONLY');initial_packet001=@('AUDIT_FAILED','AUDIT_FAILED');physical_carrying_increment=$false};broad_mechanism='AUTHOR_RESEARCH / mechanism discrimination';novelty='UNKNOWN beyond scoped predecessor comparison';first_open_arrow='Same actual full source-return -> affordable REAL zero-control correction satisfying all rows and nonlinear reconstruction in a genuinely enlarged legal domain';service=@{calls=0;pending=0;status='NOT_EXECUTED';mathematical_verdict='NONE';no_denial_retry=$true};formalization='NOT_FORMALIZED';authors=3;reviewers=2;distinct_children=5;all_owned_contexts_closed=$true;owned_pending=0;backend='UNKNOWN';global_queue='UNKNOWN';goal_actions=0;goal_state='ROOT_REPORTED_PAUSED_NOT_LEAD_READBACK';git_publication_actions=0;next_decision='Only under separate finite authorization, investigate actual signed full source/core correction without requiring a prevalidated inverse';automatic_C115=$false}
NewJson 'REQUEST_RECORD.json' @{recorded_at_utc=$now;stage='C114/T019';actual_author_dispatch='prompt_lineage/008_actual_dispatch_returns.json';actual_reviewer_dispatch='prompt_lineage/026_actual_review_dispatch_returns.json';actual_repair_dispatch='prompt_lineage/030_packet002_actual_dispatch_returns.json';same_context_repair_submissions=@('01a10bb0-12da-7033-8e4f-c9ff16d257fc','01a10bb0-12f8-7071-9b83-afe3b14a8b84');final_review_waits='closeout/ACTUAL_PACKET002_REVIEW_RETURNS.json';final_review_closes='closeout/ACTUAL_REVIEW_CLOSE_RETURNS.json';author_closes=@('019_author_A_close_return.json','019_author_B_close_return.json','017_author_C_close_return.json');exact_message_checks=$messageChecks;model_requested='gpt-6-astra';effort_requested='ultra';fork_context_requested=$false;backend='UNKNOWN';service_calls=0;service_pending=0;memory_calls=0;doctor_calls=0;no_denial_retry=$true;author_B_theorem_search_attempts=1;author_B_theorem_search_status='DENIED_NO_RETRY';author_B_generic_public_queries=1;author_B_public_result_use='UNUSED_RAW_RETURN_NOT_PERSISTED';lead_A_C_reviewers_public_queries=0;owned_pending=0;all_owned_contexts_closed=$true;hidden_global_queue='UNKNOWN';wait_timeout_scope='No timeout counted as completion or mathematical rejection';permissions_scope='No Goal/Git/config/account/database/service-management action'}
NewJson 'prompt_lineage/031_final_scope_and_recovery.json' @{recorded_at_utc=$now;initial_manifest_preserved=$true;initial_manifest_sha256=(Sha (Join-Path $stage 'prompt_lineage/manifest.json'));recovered_steering005=$docBinding.recovered_root005;effective_missing=@('PROMPT_ARCHIVING_PROTOCOL.md');repair_dispatch='030_packet002_actual_dispatch_returns.json';repair_payloads=@('027_reviewer_R1_packet002.payload.json','028_reviewer_R2_packet002.payload.json');all_ten_actual_message_matches=$true;source_classification='Recovered original argument, initial semantic record, uncalled drafts and actual called payloads remain distinct';no_hidden_transcripts_or_reasoning_exported=$true}
[ordered]@{selected_packet='review_packet002';aliases=$aliasRows.Count;reviewers_bound=$reviewRows.Count;reviewer_inputs_checked=14;actual_prompt_message_matches=$messageChecks.Count;root005_hash_match=$true;owned_contexts_closed=5;pending=0;new_records_written=$true}|ConvertTo-Json -Depth 5
