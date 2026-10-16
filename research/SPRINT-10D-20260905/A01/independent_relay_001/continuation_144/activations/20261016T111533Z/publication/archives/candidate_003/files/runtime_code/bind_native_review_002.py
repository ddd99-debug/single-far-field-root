from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(__file__).resolve().parents[1];M=A/'native/generation/results/c144';P=M/'review_002'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
req=json.loads((P/'REQUEST_BINDING.json').read_bytes());ret=json.loads((P/'NATIVE_RETURN_BINDING.json').read_bytes());response=json.loads((P/'ACTUAL_RESPONSE.json').read_bytes())
assert response['verdict']==ret['verdict']=='correct'
assert sha(P/'REQUEST.json')==ret['request_sha256']==req['request_sha256']
for key,name in [('statement','STATEMENT_PACKET_002.md'),('proof','PROOF_PACKET_002.md'),('dependencies','DEPENDENCIES_PACKET_002.md')]:
 assert sha(P/name)==req[key+'_sha256']
assert sha(P/'NATIVE_VERIFICATION.json')==ret['native_verification_sha256']
assert json.loads((P/'NATIVE_VERIFICATION.json').read_bytes())==response
assert (P/'OWNED_PROCESS_FINISHED.json').exists()
out=M/'ACCEPTANCE_PACKET_002.json';assert not out.exists()
v={'activation':'C144_20261016T111533Z','recorded_at':datetime.now(timezone.utc).isoformat(),'status':'ACCEPTED_NATIVE_SCOPED','theorem':'T_Q_closed_cone','native_run_id':ret['native_run_id'],'actual_return_at':ret['at'],'actual_verdict':'correct','statement_sha256':req['statement_sha256'],'proof_sha256':req['proof_sha256'],'dependencies_sha256':req['dependencies_sha256'],'request_sha256':req['request_sha256'],'native_response_sha256':sha(P/'NATIVE_VERIFICATION.json'),'response_path':'review_002/NATIVE_VERIFICATION.json','scope':'Under the exact hypothetical strictly nested same-data pair, select an apex on the same quartic Q inside the unchanged005 germ, with an empty real disk and every source contact transverse; match original roots and both complete fields; extend single-valuedly to a full neighborhood of every fixed positive-height closed truncated cone, with finite actual bounds. No extra chosen-contact transversality hypothesis.','not_accepted':['h=0 or T0=0','uniform T0/apex-family bounds','automatic enlargement beyond arbitrary old collars','later source-chain author work','complete forward Green transition','new forward escape target','fixed far source core','strict two-phase endpoint budget','new competitor exclusion','T_QN','T_Q1','general CB uniqueness'],'T_QN':'UNRESOLVED','T_Q1':'UNRESOLVED','CB':'UNRESOLVED','Horizon_Lean':'NOT_PERFORMED','canonical_changed':False,'publication_is_not_acceptance':True,'backend_attestation':'UNKNOWN'}
out.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
(P/'ACTUAL_FINAL_STATE.json').write_text(json.dumps({'recorded_at':v['recorded_at'],'native_return_at':ret['at'],'status':'RETURNED_CORRECT_SCOPED','native_run_id':ret['native_run_id'],'native_verifications_inflight':0,'owned_process_finished_observed':True,'previous_prepared_record_preserved':True},indent=2)+'\n',encoding='utf8')
cmd=A/'runtime/commands/023_closed_cone_native_acceptance.json';assert not cmd.exists()
cmd.write_text(json.dumps({'action':'steer','text':'review_002于2026-10-16T15:07:24.465431Z实际返回correct。已逐项核对S/P/D、request、native response哈希和退出，保存ACCEPTANCE_PACKET_002.json。准确接受T_Q_closed_cone：同Q全接触正则空盘、原根/两相全场匹配、每个固定正T0完整闭截锥及有限真实界；不含T0=0、全域一致界、完整后继、新前向目标、固定远核、严格预算/T_QN。继续当前完整源链，020适配本身计复用/准备；需要在同一e的两壁关联中产生实际新控制或准确阻断，不能用删除周期/自由J/C类别/未知界命名接到终端。4h合流仍按原T0于15:15:33Z，时钟不变。'},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'status':v['status'],'theorem':v['theorem'],'native_run_id':ret['native_run_id'],'T_QN':'UNRESOLVED'}))

