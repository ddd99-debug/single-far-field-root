"""Read actual owned exits before closing author role for independent review."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,importlib.util
A=Path(__file__).resolve().parents[1];R=A/'runtime';C=A/'coordinator'
spec=importlib.util.spec_from_file_location('identity',R/'process_identity_016.py')
g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
out=C/'AUTHOR_SETTLED_033.json';assert not out.exists()
reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes())
assert reg['activation_id']=='C158_20261021T081909Z' and reg['native_verifications_inflight']==0
exitrec=json.loads((R/'controller002/EXIT.json').read_bytes())
assert exitrec['appserver_exit']==0 and exitrec['turn_id_last_known'] is None
checks=[]
for role in reg['roles']:
 assert role['role']=='author' and role['thread_id']=='01a15d91-84b5-7412-9695-2251e97f48f3'
 for p in role['owned_processes']:
  current=g.process_time(p['pid']);assert current!=p['creation_time_100ns']
  checks.append(dict(**p,observed_creation=current,original_identity_absent=True))
 role['state']='stopped';role['turn_id']=None
hist=json.loads((A/'native/generation/results/c158/OWNED_COMPUTATIONS.json').read_bytes())['history']
ended={(x['process']['pid'],x['process']['creation_time_100ns']) for x in hist if x['event']=='finished'}
started=[x for x in hist if x['event']=='started']
for x in started:
 p=x['process'];assert (p['pid'],p['creation_time_100ns']) in ended
 assert g.process_time(p['pid'])!=p['creation_time_100ns']
events=[json.loads(x) for x in (R/'controller002/TURN_EVENTS.jsonl').read_text().splitlines()]
at=datetime.now(timezone.utc).isoformat()
rec=dict(at=at,activation_id=reg['activation_id'],owned_process_checks=checks,
 numerical_started=len(started),all_have_terminal_records=True,all_original_numerical_identities_absent=True,
 actual_last_turn_events=events[-4:],controller_exit=exitrec,goal_mutations=0,
 native_verifications_inflight=0,provider_cancellation_attestation='UNKNOWN',
 local_author_stopped_before_nonauthor_request=True)
out.write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
(R/'ROLE_REGISTRY.json').write_text(json.dumps(reg,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps(dict(author_stopped=True,numerical_started=len(started),native_inflight=0,goal_mutations=0)))
