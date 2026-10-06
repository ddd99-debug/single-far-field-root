"""Extract C121 actual completed lifecycle/visible dispatches, not a new RPC."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
A=Path(__file__).resolve().parents[1]; E=A/'runtime/native_execution_001'
G=A.parent/'continuation_097/native/generation';P=G/'results/c018_topology/T026'
load=lambda f:json.loads(f.read_bytes());sha=lambda b:hashlib.sha256(b).hexdigest()
N=load(A/'GOAL_BINDING.json')['same_goal_native'];O='01a080e3-282a-72b1-9b37-66bc1ef76205'
TURN=load(E/'NATIVE_TURN_STARTED.json')['turn']['id']
def save(f,v):
    assert not f.exists(),str(f);f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
assert load(E/'PROCESS_EXIT.json')['exit_code']==0
final=load(E/'NATIVE_TURN_COMPLETED.json');assert final['native_uuid']==N and final['turn']['id']==TURN
assert final['turn']['status']=='completed' and final['turn']['error'] is None
assert load(P/'FINAL_READY.json')['safe_to_pause'] is True
def lineage_file(stem):
    matches=[f for f in (P/'prompt_lineage').iterdir() if f.name.lower().replace('.','_')==stem.lower().replace('.','_')]
    assert len(matches)==1,(stem,[f.name for f in matches]);return matches[0]
closes=[];author_count=reviewer_count=0
for tag in ('A','B','C','R1','R2'):
    if not any(f.name.lower().replace('.','_')==('spawn_'+tag+'_args.json').lower().replace('.','_') for f in (P/'prompt_lineage').iterdir()):
        assert tag in ('R1','R2'),'Missing actual author binding';continue
    sq=lineage_file('spawn_'+tag+'_args.json');sr=lineage_file('spawn_'+tag+'_return.json')
    request=load(sq);ret=load(sr);ret=ret.get('result',ret);aid=ret['agent_id']
    assert request['model']=='gpt-6-astra' and request['reasoning_effort']=='ultra' and request['fork_context'] is False
    cq=lineage_file('close_'+tag+'_args.json');cr=lineage_file('close_'+tag+'_return.json');assert load(cq)['target']==aid
    c=load(cr);c=c.get('result',c);previous=c['previous_status']
    assert previous=='completed' or set(previous)=={'completed'},(tag,previous)
    if tag in ('A','B','C'):author_count+=1
    else:reviewer_count+=1
    closes.append({'role':('AUTHOR_' if tag in ('A','B','C') else 'NONAUTHOR_')+tag,'agent_id':aid,'receipt':cr.relative_to(P).as_posix(),'sha256':sha(cr.read_bytes()),'previous_status':'completed','close_request_sha256':sha(cq.read_bytes()),'spawn_request_sha256':sha(sq.read_bytes()),'spawn_return_sha256':sha(sr.read_bytes()),'requested_model':'gpt-6-astra','requested_effort':'ultra','execution_backend':'UNKNOWN'})
assert author_count==3 and reviewer_count in (0,2)
gets={N:[],O:[]};sets=[];pins=[];visible=[]
for q in sorted(E.glob('REQUEST_*.json')):
    req=load(q);m=req['method'];response=q.with_name(q.name.replace('REQUEST_','RESPONSE_'));ret=load(response)
    assert 'error' not in ret and 'result' in ret
    if m in ('thread/goal/get','thread/goal/set'):
        tid=req['params']['threadId'];assert tid in (N,O)
        pins.append({'request':q.name,'response':response.name,'method':m,'threadId':tid,'request_sha256':sha(q.read_bytes()),'response_sha256':sha(response.read_bytes())})
        if m=='thread/goal/get':gets[tid].append(ret['result'])
        else:
            assert req['params']=={'threadId':N,'status':'paused'};sets.append(ret['result'])
    if m in ('thread/resume','turn/start','turn/steer'):
        assert req['params']['threadId']==N
        if m=='turn/steer':assert req['params']['expectedTurnId']==TURN
        elif m=='turn/start':assert req['params']['model']=='gpt-6-astra' and req['params']['effort']=='ultra' and req['params']['input'][0]['text']==(A/'NATIVE_STAGE_PROMPT.md').read_text(encoding='utf-8')
        dst=A/'prompt_lineage/actual_owner_rpc'/q.name;assert not dst.exists();dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(q.read_bytes())
        row={'method':m,'request':dst.relative_to(A).as_posix(),'request_sha256':sha(q.read_bytes()),'response_source':response.name,'response_sha256':sha(response.read_bytes()),'rpc_error':False}
        if m!='thread/resume':
            rr=dst.with_name(response.name);assert not rr.exists();rr.write_bytes(response.read_bytes());row['response']=rr.relative_to(A).as_posix();row['response_scope']='Actual metadata-only return, no hidden/private items'
        else:row['response_scope']='LOCAL_ONLY settings/history metadata, actual return hash only'
        if m=='turn/steer':row['returned_turnId']='NOT_CAPTURED_BY_EXISTING_METADATA_WRAPPER'
        visible.append(row)
assert len(gets[N])>=2 and len(gets[O])>=2 and sets
top0,top1=gets[N][0],gets[N][-1];old0,old1=gets[O][0],gets[O][-1]
assert all(g==old0 for g in gets[O]) and old1['goal']['status']=='paused'
expected=(A/'CURRENT_GOAL_OBJECTIVE.md').read_text(encoding='utf-8').strip()
assert top0['goal']['objective']==expected==top1['goal']['objective']
assert top0['goal']['createdAt']==1790920402==top1['goal']['createdAt']
assert top0['goal']['status']==top1['goal']['status']=='paused'
for key in ('tokensUsed','timeUsedSeconds'):assert top1['goal'][key]>=top0['goal'][key]
for name,value in [('OLD_GOAL_BEFORE.json',old0),('OLD_GOAL_FINAL_READBACK.json',old1),('TOPOLOGY_GOAL_BEFORE.json',top0),('TOPOLOGY_GOAL_END_PAUSE.json',sets[-1]),('TOPOLOGY_GOAL_FINAL_READBACK.json',top1)]:save(E/name,value)
completion={'schema':'c121-owned-native-completion-v1','extraction_utc':datetime.now(timezone.utc).isoformat(),'actual_last_goal_observation_utc':load(E/'SAFE_NATIVE_CLOSEOUT.json')['at'],'native_thread_id':N,'latest_mathematical_turn_id':TURN,'latest_mathematical_turn_status':'completed','latest_mathematical_turn_error':None,'actual_owner_process_exit_code':0,'all_C121_owned_roles_closed':True,'owned_authors':author_count,'owned_reviewers':reviewer_count,'owned_pending':0,'verification_service':'NOT_SUBMITTED','actual_goal_status':'paused','old_goal_unchanged_paused':True,'T0':load(A/'BOUNDARY.json')['T0'],'historical_counters_reset':False,'new_goal_or_lead':False,'automatic_C122':False,'unknowns':['backend execution identity','hidden global queues','legacy handle34478'],'lifecycle_source_pins':pins,'role_close_receipts':closes,'native_role_registry_sha256':sha((P/'ROLE_REGISTRY.json').read_bytes())}
save(A/'ROOT_NATIVE_STAGE_COMPLETION.json',completion)
save(E/'SUPPORTED_LIFECYCLE_BINDING.json',{'schema':'c121-real-rpc-field-extraction-v1','aliases_are_field_extractions_not_new_rpc_calls':True,'actual_source_pins':pins,'visible_dispatch_receipts':visible,'old_goal_equal_before_after':True,'same_goal_objective_and_createdAt_preserved':True,'no_model_requests_or_goal_writes_from_this_script':True})
save(A/'prompt_lineage/ACTUAL_OWNER_RPC_BINDING.json',{'schema':'c121-actual-visible-owner-requests-v1','requests':visible,'not_reconstructed_from_results':True,'private_transcripts_exported':False})
print(json.dumps({'main_turn':'completed','owner_exit':0,'same_topology_goal':'actually paused','old_goal':'unchanged paused','authors_closed':author_count,'reviewers_closed':reviewer_count,'fresh':'NOT_SUBMITTED','Goal_or_remote_actions_from_extraction':False}))
