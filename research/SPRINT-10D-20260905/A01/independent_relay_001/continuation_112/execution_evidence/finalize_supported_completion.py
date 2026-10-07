"""Bind actual app completion/normal child closures; no state or model request."""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib
A=Path(__file__).resolve().parents[1]
G=A.parent/'continuation_097/native/generation'
P=G/'results/c018_topology/T017'; Q=P/'audit001'
load=lambda f:json.loads(f.read_bytes())
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
def save(f,v):
    assert not f.exists(),str(f)
    f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
observed=load(A/'runtime/SUPPORTED_APP_REVIEW_COMPLETION.json')
N='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
assert observed['native_thread_id']==N and observed['actual_turn']['status']=='completed'
assert observed['thread_status']['type']=='idle'
ready=load(Q/'FINAL_READY.json')
assert ready['owned_pending_requests']==0 and ready['cumulative_new_children']==5
role_rows=[]
for label,f in [(s,P/'execution001'/f'{s}_CLOSE_ACTUAL.json') for s in ('A','B','C')]+[(s,Q/f'{s}_CLOSE_ACTUAL.json') for s in ('R1','R2')]:
    row=load(f)
    assert isinstance(row['actual_return']['previous_status'],dict)
    assert 'completed' in row['actual_return']['previous_status'],str(f)
    role_rows.append({'role':label,'target':row['target'],'actual_close_record':str(f.relative_to(G)),
                     'record_sha256':sha(f),'closed_after_actual_completed_return':True})
receipt={'native_thread_id':N,'actual_turn_id':observed['actual_turn']['id'],
         'actual_turn_status':observed['actual_turn']['status'],'observed_utc':observed['observed_utc'],
         'actual_app_completion':observed,'all_owned_roles_closed':True,
         'same_C112_T0':ready['T0'],'no_next_stage':True}
save(A/'runtime/native_execution_002/MATH_TURN_COMPLETED_FROM_SUPPORTED_APP.json',receipt)
save(A/'ROOT_NATIVE_STAGE_COMPLETION.json',{'schema':'c112-root-actual-native-completion-v1',
    'observed_utc':observed['observed_utc'],'native_thread_id':N,
    'latest_mathematical_turn_status':observed['actual_turn']['status'],
    'latest_turn':observed['actual_turn'],'same_C112_sequential_turns':2,
    'author_turn':'01a10992-615b-7510-957c-07a9fc0b605a',
    'audit_turn':observed['actual_turn']['id'],'all_C112_owned_roles_closed':True,
    'actual_closed_roles':role_rows,'owned_pending_requests':0,'hidden_global_queue':'UNKNOWN',
    'audit_final_ready_sha256':sha(Q/'FINAL_READY.json'),'auto_C113':False})
entries=[]
for line in (Q/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    digest,name=line.split('  ',1)
    f=Q/name
    assert f.resolve().is_relative_to(Q.resolve()) and sha(f)==digest,name
    entries.append({'path':name,'sha256':digest,'bytes':f.stat().st_size})
assert len(entries)==ready['audit_files_hashed']==44
for r in ready['bindings']:assert sha(Q/r['path'])==r['sha256'],r['path']
save(A/'runtime/FINAL_AUDIT_SEAL_CHECK.json',{'schema':'c112-root-final-audit-seal-v1',
    'observed_utc':datetime.now(timezone.utc).isoformat(),'files_checked':len(entries),
    'all_exact':True,'entries':entries,'ready_sha256':sha(Q/'FINAL_READY.json')})
print(json.dumps({'latest_math_turn':'completed','actual_roles_closed':5,'audit_files_exact':44,
                  'goal_action_by_this_helper':False,'no_model_or_service_calls':True}))
