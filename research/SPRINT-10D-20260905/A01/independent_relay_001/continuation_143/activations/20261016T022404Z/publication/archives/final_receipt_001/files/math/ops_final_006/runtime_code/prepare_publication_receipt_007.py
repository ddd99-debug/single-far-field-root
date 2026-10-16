from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(__file__).resolve().parents[1];R=A/'runtime';M=A/'native/generation/results/c143';O=M/'ops_final_006';P=A/'publication'
assert (P/'FINAL_ARCHIVE_DONE.json').exists() and (R/'deadline_archive/CLOSED.json').exists()
reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes());assert reg['native_verifications_inflight']==0 and all(x['state'] in ('completed','stopped','not_started') for x in reg['roles'])
at=datetime.now(timezone.utc).isoformat()
gate={'at':at,'activation_id':'C143_20261016T022404Z','reason':'FINAL_SAFE_PAUSE_AFTER_NATIVE_COMPLETION_AND_VERIFIED_ARCHIVE','generator':'NONMODEL','native_requests_inflight':0,'no_active_process_killed':True,'no_new_model_dispatch':True,'old_goal_mutated':False,'new_goal_created':False,'hard_end_reached':False,'quota_threshold_reached':False,'next_activation_authorized':False}
for name in ('STOP_NOW.json','STOP_LONG_DISPATCH.json'):
 p=R/name;assert not p.exists();p.write_text(json.dumps(gate,indent=2)+'\n',encoding='utf8')
(O/'FINAL_STOP_GATE_PUBLIC.json').write_text(json.dumps({'at':at,'runtime_gates':[{'path':name,'bytes':len((R/name).read_bytes()),'sha256':hashlib.sha256((R/name).read_bytes()).hexdigest()}for name in ('STOP_NOW.json','STOP_LONG_DISPATCH.json')],'content':gate},indent=2)+'\n',encoding='utf8')
for name in ('prepare_archive_revision_007.py','prepare_archive_revision_008.py','prepare_archive_revision_009.py','prepare_archive_revision_010.py','ack_final_archive_007.py','prepare_publication_receipt_007.py'):
 b=(R/name).read_bytes();dest=O/'runtime_code'/name;assert not dest.exists();dest.write_bytes(b)
print(json.dumps({'final_pause_gates_actual':True,'active_models_stopped_before_gate':True,'old_goal_unchanged':True,'new_model_calls':0}))

