from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(__file__).resolve().parents[1];M=A/'native/generation/results/c144';P=M/'review_001'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
ready=json.loads((P/'REVIEW_READY.json').read_bytes());req=json.loads((P/'REQUEST_BINDING.json').read_bytes());ret=json.loads((P/'NATIVE_RETURN_BINDING.json').read_bytes());response=json.loads((P/'ACTUAL_RESPONSE.json').read_bytes())
assert response['verdict']=='correct' and ret['verdict']=='correct'
assert sha(P/'REQUEST.json')==ret['request_sha256']==req['request_sha256']
assert sha(P/'STATEMENT_PACKET_001.md')==req['statement_sha256']
assert sha(P/'PROOF_PACKET_001.md')==req['proof_sha256']
assert sha(P/'DEPENDENCIES_PACKET_001.md')==req['dependencies_sha256']
assert sha(P/'NATIVE_VERIFICATION.json')==ret['native_verification_sha256']
assert json.loads((P/'NATIVE_VERIFICATION.json').read_bytes())==response
assert (P/'OWNED_PROCESS_FINISHED.json').exists()
out=M/'ACCEPTANCE_PACKET_001.json';assert not out.exists()
v={'activation':'C144_20261016T111533Z','recorded_at':datetime.now(timezone.utc).isoformat(),'status':'ACCEPTED_NATIVE_SCOPED','theorem':'T_RN_transverse','native_run_id':ret['native_run_id'],'actual_return_at':ret['at'],'actual_verdict':'correct','statement_sha256':req['statement_sha256'],'proof_sha256':req['proof_sha256'],'dependencies_sha256':req['dependencies_sha256'],'request_sha256':req['request_sha256'],'native_response_sha256':sha(P/'NATIVE_VERIFICATION.json'),'response_path':'review_001/NATIVE_VERIFICATION.json','scope':'Same actual two-phase source germs on every compact positive reverse-null interval, under the submitted strict-nesting setting and nu_D(a).n>0. Finite chart/norm control and exact old-ball comparison, with strict enlargement conditional on its explicit inequality.','not_accepted':['h=0 real-source endpoint','zero-transversality contacts','019-021 or coordinator011','complete forward source transition','finite endpoint strict two-phase budget','new competitor exclusion','T_QN','T_Q1','general CB uniqueness'],'T_QN':'UNRESOLVED','T_Q1':'UNRESOLVED','CB':'UNRESOLVED','Horizon_Lean':'NOT_PERFORMED','canonical_changed':False,'publication_is_not_acceptance':True,'backend_attestation':'UNKNOWN'}
out.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
(P/'ACTUAL_FINAL_STATE.json').write_text(json.dumps({'recorded_at':v['recorded_at'],'native_return_at':ret['at'],'status':'RETURNED_CORRECT_SCOPED','native_run_id':ret['native_run_id'],'native_verifications_inflight':0,'owned_process_finished_observed':True,'previous_prepared_record_preserved':True},indent=2)+'\n',encoding='utf8')
cmd=A/'runtime/commands/018_scoped_native_acceptance.json';assert not cmd.exists()
cmd.write_text(json.dumps({'action':'steer','text':'review_001实际于14:35:00Z返回correct，外层已核对原生返回、S/P/D/REQUEST哈希与完成记录，保存results/c144/ACCEPTANCE_PACKET_001.json。只接受T_RN_transverse；无h=0、无零横向、无完整后继/端点预算/T_QN，019-021与011不继承。后续可准确复用已接受反向源胚证明，继续当前同Q倾斜空盘/完整源链的实质难点，不因局部correct停机或新增无关小题。'},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'acceptance':str(out),'scope':v['scope'],'native_run_id':ret['native_run_id'],'T_QN':'UNRESOLVED'}))

