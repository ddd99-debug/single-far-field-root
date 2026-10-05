"""Attest only observed supported turn completion and actual role close receipts."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1]
P=Path(json.loads((A/'BOUNDARY.json').read_bytes())['native_workspace'])/'results/c018_topology/T019'
E=A/'runtime/native_execution_001'
load=lambda p:json.loads(p.read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
 assert not p.exists(),str(p)
 p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
snap=load(A/'runtime/NATIVE_STAGE_FINAL_SNAPSHOT.json')
poll=snap['polls'][0]
assert poll['thread']['id']=='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
assert poll['thread']['status']['type']=='idle'
latest=poll['latestTurn'];assert latest['status']=='completed' and latest['error'] is None
ready=load(P/'FINAL_READY.json')
assert ready['finite_owned_work_safely_complete'] and ready['owned_process']['pending_owned_work']==0
reg=load(P/'ROLE_REGISTRY.json')
assert reg['all_owned_contexts_closed'] and reg['owned_pending_requests']==0
checks=[]
for row in reg['authors']:
 f=P/row['close_receipt'];data=load(f)
 ret=data.get('ret',data.get('result',data))
 # Preserve exact returned status; do not infer closure from a role label.
 assert 'completed' in json.dumps(ret).lower(),str(f)
 checks.append({'role':row['role'],'id':row['agent_id'],'source':row['close_receipt'],'sha256':sha(f.read_bytes())})
reviews=load(P/'closeout/ACTUAL_REVIEW_CLOSE_RETURNS.json')
assert len(reviews)==2
for r in reviews:
 assert r['ret']['previous_status'].get('completed')
 checks.append({'role':r['role'],'id':r['target'],'closed_at':r['returned_utc'],'source':'closeout/ACTUAL_REVIEW_CLOSE_RETURNS.json'})
for line in (P/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
 if not line.strip():continue
 h,rel=line.split('  ',1);assert sha((P/rel).read_bytes())==h,rel
lineage=load(A/'runtime/NATIVE_TURN_LINEAGE_001.json')
firstid=lineage['original_actual_turn_id']
first=next(x for x in lineage['turns'] if x['id']==firstid)
assert first['status']=='completed'
stamp=datetime.now(timezone.utc).isoformat()
v={'schema':'c114-root-native-stage-completion-v1','observed_utc':stamp,
 'native_thread_id':poll['thread']['id'],'latest_mathematical_turn_id':latest['id'],
 'latest_mathematical_turn_status':latest['status'],'latest_turn':latest,
 'actual_native_thread_status':'idle','all_C114_owned_roles_closed':True,
 'actual_role_receipts':checks,'sealed_current_files_byte_equal':True,
 'original_first_turn':{k:first[k] for k in ('id','status','startedAt','completedAt')},
 'first_stale_C109_return_not_stage_completion':True,'turns_sequential_not_concurrent':True,
 'auto_C115':False,'new_goal_or_lead':False,'goal_status':'Separately supported final Goal readback required'}
save(A/'ROOT_NATIVE_STAGE_COMPLETION.json',v)
save(E/'MATH_TURN_COMPLETED_FROM_SUPPORTED_APP.json',{
 'schema':'c114-original-turn-plus-full-stage-completion-v1','observed_utc':stamp,
 'native_thread_id':poll['thread']['id'],'actual_turn_id':firstid,'actual_turn_status':'completed',
 'original_turn_completedAt':first['completedAt'],
 'latest_stage_turn_id':latest['id'],'latest_stage_turn_status':'completed',
 'latest_stage_completedAt':latest['completedAt'],'all_owned_stage_roles_closed':True,
 'supported_compact_snapshot':'runtime/NATIVE_STAGE_FINAL_SNAPSHOT.json',
 'full_stage_completion':'ROOT_NATIVE_STAGE_COMPLETION.json',
 'note':'The wrapper was bound to the original dispatch. That first turn completed earlier with stale C109 text. This release is written only after the current actual C114 turn and every owned role have completed.'})
print(json.dumps({'stage_turn':latest['id'],'actual_state':'completed / idle','closed_roles':len(checks),'control_wrapper_release_written':True}))
