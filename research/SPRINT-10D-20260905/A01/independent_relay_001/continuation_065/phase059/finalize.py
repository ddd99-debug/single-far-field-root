from pathlib import Path
import json,hashlib,datetime
P=Path(__file__).resolve().parent
def writej(name,obj):
    (P/name).write_bytes((json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
def preserve_exact(name,data):
    q=P/name
    if q.exists() and q.read_bytes()!=data:
        old=P/(name+'.initial_patch_representation')
        if old.exists() and old.read_bytes()!=q.read_bytes(): raise RuntimeError('Unexpected second representation change')
        old.write_bytes(q.read_bytes())
    q.write_bytes(data)
req=json.loads((P/'req1.json').read_text(encoding='utf-8'))
raw=json.loads((P/'resp1.json').read_text(encoding='utf-8'))
assert raw['isError'] is False
texts=[x['text'] for x in raw['content'] if x.get('type')=='text']
assert len(texts)==1
obj=json.loads(texts[0]); assert obj==raw['structuredContent']
assert obj['statement']==req['statement']
assert req['statement'].encode('utf-8')==(P/'SUBMITTED_STATEMENT.md').read_bytes()==(P/'S.md').read_bytes()
assert req['proof'].encode('utf-8')==(P/'SUBMITTED_PROOF.md').read_bytes()==(P/'P.md').read_bytes()
assert (P/'F.md').read_bytes()==(P.parent/'phase_038/F.md').read_bytes()
assert obj['verdict']=='correct' and not obj['verification_report']['critical_errors'] and not obj['verification_report']['gaps']
preserve_exact('resp1_exposed_text.json',texts[0].encode('utf-8'))
preserve_exact('RETURNED_STATEMENT.md',obj['statement'].encode('utf-8'))
writej('resp1_structured.json',obj)
writej('RESPONSE_BINDING.json',{'raw_tool_wrapper':'resp1.json','raw_exposed_text':'resp1_exposed_text.json','structured_equals_text':True,'returned_statement_equals_submitted':True,'submitted_statement_utf8_bytes':len(req['statement'].encode('utf-8')),'submitted_proof_utf8_bytes':len(req['proof'].encode('utf-8')),'proof_echo_exposed':False,'full_exposed_report_read':True,'private_service_files_read':False,'line_representation_changes_preserved_as_initial_patch_representation':True})
writej('REQUEST_STATUS.json',{'phase':'059','actual_requests':1,'completed_requests':1,'pending_requests':0,'requests':[{'id':'req1','status':'completed','verdict':'correct','critical_errors':0,'gaps':0,'accepted_scope':'exact S(A-B) only','raw_request':'req1.json','raw_tool_return':'resp1.json','started_utc':'2026-09-19T17:14:54Z','complete_return_read_by_utc':'2026-09-19T17:23:47Z'}],'mathematical_rejections':0,'resubmissions':0,'transport_failures':0,'backend_identity':'UNVERIFIED','configured_model':'gpt-6-astra','configured_reasoning_effort':'ultra','timeout_contract_seconds':3600,'timeout_override_exposed':False,'phase060_dispatched':False,'redispatch':'PAUSED'})
writej('STATE_DELTA.json',{'terminal_verdict':'CHECKPOINT','phase':'059','same_session':'01a09429-b8f7-78d0-977a-047ebcf47f70','same_problem_id':'c018_original/C018_NATIVE_LEAD_001','contract_revision':'A_INDEPENDENT_RELAY_V1_20260908','device':'A','rh_mode':'RETHLAS_ONLY','model':'gpt-6-astra','reasoning_effort':'ultra','backend_identity':'UNVERIFIED','original_mathematical_status':'UNRESOLVED','goal_control_status':'PAUSED per current user handoff; no control operation/live reread','redispatch':'PAUSED','stage_exit':'B: complete scoped physical incompatibility for nonseparable nested rotational chambers; also necessary invariant-sector constraint','new_accepted_scope':'S(A-B) only','original_general_gap_closure':'NONE','original_formalization':'NOT_COVERED','new_exact_counterpair':False,'fresh_requests':1,'fresh_correct':1,'fresh_wrong':0,'fresh_pending':0,'first_open_arrow':'Actual full outer-normal matching for aligned whole chambers with at least two rotation-invariant real eigenfields','recommended_next_task':'If separately authorized, test finite-azimuthal compatibility with a separated off-axis common ball, retaining its full response and normal source','next_task_launched':False,'numerical_math_runs':0,'lean_builds':0,'support_launches':0,'operational_path_error':'One accidental new placeholder outside current workspace immediately deleted; FAIL preserves chronology','predecessor_mathematics_modified':False})
json_count=0; py_count=0
for q in sorted(P.glob('*.json')):
    json.loads(q.read_text(encoding='utf-8')); json_count+=1
for q in sorted(P.glob('*.py')):
    compile(q.read_text(encoding='utf-8'),str(q),'exec'); py_count+=1
integrity={'checked_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'json_parsed':json_count,'python_syntax_checked_without_execution':py_count,'exact_request_return_bindings':True,'foundation_copy_byte_exact':True,'final_verdict':'CHECKPOINT','original':'UNRESOLVED','fresh_scope':'S(A-B)','completed_requests':1,'pending_requests':0,'redispatch':'PAUSED'}
writej('INTEGRITY.json',integrity)
files=sorted(q for q in P.rglob('*') if q.is_file() and q.name!='CHECKSUMS.sha256')
(P/'CHECKSUMS.sha256').write_text(''.join(hashlib.sha256(q.read_bytes()).hexdigest()+'  '+q.relative_to(P).as_posix()+'\n' for q in files),encoding='utf-8')
print(json.dumps(dict(integrity,files_hashed=len(files)),indent=2))
