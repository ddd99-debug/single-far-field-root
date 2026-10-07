"""Extract supported same-session lifecycle evidence from REAL recorded RPC returns.
No RPC, model request, Goal mutation, config write or process action is performed.
"""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(r'G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117'); E=A/'runtime/native_execution_001'; G=A.parent/'continuation_097/native/generation'
P=G/'results/c018_topology/T022'; N='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'; O='01a080e3-282a-72b1-9b37-66bc1ef76205'
load=lambda f:json.loads(f.read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(f,v):
 assert not f.exists(),str(f)
 f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
assert load(E/'PROCESS_EXIT.json')['exit_code']==0
final=load(E/'NATIVE_TURN_COMPLETED.json')
assert final['native_uuid']==N and final['turn']['id']=='01a10f4a-3ffd-7bf2-805e-feabe79a4538'
assert final['turn']['status']=='completed' and final['turn']['error'] is None
roles=load(P/'ROLE_REGISTRY_FINAL.json'); ready=load(P/'FINAL_READY.json')
assert len(roles['authors'])==3 and roles['reviewers']==[]
for row in roles['authors']:
 assert row['status']=='COMPLETED_CLOSE_RETURNED' and 'completed' in row['close_return']['previous_status']
assert ready['owned_pending']==0 and ready['service_pending']==0 and ready['actual_close_returns']==3
gets={N:[],O:[]}; sets=[]; pins=[]
for q in sorted(E.glob('REQUEST_*.json')):
 req=load(q); method=req['method']
 if method not in ('thread/goal/get','thread/goal/set'):continue
 resp=q.with_name(q.name.replace('REQUEST_','RESPONSE_')); ret=load(resp)
 assert 'error' not in ret and 'result' in ret
 tid=req['params']['threadId']; assert tid in (N,O)
 row={'request':q.name,'response':resp.name,'method':method,'threadId':tid,'request_sha256':sha(q.read_bytes()),'response_sha256':sha(resp.read_bytes())}
 pins.append(row)
 if method=='thread/goal/get':gets[tid].append(ret['result'])
 else:
  assert tid==N and req['params']=={'threadId':N,'status':'paused'}
  sets.append(ret['result'])
assert len(gets[N])>=2 and len(gets[O])>=2 and len(sets)==1
top0,top1=gets[N][0],gets[N][-1]; old0,old1=gets[O][0],gets[O][-1]
assert old0==old1 and old1['goal']['status']=='paused'
expected=(A/'CURRENT_GOAL_OBJECTIVE.md').read_text(encoding='utf-8').strip()
assert top0['goal']['objective']==expected==top1['goal']['objective']
assert top0['goal']['createdAt']==1790920402==top1['goal']['createdAt']
assert top0['goal']['status']=='paused' and top1['goal']['status']=='paused'
for n,v in [('OLD_GOAL_BEFORE.json',old0),('OLD_GOAL_FINAL_READBACK.json',old1),('TOPOLOGY_GOAL_BEFORE.json',top0),('TOPOLOGY_GOAL_END_PAUSE.json',sets[0]),('TOPOLOGY_GOAL_FINAL_READBACK.json',top1)]:
 save(E/n,v)
completion={'schema':'c117-owned-native-completion-v1','observed_from_actual_returns_utc':datetime.now(timezone.utc).isoformat(),'native_thread_id':N,'latest_mathematical_turn_id':final['turn']['id'],'latest_mathematical_turn_status':'completed','latest_mathematical_turn_error':None,'actual_owner_process_exit_code':0,'all_C117_owned_roles_closed':True,'owned_authors':3,'owned_reviewers':0,'owned_pending':0,'verification_service':'NOT_SUBMITTED','actual_goal_status':'paused','old_goal_unchanged_paused':True,'T0':'2026-10-06T03:25:26Z','historical_counters_reset':False,'new_goal_or_lead':False,'automatic_C118':False,'unknowns':['backend execution identity','hidden global queues','legacy handle34478'],'desktop_status_discrepancy_preserved':'runtime/OWNER_VS_DESKTOP_OBSERVATION_001.json','lifecycle_source_pins':pins,'role_close_receipts':['prompt_lineage/039_CLOSE_C_RETURN.json','prompt_lineage/043_CLOSE_A_RETURN.json','prompt_lineage/047_CLOSE_B_RETURN.json'],'native_ready_sha256':sha((P/'FINAL_READY.json').read_bytes())}
save(A/'ROOT_NATIVE_STAGE_COMPLETION.json',completion)
save(E/'SUPPORTED_LIFECYCLE_BINDING.json',{'schema':'c117-real-rpc-field-extraction-v1','aliases_are_field_extractions_not_rpc_calls':True,'actual_source_pins':pins,'old_goal_equal_before_after':True,'same_goal_objective_and_createdAt_preserved':True,'no_model_requests_or_goal_writes_from_this_script':True})
print(json.dumps({'main_turn':'completed','native_owner_process_exit':0,'same_topology_goal':'actually paused readback','old_goal':'unchanged paused','authors_closed':3,'reviewers_issued':0,'service':'NOT_SUBMITTED','Goal_or_remote_actions':False}))

