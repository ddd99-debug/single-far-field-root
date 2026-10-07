"""Extract lifecycle evidence from actual recorded C118 RPC returns; no RPC or mutation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

A=Path(__file__).resolve().parents[1]
E=A/'runtime/native_execution_001'
G=A.parent/'continuation_097/native/generation'
P=G/'results/c018_topology/T023'
N='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
O='01a080e3-282a-72b1-9b37-66bc1ef76205'
TURN='01a11046-f003-72f3-bd4f-b5a06f84bd84'
load=lambda f: json.loads(f.read_bytes())
sha=lambda b: hashlib.sha256(b).hexdigest()
def save(f,v):
    assert not f.exists(),str(f)
    f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')

assert load(E/'PROCESS_EXIT.json')['exit_code']==0
final=load(E/'NATIVE_TURN_COMPLETED.json')
assert final['native_uuid']==N and final['turn']['id']==TURN
assert final['turn']['status']=='completed' and final['turn']['error'] is None
roles=load(P/'ROLE_REGISTRY.json')
assert len(roles['authors'])==3 and roles['reviewers']['count']==0
for row in roles['authors']:
    assert row['status']=='COMPLETED_THEN_CLOSE_RETURNED'
    assert 'completed' in row['observed_previous_status']
    actual=load(P/row['close_receipt'])['actual_return']
    assert actual['previous_status']==row['observed_previous_status']
assert roles['owned_pending_requests']==0
assert roles['verification']['issued']==roles['verification']['pending']==0
assert roles['formalization']=='NOT_FORMALIZED'
gets={N:[],O:[]}; sets=[]; pins=[]
for q in sorted(E.glob('REQUEST_*.json')):
    req=load(q); method=req['method']
    if method not in ('thread/goal/get','thread/goal/set'): continue
    resp=q.with_name(q.name.replace('REQUEST_','RESPONSE_')); ret=load(resp)
    assert 'error' not in ret and 'result' in ret
    tid=req['params']['threadId']; assert tid in (N,O)
    pins.append({'request':q.name,'response':resp.name,'method':method,
                 'threadId':tid,'request_sha256':sha(q.read_bytes()),
                 'response_sha256':sha(resp.read_bytes())})
    if method=='thread/goal/get': gets[tid].append(ret['result'])
    else:
        assert req['params']=={'threadId':N,'status':'paused'}
        sets.append(ret['result'])
assert len(gets[N])>=2 and len(gets[O])>=2 and len(sets)==1
top0,top1=gets[N][0],gets[N][-1]; old0,old1=gets[O][0],gets[O][-1]
assert old0==old1 and old1['goal']['status']=='paused'
expected=(A/'CURRENT_GOAL_OBJECTIVE.md').read_text(encoding='utf-8').strip()
assert top0['goal']['objective']==expected==top1['goal']['objective']
assert top0['goal']['createdAt']==1790920402==top1['goal']['createdAt']
assert top0['goal']['status']==top1['goal']['status']=='paused'
for name,val in [('OLD_GOAL_BEFORE.json',old0),('OLD_GOAL_FINAL_READBACK.json',old1),
                 ('TOPOLOGY_GOAL_BEFORE.json',top0),('TOPOLOGY_GOAL_END_PAUSE.json',sets[0]),
                 ('TOPOLOGY_GOAL_FINAL_READBACK.json',top1)]:
    save(E/name,val)
close_names=['prompt_lineage/close_'+x+'_return.json' for x in 'ABC']
for name in close_names:
    assert 'completed' in load(P/name)['actual_return']['previous_status']
completion={'schema':'c118-owned-native-completion-v1',
    'observed_from_actual_returns_utc':datetime.now(timezone.utc).isoformat(),
    'native_thread_id':N,'latest_mathematical_turn_id':TURN,
    'latest_mathematical_turn_status':'completed','latest_mathematical_turn_error':None,
    'actual_owner_process_exit_code':0,'all_C118_owned_roles_closed':True,
    'owned_authors':3,'owned_reviewers':0,'owned_pending':0,
    'verification_service':'NOT_SUBMITTED','actual_goal_status':'paused',
    'old_goal_unchanged_paused':True,'T0':'2026-10-06T08:09:10Z',
    'historical_counters_reset':False,'new_goal_or_lead':False,'automatic_C119':False,
    'unknowns':['backend execution identity','hidden global queues','legacy handle34478'],
    'lifecycle_source_pins':pins,'role_close_receipts':close_names,
    'native_role_registry_sha256':sha((P/'ROLE_REGISTRY.json').read_bytes())}
save(A/'ROOT_NATIVE_STAGE_COMPLETION.json',completion)
save(E/'SUPPORTED_LIFECYCLE_BINDING.json',{
    'schema':'c118-real-rpc-field-extraction-v1',
    'aliases_are_field_extractions_not_rpc_calls':True,'actual_source_pins':pins,
    'old_goal_equal_before_after':True,'same_goal_objective_and_createdAt_preserved':True,
    'no_model_requests_or_goal_writes_from_this_script':True})
print(json.dumps({'main_turn':'completed','native_owner_process_exit':0,
    'same_topology_goal':'actually paused readback','old_goal':'unchanged paused',
    'authors_closed':3,'reviewers_issued':0,'service':'NOT_SUBMITTED',
    'Goal_or_remote_actions':False}))
