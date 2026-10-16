from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(__file__).resolve().parents[1];M=A/'native/generation/results/c144';P=M/'review_003'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
req=json.loads((P/'REQUEST_BINDING.json').read_bytes());ret=json.loads((P/'NATIVE_RETURN_BINDING.json').read_bytes());response=json.loads((P/'ACTUAL_RESPONSE.json').read_bytes())
assert response['verdict']==ret['verdict']=='correct'
assert sha(P/'REQUEST.json')==ret['request_sha256']==req['request_sha256']
for key,name in [('statement','STATEMENT_PACKET_003.md'),('proof','PROOF_PACKET_003.md'),('dependencies','DEPENDENCIES_PACKET_003.md')]:
 assert sha(P/name)==req[key+'_sha256']
assert sha(P/'NATIVE_VERIFICATION.json')==ret['native_verification_sha256']
assert json.loads((P/'NATIVE_VERIFICATION.json').read_bytes())==response
assert (P/'OWNED_PROCESS_FINISHED.json').exists()
out=M/'ACCEPTANCE_PACKET_003.json';assert not out.exists()
v={'activation':'C144_20261016T111533Z','recorded_at':datetime.now(timezone.utc).isoformat(),'status':'ACCEPTED_NATIVE_SCOPED','theorem':'T_actual_cycle_bound','native_run_id':ret['native_run_id'],'actual_return_at':ret['at'],'actual_verdict':'correct','statement_sha256':req['statement_sha256'],'proof_sha256':req['proof_sha256'],'dependencies_sha256':req['dependencies_sha256'],'request_sha256':req['request_sha256'],'native_response_sha256':sha(P/'NATIVE_VERIFICATION.json'),'response_path':'review_003/NATIVE_VERIFICATION.json','scope':'For the exact hypothetical strictly nested same-wave quartic pair and the same accepted positive-height Q cone, complete matched local two-disk/rim cycles have support bounded uniformly in height and full actual task source cost integral ((1+kappa)|f|+|grad f|) dA_H at most 2*pi^2*B^2*((1+kappa)*(A0+1)+A1+1); both Green layers, full source-germ/root labels and fixed original outer plane compensation are retained. Target-germ radius and source collar may shrink.','not_accepted':['target arrival','new forward target','uniform holomorphic base radius','h=0 or T0=0 germ','arbitrary period classification','complete forward transfer','fixed far-core representation','strict endpoint budget','new competitor exclusion','T_QN','T_Q1','general CB uniqueness','diagnostics025-029 or stronger author claims'],'T_QN':'UNRESOLVED','T_Q1':'UNRESOLVED','CB':'UNRESOLVED','Horizon_Lean':'NOT_PERFORMED','canonical_changed':False,'publication_is_not_acceptance':True,'backend_attestation':'UNKNOWN'}
out.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
(P/'ACTUAL_FINAL_STATE.json').write_text(json.dumps({'recorded_at':v['recorded_at'],'native_return_at':ret['at'],'status':'RETURNED_CORRECT_SCOPED','native_run_id':ret['native_run_id'],'native_verifications_inflight':0,'owned_process_finished_observed':True,'previous_prepared_record_preserved':True},indent=2)+'\n',encoding='utf8')
print(json.dumps({'status':v['status'],'theorem':v['theorem'],'native_run_id':ret['native_run_id'],'T_QN':'UNRESOLVED'}))
