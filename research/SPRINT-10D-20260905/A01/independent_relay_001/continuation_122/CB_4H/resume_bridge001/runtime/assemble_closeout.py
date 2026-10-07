"""Bind actual same-session completion and curate ROOT's final scope records."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os,subprocess

B=Path(__file__).resolve().parents[1];R=B.parents[2];REPO=R.parents[3]
bound=json.loads((B/'BOUNDARY.json').read_bytes())
N=Path(bound['native_results']);G=Path(bound['native_workspace'])
E=B/'runtime/native_execution_001';H=B/'runtime/publication'
BASE=bound['baseline']; sha=lambda b:hashlib.sha256(b).hexdigest()
load=lambda f:json.loads(f.read_bytes())
def save(f,v):
    assert not f.exists(),str(f)
    f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
def write(f,s):
    assert not f.exists(),str(f)
    f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(s.rstrip()+'\n',encoding='utf-8',newline='\n')
env=dict(os.environ,GIT_OPTIONAL_LOCKS='0')
def git(*a):
    v=subprocess.run(['git','-c','core.longpaths=true','-c','core.fsmonitor=false',*a],cwd=REPO,env=env,capture_output=True)
    assert v.returncode==0,v.stderr.decode(errors='replace')
    return v.stdout

ready=load(N/'FINAL_READY.json')
assert ready['safe_to_pause'] is True and ready['CB']==ready['SC']=='UNRESOLVED'
assert ready['new_original_p_matched_states']==ready['new_protected_ranges']==0
for line in (N/'CHECKSUMS.sha256').read_text(encoding='utf-8-sig').splitlines():
    digest,relative=line.split('  ',1)
    assert sha((N/relative).read_bytes())==digest,relative
end=load(E/'NATIVE_TURN_COMPLETED.json')
assert end['turn']['status']=='completed' and end['turn']['error'] is None
assert load(E/'PROCESS_EXIT.json')['exit_code']==0
before_old=load(E/'RESPONSE_002.json')['result']
before_top=load(E/'RESPONSE_003.json')['result']
after_top=load(E/'RESPONSE_009.json')['result']
after_old=load(E/'RESPONSE_010.json')['result']
assert before_old==after_old and after_old['goal']['status']=='paused'
assert after_top['goal']['status']=='paused'
assert after_top['goal']['objective']==before_top['goal']['objective']
assert after_top['goal']['createdAt']==before_top['goal']['createdAt']==1790920402
closes=[]
for name in ('P','R1','R2','R3'):
    ret=load(N/('prompt_lineage/close_'+name+'_return.json'))
    assert 'completed' in ret['actual_return']['previous_status'],name
    closes.append({'role':name,'close_return_sha256':sha((N/('prompt_lineage/close_'+name+'_return.json')).read_bytes()),'completed_before_supported_close':True})
preserve=load(B/'runtime/PRESERVATION_FINAL.json')
assert preserve['frozen_source_bytes_preserved'] and not preserve['old_native_changes']
save(B/'ROOT_NATIVE_STAGE_COMPLETION.json',{'recorded_utc':datetime.now(timezone.utc).isoformat(),'native_thread_id':bound['same_goal_native'],'math_turn_id':end['turn']['id'],'latest_mathematical_turn_status':'completed','math_turn_completed_utc':end['at'],'all_bridge_owned_roles_closed':True,'closed_roles':closes,'supported_same_topology_Goal_status':'paused','supported_pause_readback_utc':load(E/'SAFE_NATIVE_CLOSEOUT.json')['at'],'old_Goal_unchanged_paused':True,'Goal_resume_not_simulated':True,'new_Goal_or_lead':False,'native_client_exit_code':0,'legacy34478_B1_final_reactivation_backend_and_global_queue':'UNKNOWN_UNTOUCHED','automatic_C123':False})

copied=[]
for name in ('RESULT.md','RESUME.md','PAUSE_HANDOFF.md','NEXT_DECISION.md','CLAIM_DISPOSITION.md','RESUMABLE_FRONTIER.md','DEPENDENCY_COVERAGE.md','REVIEW_COVERAGE.md'):
    raw=(N/name).read_bytes();dest=B/name
    assert not dest.exists(),name
    dest.write_bytes(raw)
    copied.append({'source_native_relative':name,'root_copy':name,'bytes':len(raw),'sha256':sha(raw),'byte_exact':True})
save(B/'ROOT_DOCUMENT_COPY_BINDING.json',{'files':copied,'copied_after_actual_native_turn_completion':True,'native_source_bytes_changed':False})

requests=[]
main_request=load(E/'REQUEST_006.json')['params']
assert main_request['model']=='gpt-6-astra' and main_request['effort']=='max'
requests.append({'role':'M','UUID':bound['same_goal_native'],'request':'execution_evidence/native_execution_001/REQUEST_006.json','request_sha256':sha((E/'REQUEST_006.json').read_bytes()),'model':main_request['model'],'effort':main_request['effort'],'state':'native turn completed; client exited0','backend':'UNKNOWN'})
for name in ('R1','R2','P','R3'):
    file=N/('prompt_lineage/spawn_'+name+'_args.json')
    req=load(file);ret=load(N/('prompt_lineage/spawn_'+name+'_return.json'))
    assert req['model']=='gpt-6-astra' and req['reasoning_effort']=='max' and req['fork_context'] is False
    requests.append({'role':name,'UUID':ret['actual_return']['agent_id'],'request':'topology_T027/resume_bridge001/prompt_lineage/'+file.name,'request_sha256':sha(file.read_bytes()),'model':req['model'],'effort':req['reasoning_effort'],'fork_context':False,'state':'completed then normally closed','backend':'UNKNOWN'})
save(B/'MODEL_REQUEST_EVIDENCE.json',{'rows':requests,'basis':'Actual start/spawn requests and native returns, not task fields or model self-identification.','native_math_peak_contexts':4,'global_backend_request_peak':'UNKNOWN','speed_tier_changed':False,'shared_configuration_changed':False,'fallback_test_requests':0})

deps=[]
prefix='results/c018_topology/T027/'
for row in load(N/'MATH_SOURCE_INTEGRITY.json')['sources']:
    if not row['path'].startswith(prefix) or row['path'].startswith(prefix+'resume_bridge001/'):continue
    suffix=row['path'][len(prefix):]
    archived=R/'continuation_122/CB_4H/topology_T027'/suffix
    name=archived.relative_to(REPO).as_posix()
    raw=git('show',BASE+':'+name)
    assert len(raw)==row['bytes'] and sha(raw)==row['sha256'],name
    deps.append({'native_source':row['path'],'repository_source':name,'frozen_commit':BASE,'bytes':len(raw),'sha256':sha(raw),'immutable_link':'https://github.com/ddd99-debug/single-far-field-root/blob/'+BASE+'/'+name,'semantic_scope':'Role READ_SCOPE and DEPENDENCY_COVERAGE; byte readback is not semantic reading.'})
save(B/'dependencies/DEPENDENCY_REFERENCES.json',{'baseline':BASE,'sources':deps,'all_old_sources_byte_equal_to_frozen_Git_objects':True,'old_acceptances_not_premises':True,'old_sources_not_duplicated_or_edited':True})

write(B/'ROOT_READ_SCOPE.md',r'''# ROOT read scope and final adjudication boundary

The current three supplied bridge attachments were read completely; historical C122 RESULT, RESUME, acceptance/scope, stop/closeout and published readback were read as scoped continuity inputs. The exact frozen statement, proof, geometry, forward setup, dependency statement and C033_COMPLETE were read in full. Hashing24 old packet files and29,755 old workspace files is not semantic reading or a new audit of all history.

R1 INITIAL_REPORT was read in complete bounded chunks, including its final appended exact source table. R2 was read in bounded chunks; the truncated middle geometry display was explicitly reread at270–385, completing its content. R3 was read in complete chunks and then the complete final30630-byte frozen report was reread, including its self-contained definition additions. All three full carrying reconstructions, per-claim scope, exposure and gaps were assessed; this disposition is not a vote or inherited verdict.

P/RESUMABLE_FRONTIER, P001, P002, P/RESULT, M001–M003, final RESULT/CLAIM_DISPOSITION/NEXT_DECISION, RESUME/PAUSE_HANDOFF, dependency/review/exposure/packaging/computation accounts were read in full. Native lifecycle requests, model parameters, closes, final bindings and Goal receipts were structurally checked. No claim of full semantic reading of unused prior proof suffixes or the entire C107 corpus is made. Reviewer-specific full/partial scopes govern their review.

ROOT checked the carrying finite boundary-order argument, signed frequency term and fixed-center comparisons; the full Kelvin/gauge equation,24Kxy and all-even-n integral; and the complete cap, cutoff, hidden-fluid and fixed-access diffeomorphism interfaces. No new carrying repair or hypothesis is introduced. P/M's weighted actual-field diagnostics remain AUTHOR_RESEARCH; they were not sent to the three cold reviewers and cannot inherit their scope.

Raw source-read corpora, private model event streams, API snapshots, credentials, configuration and hidden instructions are LOCAL_ONLY. Selected visible prompts, actual dispatch/return records, mathematical scripts/outputs, bindings and failures are included. Exact current privacy scanning complements this source selection and is not mathematical proof. Prior denied memory/search/fresh services were not retried; NOT_SUBMITTED is distinct from mathematical rejection. No Lean build was attempted.

An earlier ROOT PowerShell read failed because a foreach block was directly piped using invalid syntax; the corrected assignment-based read succeeded. No mutation or mathematics arose from that failure. One combined R2 display was truncated and reread as stated above. These are tool/read-scope events, not theorem rejection. Full raw private transcripts are not exported.
''')
write(B/'ROOT_STATUS_AND_ARCHIVE.md',f'''# Actual final execution and private archival scope

T_bridge={bound['T0']}; hard end={bound['hard_deadline_utc']}. Native mathematical turn completed at{end['at']}, without error. All four new leaves completed before normal native close. The native client exited0. The supported thread/goal/set paused and subsequent get returned paused for the SAME topology Goal; objective and createdAt1790920402 were retained. Old Goal get was byte-object equal to its initial get and paused. Context loading was not a Goal resume operation. No Goal/database/counter reset, new lead, C123 or background continuation.

The mathematical result is RESULT/CLAIM_DISPOSITION: old exact T1–T3 independently supported in scope, no new coverage; P/M momentum-parity-stress analysis author-only, zero new original-p matching state or protected range; CB and SC UNRESOLVED. Legacy34478, B1's last reactivation, hidden global queues and backend identity remain UNKNOWN; only owned current requests/roles have actual completion evidence.

ROOT checked all29,755 baseline old workspace file bytes without changes and24 complete frozen packet pins against native/local archive/Git{BASE}. Local HEAD006686eddaa0575e1fe113c3b28612000d0020ee, index and author branch were preserved. The old original user stop remains an execution interruption; known smaller-device exclusions are mathematical exclusions; unpaid current feedback is unproved; cross-reset attribution is unknown.

Private archive preparation uses archive/a01-c122-bridge-01-20261007, with sole parent{BASE}. Original author ref and PR91 head/title/body/state remain unchanged under the literal current instruction. The optional clarification was not treated as permission; this choice follows the already explicit private-archive authorization and preserves PR91. No canonical or C064 push, force sync, public release, contact or merge. This file precedes publication and does not claim an unobserved successful upload/CI/readback; actual receipts and final chat report control that status.
''')
write(B/'README.md',r'''# C122-BRIDGE-01

CB/SC remain UNRESOLVED. Three complete new nonauthor reconstructions support the unchanged frozen T1–T3; new momentum/parity/stress work remains AUTHOR_RESEARCH, with zero new matched original-plane state or protected range.

Read [RESULT](RESULT.md), [claim dispositions](CLAIM_DISPOSITION.md), [restored frontier](RESUMABLE_FRONTIER.md), [one decision](NEXT_DECISION.md) and [actual execution scope](ROOT_STATUS_AND_ARCHIVE.md).

Complete original object: [statement](../topology_T027/frozen_user_stop001/STATEMENT.md), [proof](../topology_T027/frozen_user_stop001/PROOF.md), [geometry](../topology_T027/frozen_user_stop001/GEOMETRY.md), [C033 carrying source](../topology_T027/frozen_user_stop001/C033_COMPLETE.md). Old bytes and original failure history are unchanged.

New complete reviews: [R1](topology_T027/resume_bridge001/R1/INITIAL_REPORT.md), [R2](topology_T027/resume_bridge001/R2/INITIAL_REPORT.md), [R3](topology_T027/resume_bridge001/R3/INITIAL_REPORT.md). Their own read scopes, exposure and bindings accompany them. Native review is not fresh-service or Lean acceptance.

Actual construction work: [P momentum/feedback](topology_T027/resume_bridge001/P/001_ACTUAL_MOMENTUM_AND_FINITE_FEEDBACK.md), [P source parity](topology_T027/resume_bridge001/P/002_SOURCE_PARITY_AND_MECHANISM_BOUNDARY.md), [M weighted true-fluid stress](topology_T027/resume_bridge001/lead/003_ACTUAL_WEIGHTED_STRESS_FOLLOWTHROUGH.md). Actual complete residual at the enlarged legal torus remains undetermined.

Source/dependency references are in dependencies/DEPENDENCY_REFERENCES.json; privacy-curated provenance and exact aliases are in ARCHIVE_CURATION.json. No hidden instructions/private reasoning/configuration/credentials are exported. Reproduction preserves frozen bytes and uses a new directory for any script that writes an output. No automatic next batch.
''')
save(B/'ROOT_ADJUDICATION.json',{'reviewed_by':'root_adjudicator','source_privacy_reviewed':True,'complete_evidence_and_failure_history_reviewed':True,'minimal_historical_dependencies_reviewed':True,'scope_and_prior_contribution_corrections_read':True,'canonical_write':False,'T1':'INDEPENDENTLY_SUPPORTED_EXACT_FROZEN_SCOPE','T2':'INDEPENDENTLY_SUPPORTED_EXACT_FROZEN_SCOPE','T3':'INDEPENDENTLY_SUPPORTED_EXACT_FROZEN_SCOPE','new_author_work':'AUTHOR_RESEARCH_ONLY','carrying_repairs':0,'fresh':'NOT_SUBMITTED','formalization':'NOT_FORMALIZED','broader_novelty':'UNKNOWN','new_matched_states':0,'new_protected_ranges':0,'CB':'UNRESOLVED','SC':'UNRESOLVED','private_transcripts_or_hidden_instructions_exported':False,'root_read_scope':'ROOT_READ_SCOPE.md'})

root_docs=['README.md','RESULT.md','RESUME.md','PAUSE_HANDOFF.md','NEXT_DECISION.md','CLAIM_DISPOSITION.md','RESUMABLE_FRONTIER.md','DEPENDENCY_COVERAGE.md','REVIEW_COVERAGE.md','CONTINUITY_LEDGER.md','ROOT_READ_SCOPE.md','ROOT_STATUS_AND_ARCHIVE.md','ROOT_ADJUDICATION.json','ROOT_NATIVE_STAGE_COMPLETION.json','ROOT_DOCUMENT_COPY_BINDING.json','ROOT_INPUT_FREEZE_CHECK.json','MODEL_REQUEST_EVIDENCE.json','BOUNDARY.json','GOAL_BINDING.json','INPUT_MANIFEST.json','USER_AUTHORIZATION.md','NATIVE_STAGE_PROMPT.md']
owner=['STARTING.json','NATIVE_TURN_STARTED.json','NATIVE_TURN_COMPLETED.json','SAFE_NATIVE_CLOSEOUT.json','PROCESS_EXIT.json','REQUEST_005.json','REQUEST_006.json','RESPONSE_006.json','REQUEST_007.json','RESPONSE_007.json','CONTROL_RETURN_001_root_scope_and_archive.json']
approved_records=['001_READ_SCOPE_AND_ERROR.md','002_LOCAL_FAILED_PATHS_SYNTHESIS.json','003_FIRST_REAL_CHECKPOINT.md','004_REVIEW_AND_FOLLOWTHROUGH_CHECKPOINT.md','005_TIMESTAMP_QUALIFICATION.md','006_TARGETED_PRIOR_READ.md','007_BINDING_PREPARATION_INPUT_ERROR.json','008_BINDING_PREPARATION_ACTUAL_RETURN.json','001_INITIAL_OBSERVATION.json','006_bind_full_reads.json','007_COMPLETION_CLOCK.json','007_final_readback_and_immutability.json','008_FINALIZE_OUTPUT.txt','008_FINALIZE_REQUEST.json','CLOCK_OBSERVATIONS.json','P002_TYPO_PATCH.txt','append_COMPUTATION_ACCOUNT_md.txt','append_CONTINUITY_LEDGER_md.txt','append_ROLE_REGISTRY_md.txt','append_TASK_TO_RESULT_md.txt']
pubsources=['runtime/assemble_closeout.py','runtime/verify_preservation.py','runtime/publication/adapt_private_ref.py','runtime/publication/publish_private_ref.py','runtime/publication/curate_bridge.py','runtime/publication/c122_contract.py','runtime/publication/review_exact_whitespace.py','runtime/publication/PRIVATE_REF_ADAPTATION.json','runtime/publication/PUBLICATION_ADAPTATION.json']
save(H/'ROOT_FINAL_MANIFEST.json',{'baseline':BASE,'root_documents':root_docs,'owner_receipts':owner,'runtime_receipts':['PRESERVATION_FINAL.json'],'approved_native_record_names':approved_records,'publication_sources':pubsources,'old_private_baseline_ledger_local_only':True,'archive_ref':'archive/a01-c122-bridge-01-20261007','PR91_untouched':True})
save(B/'ROOT_INPUT_FREEZE_CHECK.json',{'native_final_ready_sha256':sha((N/'FINAL_READY.json').read_bytes()),'all_native_checksum_entries_matched':True,'old_Goal_equal':True,'same_topology_Goal_paused':True,'source_references_bound_to_frozen_base':len(deps),'ROOT_existing_source_bytes_changed':False,'stage_counters_not_reset':True})
print(json.dumps({'same_topology_Goal':'paused supported get','old_Goal':'unchanged paused','native_client_exit':0,'leaves_completed_then_closed':4,'three_complete_reviews_bound':True,'old_dependencies_Git_bound':len(deps),'original_p_states_added':0,'CB':'UNRESOLVED','SC':'UNRESOLVED'},indent=2))
