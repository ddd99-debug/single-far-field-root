"""Settle C157 owned roles and resource guard after returned verification."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,importlib.util
A=Path(__file__).resolve().parents[2];R=A/'runtime';P=A/'coordinator'
def save(p,v):p.write_bytes((json.dumps(v,indent=2)+'\n').encode())
path=R/'ROLE_REGISTRY.json'
old=path.read_bytes();reg=json.loads(old)
assert reg['native_verifications_inflight']==0
assert all(r['state'] in ('completed','stopped','not_started') for r in reg['roles'])
identity=json.loads((P/'review_packet_001/NATIVE_RUNTIME_IDENTITY.json').read_bytes())
assert identity['native_session_id']!='UNKNOWN'
(P/'ROLE_REGISTRY_BEFORE_TERMINAL_BINDING_026.json').write_bytes(old)
for r in reg['roles']:
 if r['role']=='verifier':
  assert r['state']=='completed'
  r['thread_id']=identity['native_session_id']
  r['thread_identity_source']='Actual final native CLI session id; coordinator/review_packet_001/NATIVE_RUNTIME_IDENTITY.json'
save(path,reg)
spec=importlib.util.spec_from_file_location('guard026',R/'goal_resource_guard_003.py')
guard=importlib.util.module_from_spec(spec);spec.loader.exec_module(guard)
observed=[]
for r in reg['roles']:
 for p in r['owned_processes']:
  c=guard.process_time(p['pid']);assert c!=p['creation_time_100ns']
  observed.append(dict(p,observed_creation_time_100ns=c,original_identity_live=False))
save(P/'RESEARCH_TERMINAL_STATE_026.json',{'at':datetime.now(timezone.utc).isoformat(),'activation_id':reg['activation_id'],'native_inflight':0,'roles':reg['roles'],'owned_process_checks':observed,'new_model_dispatches':0,'goal_mutated':False,'private_provider_cancellation_attestation':'UNKNOWN','model_work_completed_locally':True})
marker=R/'RESOURCE_GUARD_CLOSE.json';assert not marker.exists()
save(marker,{'at':datetime.now(timezone.utc).isoformat(),'activation_id':reg['activation_id'],'reason':'Actual full-box independent verdict returned; all owned research identities settled; publication and supported own-Goal completion only remain.'})
print(json.dumps({'native_inflight':0,'author_stopped':True,'verifier_session':identity['native_session_id'],'resource_guard_graceful_close_requested':True,'own_goal_status':'unchanged_active'}))

