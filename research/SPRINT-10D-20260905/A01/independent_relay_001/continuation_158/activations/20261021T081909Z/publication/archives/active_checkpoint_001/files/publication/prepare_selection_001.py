from pathlib import Path
import json,hashlib
A=Path(__file__).resolve().parents[1];P=A/'publication'
items=[]
def add(p,logical):
 if p.is_file():items.append({'source':p.relative_to(A).as_posix(),'logical':logical})
for root,logicalroot in [('inputs','inputs'),('prompts','prompts')]:
 for p in sorted((A/root).rglob('*')):
  if p.is_file():add(p,logicalroot+'/'+p.relative_to(A/root).as_posix())
for name in ['INPUT_READBACK.json','READONLY_RUNTIME.json','DEPENDENCY_MATERIALIZATION.json','EXECUTION_RUNTIME_REPAIR_002.json','GOAL_INDEPENDENT_READBACK_002.json','STACK_HEALTH_001.json','STARTUP_RECEIPT_001.md']:
 add(A/'coordinator'/name,'coordinator/'+name)
add(A/'RUN_CONTRACT.json','runtime/RUN_CONTRACT.json')
add(A/'runtime/ROLE_REGISTRY.json','runtime/ROLE_REGISTRY.json')
for name in ['native_controller_001.py','native_controller_002.py','prepare_runtime_repair_002.py','read_goal_independent_001.py','read_goal_independent_002.py']:
 add(A/'runtime'/name,'runtime/'+name)
for sub in ['controller001','controller002']:
 for name in ['PROCESS_START.json','EFFECTIVE_CAPABILITY_GATE.json','AUTHOR_THREAD_START.json','AUTHOR_THREAD_RESUME.json','ACTUAL_AUTHOR_START_REQUEST.json','ACTUAL_AUTHOR_START_RETURN.json','ACTUAL_AUTHOR_CONTINUE_REQUEST.json','ACTUAL_AUTHOR_CONTINUE_RETURN.json','GOAL_SET_REQUEST.json','GOAL_SET_RETURN.json','GOAL_READBACK.json','GOAL_BINDING.json','GOAL_BEFORE_RECONNECT.json','LIVE_STATUS.json','EXIT.json','OWNED_INTERRUPT_RETURN.json','COORDINATOR_STOP.json','CONTROLLER_FAILURE.json','LATEST_QUOTA.json']:
  add(A/'runtime'/sub/name,'runtime/'+sub+'/'+name)
add(P/'archive_c158_001.py','publication/archive_c158_001.py')
add(P/'prepare_selection_001.py','publication/prepare_selection_001.py')
sel={'mathematical_status':'CHECKPOINT_ACTIVE: C158 actual Goal and author running; no A158 acceptance yet','files':items}
(P/'PUBLISH_SELECTION.json').write_bytes((json.dumps(sel,ensure_ascii=False,indent=2)+'\n').encode())
print(json.dumps({'selected_public_files':len(items),'hidden_transcripts':False,'old_files_modified':False}))
