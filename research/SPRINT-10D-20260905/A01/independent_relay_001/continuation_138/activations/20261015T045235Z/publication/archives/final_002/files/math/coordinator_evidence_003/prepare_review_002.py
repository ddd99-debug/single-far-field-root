from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(__file__).resolve().parents[1];M=A/'native/generation/results/c138'
sha=lambda b:hashlib.sha256(b).hexdigest()
ready=json.loads((M/'REVIEW_READY_002.json').read_bytes())
task=(A/'inputs/task/TASK.md').read_bytes()
assert (M/'TASK.md').read_bytes()==task
checks=[]
for stem in ('STATEMENT','PROOF','DEPENDENCIES'):
    before=(M/(stem+'_DRAFT_002.md')).read_bytes().decode('utf-8-sig')
    expected=before.replace('statement draft 002','statement packet 002').replace('proof draft 002','proof packet 002').replace('dependencies draft 002','dependencies packet 002')
    expected=expected.replace("the user's subsequent explicit no-Git/no-Horizon instructions","the outer coordinator's subsequent explicit native no-Git/no-Horizon dispatch restrictions")
    expected=expected.replace('Later user instructions prohibit Git writes and Horizon in this author lane','Later native coordinator dispatch restrictions prohibit Git writes and Horizon in this author lane')
    raw=(M/(stem+'_PACKET_002.md')).read_bytes()
    wanted=expected.encode('utf-8')+(task if stem!='DEPENDENCIES' else b'')
    assert raw==wanted, 'Unscreened change from full-read draft '+stem
    row=next(x for x in ready['files'] if Path(x['path']).name==stem+'_PACKET_002.md')
    assert len(raw)==row['bytes'] and sha(raw)==row['sha256']
    checks.append({'file':stem+'_PACKET_002.md','bytes':len(raw),'sha256':sha(raw),'screened_body_identical':True,'human_task_exact_suffix':raw.endswith(task) if stem!='DEPENDENCIES' else None})
helper=json.loads((M/'ROLE_STATUS_004.json').read_bytes());assert helper['helper_status']=='COMPLETED'
assert (M/'review_001/ACTUAL_RESPONSE.json').exists() and (M/'review_001/NATIVE_RETURN_BINDING.json').exists()
target=M/'COORDINATOR_VERIFIER_SLOT_BINDING_002.json';assert not target.exists()
value={'at':datetime.now(timezone.utc).isoformat(),'helper_terminal_confirmed':True,
    'confirmation_source':'Actual helper final return and native author collaboration status ROLE_STATUS_004; no reactivation since.',
    'native_verifiers_inflight_before':0,'prior_verifier_actual_response_sha256':sha((M/'review_001/ACTUAL_RESPONSE.json').read_bytes()),
    'roles_during_review':['outer coordinator','native author','native verifier'],'max_active_model_roles':3,
    'requested_model':'gpt-6-astra','requested_effort':'ultra','scope':'Full T_sph packet002, not general N/CB','screening_is_not_acceptance':True,
    'packet_binding_sha256':sha((M/'PACKET_BINDING_002.json').read_bytes()),'files':checks}
target.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'ready':True,'scope':value['scope'],'all_frozen_bytes_match':True}))
