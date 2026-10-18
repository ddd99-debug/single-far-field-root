"""After exact final remote readback, close the owned archive keeper and save terminal evidence."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,time
from hard_stop_watchdog import process_time
A=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[1]))
P=A/'publication'; R=A/'runtime';M=A/'native/generation/results/c147'
def load(p):return json.loads(p.read_bytes().decode('utf-8-sig'))
def now():return datetime.now(timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def save_once(p,v):
    with p.open('xb') as f:f.write((json.dumps(v,ensure_ascii=False,indent=2)+'\n').encode())
def copy_exact(p,q):
    b=p.read_bytes()
    if q.exists():assert q.read_bytes()==b
    else:
        with q.open('xb') as f:f.write(b)

last=load(P/'LAST_PUBLICATION.json'); readback=load(Path(last['readback_file']))
assert '/archives/final_001/' in readback['prefix']
assert readback['remote_all_bytes_equal'] and readback['head']==last['head']
assert readback['PR91_preserved'] and readback['C064_absent'] and readback['local_head_index_branch_policy_preserved']
reg=load(R/'ROLE_REGISTRY.json');assert reg['native_verifications_inflight']==0
assert all(x['state'] in ('completed','stopped','not_started') for x in reg['roles'])
goal=load(R/'OLD_GOAL_AFTER_READONLY.json');assert goal['goal_status']=='paused'
marker=P/'FINAL_ARCHIVE_DONE.json'
if marker.exists():assert load(marker)['head']==last['head']
else:save_once(marker,{'at':now(),'activation':'C147_20261018T175443Z','head':last['head'],
    'final_mathematical_archive_readback_complete':True,'readback_sha256':sha(Path(last['readback_file']).read_bytes()),
    'native_verifications_inflight':0,'old_goal_status':'paused','model_requests':0,
    'terminal_receipt_append_still_pending':True,'no_automatic_research_resume':True})
observations=[]
for name in ('watchdog','resource_stop_relay','deadline_archive'):
    ready=load(R/name/'READY.json');end=time.monotonic()+15
    while process_time(ready['pid'])==ready['creation_time_100ns'] and time.monotonic()<end:time.sleep(.3)
    actual=process_time(ready['pid']);same=actual==ready['creation_time_100ns']
    observations.append({'role':name,'recorded_pid':ready['pid'],'expected_creation_100ns':ready['creation_time_100ns'],
      'observed_creation_100ns':actual,'same_owned_process_alive':same,
      'closed_receipt':load(R/name/'CLOSED.json') if (R/name/'CLOSED.json').exists() else 'UNKNOWN'})
    assert not same,'An owned nonmodel keeper is still alive; do not assert terminal closure'
copy_exact(Path(last['readback_file']),M/'PUBLICATION_FINAL_MATHEMATICAL_READBACK.json')
copy_exact(marker,M/'ops_final_001/PUBLIC_FINAL_ARCHIVE_DONE.json')
copy_exact(Path(__file__),M/'ops_final_001/complete_final_archive_001.py')
retry_records=[]
for p in sorted((P/'operations').glob('*/GET_TRANSPORT_RETRY.jsonl')):
    retry_records.append({'operation':p.parent.name,'bytes':p.stat().st_size,'sha256':sha(p.read_bytes()),
      'records':[json.loads(x) for x in p.read_text(encoding='utf-8').splitlines() if x.strip()]})
save_once(M/'PUBLICATION_GET_RETRY_RECEIPT.json',{'at':now(),'GET_transport_retry_records':retry_records,
    'HTTP_permission_or_rate_limit_retries':0,'write_retries':0,'model_calls':0})
keys=['math/FINAL_RESULT.md','math/review_002/STATEMENT_PACKET_002.md','math/review_002/PROOF_PACKET_002.md',
 'math/review_002/DEPENDENCIES_PACKET_002.md','math/review_002/DEPENDENCY_BINDINGS.json',
 'math/review_002/ACTUAL_RESPONSE.json','math/review_002/ACCEPTANCE.json','math/ACCEPTED_SCOPE_MAP.md',
 'delivery/OBJECT_INDEX.md']
links={}
for key in keys:
    row=last['files'][key]
    links[key]={'url':'https://github.com/ddd99-debug/single-far-field-root/blob/'+row['remote_commit']+'/'+row['remote_path'],
       'sha256':row['sha256'],'bytes':row['bytes']}
state={'at':now(),'activation':'C147_20261018T175443Z','status':'CLOSED_AT_CHECKPOINT',
 'final_mathematical_commit':last['head'],'readback_complete':True,'native_verifications_inflight':0,
 'owned_nonmodel_keepers':observations,'old_goal_status':'paused','goal_mutations':0,
 'T_QN_closed':False,'general_CB_closed':False,'new_original_pair_exclusion':False,
 'no_C148':True,'no_automatic_resume':True,'fixed_object_links':links,
 'scope':'All registered native roles already completed/stopped; these are owned-keeper observations only, not claims about unrelated services or hidden provider processes.'}
save_once(M/'ACTUAL_FINAL_STATE.json',state)
print(json.dumps({'at':state['at'],'final_mathematical_commit':last['head'],'owned_nonmodel_keepers_alive':0,
 'native_verifications_inflight':0,'old_goal':'paused','fixed_object_links':links}))
