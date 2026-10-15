from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os
A=Path(__file__).resolve().parents[1];M=A/'native/generation/results/c142';O=M/'review_001'
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
    t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(t,p)
K=json.loads((A/'RUN_CONTRACT.json').read_bytes());t=datetime.now(timezone.utc)
r=json.loads((O/'ACTUAL_RESPONSE.json').read_bytes());b=json.loads((O/'FINAL_PACKET_BINDING.json').read_bytes())
assert r['verdict']=='correct' and not r['verification_report']['critical_errors'] and not r['verification_report']['gaps']
assert all(x['unchanged'] for x in b['files'])
assert (O/'OWNED_PROCESS_FINISHED.json').exists()
remaining=(datetime.fromisoformat(K['closeout_utc'])-t).total_seconds()
assert remaining>=7200 and not (A/'runtime/STOP_NOW.json').exists()
reg=json.loads((A/'runtime/ROLE_REGISTRY.json').read_bytes());assert reg['native_verifications_inflight']==0
assert json.loads((A/'runtime/controller/MAIN_LAST_RETURN.json').read_bytes())['turn']['status']=='completed'
value={'at':t.isoformat(),'theorem':'T_ell','status':'RETHLAS_VERIFIED','native_verdict':'correct','native_run_id':json.loads((O/'NATIVE_CALL_STARTED.json').read_bytes())['native_run_id'],'proof_sha256':sha((M/'PROOF.md').read_bytes()),'proof_bytes':len((M/'PROOF.md').read_bytes()),'statement_sha256':sha((M/'STATEMENT.md').read_bytes()),'dependencies_sha256':sha((M/'DEPENDENCIES.md').read_bytes()),'request_sha256':sha((O/'REQUEST.json').read_bytes()),'response_sha256':sha((O/'ACTUAL_RESPONSE.json').read_bytes()),'critical_errors':[],'gaps':[],'scope':'Arbitrary ellipsoid reference, arbitrary fixed real k>0 and unit d, same coefficient-one plane, against every TASK-defined smooth CB competitor. New coverage: strict triaxial and oblate. Sphere and prolate are historical coverage.','general_two_nonellipsoid_CB':'UNRESOLVED','Lean_status':'NOT_FORMALIZED','novelty_world_first':'NOT_CLAIMED','canonical_changed':False,'model_review_is_not_human_peer_review':True}
assert not (M/'ACCEPTANCE.json').exists();save(M/'ACCEPTANCE.json',value)
gate={'at':t.isoformat(),'activation_id':K['activation_id'],'main_theorem':'T_ell','main_actual_correct':True,'main_proof_sha256':value['proof_sha256'],'main_response_sha256':value['response_sha256'],'remaining_to_closeout_seconds':remaining,'minimum_remaining_seconds':7200,'gate':'OPEN','only_one_nonellipsoid_probe':True,'new_stage':False,'T0_unchanged':K['T0_utc'],'hard_end_unchanged':K['hard_end_utc'],'next_action':'Continue same native author on transferable criterion and one exact quartic-field continuation test; no additional geometry family'}
save(M/'EXTENSION_GATE.json',gate)
(M/'MAIN_ACCEPTANCE_SUMMARY.md').write_text('# C142 main theorem: actual independent native acceptance\n\nT_ell is RETHLAS_VERIFIED for the exact frozen PROOF.md, SHA-256 '+value['proof_sha256']+'. Native run '+value['native_run_id']+' returned correct with empty critical_errors and gaps. The exact request, all carrying sources, native return and bindings are in review_001.\n\nThis covers any ellipsoid reference, including strict triaxial and oblate, against every task-defined smooth CB competitor for the original fixed coefficient-one plane. It does not prove general uniqueness for two nonellipsoids. No Lean verification, human endorsement or worldwide novelty claim is made. The first candidate, its author-only status records and every original byte remain frozen.\n\nThe extension gate is now open under the original C142 clock. Only the upgrade\'s single nonellipsoid test may proceed. The old Goal stays paused and no C143 is authorized.\n',encoding='utf8')
print(json.dumps(gate,ensure_ascii=False))
