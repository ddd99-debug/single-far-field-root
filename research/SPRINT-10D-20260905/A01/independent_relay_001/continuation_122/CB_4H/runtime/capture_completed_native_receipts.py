"""Extract real completed C122 lifecycle and visible dispatches. No RPC or Goal writes."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json

A=Path(__file__).resolve().parents[1]; E=A/'runtime/native_execution_001'
G=A.parents[1]/'continuation_097/native/generation'; P=G/'results/c018_topology/T027'
load=lambda f:json.loads(f.read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
N=load(A/'GOAL_BINDING.json')['same_goal_native']
O='01a080e3-282a-72b1-9b37-66bc1ef76205'
TURN=load(E/'NATIVE_TURN_STARTED.json')['turn']['id']
def save(f,v):
    assert not f.exists(),str(f)
    f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
def unwrap(v):
    return v.get('actual_return',v.get('result',v))

assert load(E/'PROCESS_EXIT.json')['exit_code']==0
final=load(E/'NATIVE_TURN_COMPLETED.json')
assert final['native_uuid']==N and final['turn']['id']==TURN
assert final['turn']['status']=='completed' and final['turn']['error'] is None
assert load(P/'FINAL_READY.json')['safe_to_pause'] is True
closes=[]
review_tags=tuple(t for t in ('R1','R2','R3') if (P/'prompt_lineage'/('spawn_'+t+'_args.json')).exists())
assert len(review_tags)==3 or (A/'PROMPT_LINEAGE/USER_STOP_001.md').is_file(), 'Fewer than planned reviews requires the actual superseding user stop'
roles=('A1','B1','C1','A2','B2','C2')+review_tags
for tag in roles:
    sq=P/'prompt_lineage'/('spawn_'+tag+'_args.json')
    sr=sq.with_name('spawn_'+tag+'_return.json')
    request=load(sq); ret=unwrap(load(sr)); aid=ret['agent_id']
    assert request['model']=='gpt-6-astra' and request['reasoning_effort']=='max'
    assert request['fork_context'] is False
    cq=sq.with_name('close_'+tag+'_args.json')
    cr=sq.with_name('close_'+tag+'_return.json')
    if tag=='B2' and not cq.exists():
        cq=sq.with_name('user_stop_close_B2_request.json')
        cr=sq.with_name('user_stop_close_B2_return.json')
    close_request=load(cq)
    assert close_request.get('args',close_request)['target']==aid
    previous=unwrap(load(cr))['previous_status']
    row={'role':('NONAUTHOR_' if tag.startswith('R') else 'AUTHOR_')+tag,
         'agent_id':aid,'receipt':cr.relative_to(P).as_posix(),
         'sha256':sha(cr.read_bytes()),'close_request_sha256':sha(cq.read_bytes()),
         'spawn_request_sha256':sha(sq.read_bytes()),'spawn_return_sha256':sha(sr.read_bytes()),
         'requested_model':'gpt-6-astra','requested_effort':'max','execution_backend':'UNKNOWN'}
    if previous=='completed' or isinstance(previous,dict) and set(previous)=={'completed'}:
        row['observed_preclose_status']='completed'
    else:
        assert tag=='B1' and previous=='running',(tag,previous)
        post=P/'prompt_lineage/wait_B1_postclose_record.json'
        assert unwrap(load(post))['status'][aid]=='not_found'
        row.update(observed_preclose_status='running',
                   later_owned_context_status='not_found',
                   later_status_receipt=post.relative_to(P).as_posix(),
                   later_status_sha256=sha(post.read_bytes()),
                   qualification='Queued steer reactivated author; not a normal close from completed. Last reactivated activity unknown.')
    closes.append(row)

gets={N:[],O:[]}; sets=[]; pins=[]; visible=[]
for q in sorted(E.glob('REQUEST_*.json')):
    req=load(q); m=req['method']
    response=q.with_name(q.name.replace('REQUEST_','RESPONSE_')); ret=load(response)
    assert 'error' not in ret and 'result' in ret
    if m in ('thread/goal/get','thread/goal/set'):
        tid=req['params']['threadId']; assert tid in (N,O)
        pins.append({'request':q.name,'response':response.name,'method':m,'threadId':tid,
                     'request_sha256':sha(q.read_bytes()),'response_sha256':sha(response.read_bytes())})
        if m=='thread/goal/get':gets[tid].append(ret['result'])
        else:
            assert req['params']=={'threadId':N,'status':'paused'}
            sets.append(ret['result'])
    if m in ('thread/resume','turn/start','turn/steer'):
        assert req['params']['threadId']==N
        if m=='turn/steer':assert req['params']['expectedTurnId']==TURN
        elif m=='turn/start':
            assert req['params']['model']=='gpt-6-astra' and req['params']['effort']=='max'
            assert req['params']['input'][0]['text']==(A/'NATIVE_STAGE_PROMPT.md').read_text(encoding='utf-8')
        dst=A/'PROMPT_LINEAGE/actual_owner_rpc'/q.name
        assert not dst.exists()
        dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(q.read_bytes())
        row={'method':m,'request':dst.relative_to(A).as_posix(),'request_sha256':sha(q.read_bytes()),
             'response_source':response.name,'response_sha256':sha(response.read_bytes()),'rpc_error':False}
        if m!='thread/resume':
            rr=dst.with_name(response.name); assert not rr.exists();rr.write_bytes(response.read_bytes())
            row.update(response=rr.relative_to(A).as_posix(),response_scope='Actual metadata-only return, no hidden/private items')
        else:row['response_scope']='LOCAL_ONLY settings/history metadata; actual return hash only'
        if m=='turn/steer':row['returned_turnId']='NOT_CAPTURED_BY_EXISTING_METADATA_WRAPPER'
        visible.append(row)

assert len(gets[N])>=2 and len(gets[O])>=2 and sets
top0,top1=gets[N][0],gets[N][-1]; old0,old1=gets[O][0],gets[O][-1]
assert all(g==old0 for g in gets[O]) and old1['goal']['status']=='paused'
expected=(A/'CURRENT_GOAL_OBJECTIVE.md').read_text(encoding='utf-8').strip()
assert top0['goal']['objective']==expected==top1['goal']['objective']
assert top0['goal']['createdAt']==1790920402==top1['goal']['createdAt']
assert top0['goal']['status']==top1['goal']['status']=='paused'
for key in ('tokensUsed','timeUsedSeconds'):assert top1['goal'][key]>=top0['goal'][key]
for name,value in [('OLD_GOAL_BEFORE.json',old0),('OLD_GOAL_FINAL_READBACK.json',old1),
                   ('TOPOLOGY_GOAL_BEFORE.json',top0),('TOPOLOGY_GOAL_END_PAUSE.json',sets[-1]),
                   ('TOPOLOGY_GOAL_FINAL_READBACK.json',top1)]:
    save(E/name,value)
completion={
    'schema':'c122-owned-native-completion-v1','extraction_utc':datetime.now(timezone.utc).isoformat(),
    'actual_last_goal_observation_utc':load(E/'SAFE_NATIVE_CLOSEOUT.json')['at'],
    'native_thread_id':N,'latest_mathematical_turn_id':TURN,'latest_mathematical_turn_status':'completed',
    'latest_mathematical_turn_error':None,'actual_owner_process_exit_code':0,
    'all_C122_owned_roles_closed':True,'owned_authors':6,'owned_reviewers':len(review_tags),'owned_pending':0,
    'pending_scope':'Observable owned native contexts only, not invisible backend requests',
    'owned_backend_requests':'UNKNOWN',
    'independent_review_schedule':'Stopped by the actual user request; only already-started reviews may complete',
    'B1_close_qualification':'Closed from running after queued steer; later owned context not_found. Do not rewrite as completed.',
    'verification_service':'NOT_SUBMITTED','actual_goal_status':'paused','old_goal_unchanged_paused':True,
    'T0':load(A/'BOUNDARY.json')['T0'],'historical_counters_reset':False,'new_goal_or_lead':False,
    'automatic_C123':False,'unknowns':['backend execution identity','hidden global queues','legacy handle34478'],
    'lifecycle_source_pins':pins,'role_close_receipts':closes,
    'native_role_registry_source':'ROLE_REGISTRY.md',
    'native_role_registry_sha256':sha((P/'ROLE_REGISTRY.md').read_bytes())}
save(A/'ROOT_NATIVE_STAGE_COMPLETION.json',completion)
save(E/'SUPPORTED_LIFECYCLE_BINDING.json',{'schema':'c122-real-rpc-field-extraction-v1',
    'aliases_are_field_extractions_not_new_rpc_calls':True,'actual_source_pins':pins,
    'visible_dispatch_receipts':visible,'old_goal_equal_before_after':True,
    'same_goal_objective_and_createdAt_preserved':True,'no_model_requests_or_goal_writes_from_this_script':True})
save(A/'PROMPT_LINEAGE/ACTUAL_OWNER_RPC_BINDING.json',{'schema':'c122-actual-visible-owner-requests-v1',
    'requests':visible,'not_reconstructed_from_results':True,'private_transcripts_exported':False})
print(json.dumps({'main_turn':'completed','owner_exit':0,'same_topology_goal':'actually paused',
    'old_goal':'unchanged paused','authors_closed':6,'reviewers_closed':len(review_tags),
    'B1_previous_running_preserved':True,'fresh':'NOT_SUBMITTED','Goal_or_remote_actions_from_extraction':False}))
