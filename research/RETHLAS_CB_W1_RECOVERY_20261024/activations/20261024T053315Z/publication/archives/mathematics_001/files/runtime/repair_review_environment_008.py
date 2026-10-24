from pathlib import Path
from datetime import datetime,timezone
import json
A=Path(__file__).resolve().parents[1];R=A/'runtime'
now=lambda:datetime.now(timezone.utc).isoformat()
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
assert not (R/'native_review001/ACTUAL_REQUEST.json').exists()
assert not list((A/'native/verification/results').iterdir())
save(R/'native_review001/TOOL_FAILURE.json',{'at':now(),'stage':'import api.server before run allocation or model dispatch','error':'ModuleNotFoundError: fastapi in generation .venv-win','model_requests':0,'mathematical_verdict':'NONE','provider_inflight':0,'repair':'Use existing verification .venv-win; no installation, upgrade or permission change','preserved_stderr':'runtime/review001_launcher.stderr'})
reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes())
for x in reg['roles']:
 if x['role']=='verifier':x.update(state='stopped',model_requests=0,id='verifier001_pre_dispatch_failure')
reg['native_verifications_inflight']=0
reg['roles'].append({'role':'history_reader','id':'history_002','state':'active','owned_processes':[],'thread_id':json.loads((R/'history_002/THREAD_START.json').read_bytes())['thread_id']})
save(R/'ROLE_REGISTRY.json',reg)
K=json.loads((A/'RUN_CONTRACT.json').read_bytes());K.update(native_verification_calls=0,status='REVIEW_READY_AFTER_PRE_DISPATCH_TOOL_ERROR');save(A/'RUN_CONTRACT.json',K)
s=(R/'native_review_owned_005.py').read_text(encoding='utf8')
s=s.replace("D=R/'native_review001'","D=R/'native_review001_launch002'")
s=s.replace("assert all(x['state'] in ('completed','stopped','not_started') for x in reg['roles'])","assert all(x['state'] in ('completed','stopped','not_started') for x in reg['roles'] if x['role']=='author')\n    assert sum(x['state']=='active' for x in reg['roles'])<=1")
s=s.replace("{'role':'verifier','state':'active'","{'role':'verifier','id':'verifier001','state':'active'")
s=s.replace("'root_plus_verifier_active_roles':2","'root_plus_verifier_plus_archive_reader_active_roles':3")
(R/'native_review_owned_009.py').write_text(s,encoding='utf8')
print('SAME_FROZEN_PACKET_READY_EXISTING_VERIFICATION_ENVIRONMENT')
