"""Bind only actual role dispatch and normal-close receipts; no model/service/Goal/Git calls."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
B=Path(__file__).resolve().parents[1]
P=B.parents[1]/'continuation_097/native/generation/results/c018_topology/T036'
load=lambda f:json.loads(f.read_bytes())
row=lambda f:{'path':str(f.relative_to(P)).replace('\\','/'),'bytes':len(f.read_bytes()),'sha256':hashlib.sha256(f.read_bytes()).hexdigest()}
start=load(B/'runtime/ACTUAL_ROLE_BINDINGS_001.json')
roles=[]
for r in start['actual_roles']:
 lane=r['role']
 f=P/f'runtime/{lane}_CLOSE_001.json'
 close=load(f)
 assert 'completed' in close['return']['previous_status']
 roles.append({**r,'state':'COMPLETED_BEFORE_NORMAL_CLOSE','normal_close':row(f)})
for lane in ('R1','R2'):
 f=P/f'runtime/{lane}_SPAWN_ARGS.json';ret=P/f'runtime/{lane}_SPAWN_RETURN.json'
 a=load(f);r=load(ret)
 assert a['model']=='gpt-6-astra' and a['reasoning_effort']=='ultra' and a['fork_context'] is False
 roles.append({'role':lane,'agent_id':r['return']['agent_id'],'nickname':r['return']['nickname'],'actual_request_model':a['model'],'actual_request_reasoning_effort':a['reasoning_effort'],'fork_context':a['fork_context'],'request':row(f),'return':row(ret),'state':'DISPATCHED_NO_COMPLETION_OBSERVED_BY_ROOT_YET','actual_backend_identity':'UNKNOWN','Fast':'UNKNOWN_NOT_CHANGED'})
out={'at':datetime.now(timezone.utc).isoformat(),'same_native_main':start['same_native_main'],'roles':roles,'roles_not_backend_request_count':True,'global_queues':'UNKNOWN_UNTOUCHED','new_top_level_main':False,'shared_configuration_changed':False}
f=B/'runtime/ACTUAL_ROLE_BINDINGS_002.json';assert not f.exists()
f.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'three_authors_completed_then_closed':True,'two_fresh_reviewers_dispatched':True,'actual_backend':'UNKNOWN','no_new_main':True}))

