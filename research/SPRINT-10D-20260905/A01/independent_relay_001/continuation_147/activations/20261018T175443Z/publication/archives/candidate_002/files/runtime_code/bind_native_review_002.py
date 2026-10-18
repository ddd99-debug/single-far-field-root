from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1];P=A/'native/generation/results/c147/review_002'
sha=lambda b:hashlib.sha256(b).hexdigest()
def load(n):return json.loads((P/n).read_bytes().decode('utf-8-sig'))
request=load('REQUEST_BINDING.json');binding=load('NATIVE_RETURN_BINDING.json');response=load('ACTUAL_RESPONSE.json')
assert sha((P/'REQUEST.json').read_bytes())==request['request_sha256']==binding['request_sha256']
assert sha((P/'NATIVE_VERIFICATION.json').read_bytes())==binding['native_verification_sha256']
assert load('NATIVE_VERIFICATION.json')==response
for kind,key in [('STATEMENT','statement_sha256'),('PROOF','proof_sha256'),('DEPENDENCIES','dependencies_sha256')]:
 assert sha((P/(kind+'_PACKET_002.md')).read_bytes())==request[key]
assert response['verdict']=='correct'
assert not response['verification_report']['critical_errors'] and not response['verification_report']['gaps']
out={'at':datetime.now(timezone.utc).isoformat(),'evidence_level':'NATIVE_INDEPENDENT_CORRECT','scope':'Frozen STATEMENT_PACKET_002.md N1-N5 only','native_run_id':binding['native_run_id'],'request_sha256':binding['request_sha256'],'native_response_sha256':binding['native_verification_sha256'],'statement_sha256':request['statement_sha256'],'proof_sha256':request['proof_sha256'],'dependencies_sha256':request['dependencies_sha256'],'channel':'Installed native verification implementation in an owned bounded process; actual result and native file matched; HTTP not used','requested_model':'gpt-6-astra','requested_effort':'ultra','backend_attestation':'UNKNOWN','native_memory_service_reinitialized':False,'service_refusals_preserved':True,'T_QN_closed':False,'general_CB_closed':False,'new_original_pair_exclusion':False,'beyond_complete_old_zero_atlas':False,'arrival_correction_defined':False,'Horizon_Lean_proof':False,'later_author_work_inherits_acceptance':False,'canonical_changed':False}
target=P/'ACCEPTANCE.json';assert not target.exists();target.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
(P/'INFLIGHT_STATE.json').write_text(json.dumps({'at':out['at'],'status':'COMPLETED_ACTUAL_RETURN','native_run_id':binding['native_run_id'],'verdict':response['verdict'],'scope':out['scope']},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps(out,ensure_ascii=False))
