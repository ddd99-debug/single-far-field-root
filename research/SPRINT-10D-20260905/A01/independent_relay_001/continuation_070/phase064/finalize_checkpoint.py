from pathlib import Path
import json,hashlib,datetime
P=Path(__file__).resolve().parent
utc=datetime.datetime.now(datetime.timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
records=[]
for n in (1,2):
    call=json.loads((P/f'CALL_RECORD_REQ{n}.json').read_text(encoding='utf8'))
    end=json.loads((P/f'COMPLETION_REQ{n}.json').read_text(encoding='utf8'))
    r=json.loads((P/f'resp{n}_structured.json').read_text(encoding='utf8'))
    b=json.loads((P/f'RETURN_BINDING_REQ{n}.json').read_text(encoding='utf8'))
    assert r['verdict']=='correct' and not r['verification_report']['critical_errors'] and not r['verification_report']['gaps']
    assert b['returned_statement_exact'] and b['request_proof_exact'] and not end['tool_is_error']
    q=json.loads((P/f'request{n}_actual.json').read_text(encoding='utf8'))
    assert q['statement']==(P/f'SUBMITTED_STATEMENT_REQ{n}.md').read_bytes().decode('utf8')
    assert q['proof']==(P/f'SUBMITTED_PROOF_REQ{n}.md').read_bytes().decode('utf8')
    records.append({'request':n,'call_utc':call['utc'],'completed_utc':end['utc'],'verdict':'correct','critical_errors':0,'gaps':0,'scope':'A-D' if n==1 else 'I-III','statement_sha256':b['statement_sha256'],'proof_sha256':b['proof_sha256']})
assert len(list(P.glob('CALL_RECORD_REQ*.json')))==2
assert len(list(P.glob('COMPLETION_REQ*.json')))==2
assert not list(P.glob('TOOL_ERROR_REQ*.json'))
assert json.loads((P/'BASELINE_PRESERVATION_CHECK.json').read_text(encoding='utf8'))['all_match']
state={'utc':utc,'terminal_verdict':'CHECKPOINT','phase':'064','archive_label_expected':'continuation_070','stage':'terminal_stage_20260921b','same_native_uuid':'01a09429-b8f7-78d0-977a-047ebcf47f70','problem_id':'c018_original/C018_NATIVE_LEAD_001','original_status':'UNRESOLVED','original_solved':False,'canonical_mutation':False,'actual_outer_goal':'last staged observation paused; no Goal operation','model_configuration':'gpt-6-astra/ultra retained for mathematical roles; existing separate verifier observed','backend_identity':'UNVERIFIED','stage_start_utc':'2026-09-21T05:08:36Z','no_new_model_calls_after_utc':'2026-09-21T12:08:36Z','hard_save_utc':'2026-09-21T13:08:36Z','requests_dispatched':2,'requests_completed':2,'requests_pending':0,'requests_correct':2,'requests_rejected':0,'verifier_tool_errors':0,'helpers_started':0,'numerical_campaigns':0,'formalization':'NOT_RUN','original_formalization':'NOT_COVERED','historical_start_tokens_as_staged':67679946,'historical_start_seconds_as_staged':297566,'historical_counters_reset':False,'previous_stage_requests':5,'previous_stage_correct':4,'previous_stage_rejected':1,'records':records,'new_scope':['exact parity-broken doublet plus full continuation support exclusion','actual three-room T phase margin and cumulative fixed-budget control obstruction','Green-generated spectral tangent and specified whole-real-wall outgoing exclusion'],'terminal_reachability':'specified mechanisms excluded within exact scopes; no controlled correction or legal zero obtained','first_open_arrow':'Full actual -T correction at a finite nonzero-residual geometry with real common-wall control, current complete spectral data, integrated cost and a distinct admissible endpoint','one_next_decision':'Test the actual unitary -T equation at a specified finite nonzero-residual point of the Green-generated exact-doublet branch, including all common response and cumulative admissible cost','stop_reason':'Researched two-mechanism boundary after full physical follow-through, two fresh completed reviews, and exact value-repair/nonroot tests; not a resource blocker or original completion','automatic_redispatch':False}
(P/'STATE_DELTA.json').write_bytes(json.dumps(state,ensure_ascii=False,indent=2).encode('utf8'))
progress=json.loads((P/'PROGRESS.json').read_text(encoding='utf8'))
progress.update(utc=utc,question='C070 safely saved at researched physical coupling boundary',dispatched_requests=2,completed_requests=2,pending_requests=0,accepted_scopes_observed=['request1 A-D','request2 I-III'],request2_status='completed correct0/0; scoped ACCEPT_REQ2',first_open_arrow=state['first_open_arrow'],stage_status='saved CHECKPOINT; no automatic next phase',next_decision=state['one_next_decision'])
(P/'PROGRESS.json').write_bytes(json.dumps(progress,ensure_ascii=False,indent=2).encode('utf8'))
with (P/'PROGRESS_HISTORY.jsonl').open('a',encoding='utf8') as f:f.write(json.dumps(progress,ensure_ascii=False)+'\n')
with (P/'RESUME.md').open('a',encoding='utf8') as f:
    f.write('\n\n## Final recovery entry '+utc+'\n\nRequest2 actually completed06:13:10Z, correct0critical0gaps; the full exposed return was read and exactly bound. Both requests now have scoped author acceptance in ACCEPT.md. Stage counters2 dispatched/2 completed/0 pending, no helper or verifier error. The earlier pending entry remains a historical last-observed state. STATE_DELTA.json and PROGRESS.json carry current actual save UTC.\n\nFinal RESULT, FAIL, CONTRIBUTION_MAP/CORRECTION, SELF_REVIEW, POST_LOCAL_DECISION, ACTUAL_NONZERO_DIRECTION, exact request/response bindings and REPRO define the checkpoint. Original UNRESOLVED; no physical pair or controlled legal endpoint. One next decision: '+state['one_next_decision']+'. This is not dispatched. No next phase/controller, Goal operation or background monitoring.\n\nAll17 supplied baseline bindings match; preflight and real operational mistakes remain in ERRATA. The complete stage files are sealed by CHECKSUMS.sha256. Root owns archival/publication and final actual pause.\n')
with (P/'ERRATA.md').open('a',encoding='utf8') as f:
    f.write('\n7. One author memory summary rounded a request1 observation to05:56:00Z, while its actual memory receipt was05:55:54Z. The actual completion is05:55:17Z. A later append-only correction records the machine timestamps; no result/counter change.\n8. Request2 completed in the running tool at06:13:10Z before the author next consumed the return. The06:13:44 author note still said pending from the last consumed observation. Preserve that note and the actual completion separately; the full return was consumed and reread by06:15:32Z. Current requests are2 completed/0 pending. No mathematical rejection or hidden resubmission occurred.\n9. The full proof_steps memory echo after request2 preparation was truncated by display output; exact proof text was already loaded and persisted, and the native request/binding checks confirm its complete bytes. No omitted echo is claimed to have been reread as independent evidence.\n')
with (P/'ROUTE_COMPARISON.md').open('a',encoding='utf8') as f:
    f.write('\n\nFinal status '+utc+': request1 A-D and separately submitted request2 I-III are both actually correct0/0 and author accepted at exact scopes. Later author tests remain outside those scopes. ACTUAL_NONZERO_DIRECTION strengthens the extra-response cancellation to every real velocity and states the next question at an actual nonzero seed, not a hypothetical root. See CONTRIBUTION_CORRECTION for the precise continuation/angular-support limits. Original UNRESOLVED; two mechanisms only; no pending tasks.\n')
with (P/'LITERATURE_AND_DEDUP.md').open('a',encoding='utf8') as f:
    f.write('\n\nRequest2 targeted native search is SEARCH2_RAW.json. It returned four off-topic thermoelastic/Cauchy-regularization/graph/Maxwell records; none is a premise. The full new proof supplies the actual Green/reflection and spectral correction arguments with complete exact old dependencies. ROOT_FOLLOWTHROUGH_VERIFICATION and ROOT_FINAL_ROUTE_SCOPE were subsequently read in full; adopted scope identities were independently rederived. Their proposals are not verifier evidence.\n')
files=sorted(x for x in P.rglob('*') if x.is_file() and x.name not in ('CHECKSUMS.sha256','SEAL_REPORT.json'))
entries=[(sha(x.read_bytes()),x.relative_to(P).as_posix()) for x in files]
assert all(sha((P/r).read_bytes())==h for h,r in entries)
seal={'utc':utc,'preseal_static_files_checked':len(entries),'preseal_check_passed':True,'baseline_bindings_checked':17,'baseline_all_match':True,'actual_requests_complete':2,'pending':0,'original':'UNRESOLVED','note':'Final manifest additionally includes this seal report; manifest verification result printed by actual script. No raw HTTP or private transcript claim.'}
(P/'SEAL_REPORT.json').write_bytes(json.dumps(seal,indent=2).encode('utf8'))
files=sorted(x for x in P.rglob('*') if x.is_file() and x.name!='CHECKSUMS.sha256')
entries=[(sha(x.read_bytes()),x.relative_to(P).as_posix()) for x in files]
manifest=''.join(h+'  '+r+'\n' for h,r in entries).encode('utf8')
(P/'CHECKSUMS.sha256').write_bytes(manifest)
assert all(sha((P/r).read_bytes())==h for h,r in entries)
print(json.dumps({'utc':utc,'phase':'064','terminal_verdict':'CHECKPOINT','original':'UNRESOLVED','manifest_entries':len(entries),'all_manifest_entries_verified':True,'manifest_sha256':sha(manifest),'requests':records,'pending_requests':0},ensure_ascii=False))
