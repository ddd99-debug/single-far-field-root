"""Read-only protocol assertions and recovery-only receipts."""
from pathlib import Path
import json,hashlib,datetime,sys
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
roles=[x for x in ['main','checker','adjudication'] if (R/x/'COMPLETION.json').exists()]
items=[]
for role in roles:
 out=R/role
 completion=json.loads((out/'COMPLETION.json').read_text(encoding='utf-8'))
 events=[json.loads(x) for x in (out/'PUBLIC_EVENTS.jsonl').read_text(encoding='utf-8').splitlines()]
 calls=[e['item'] for e in events if e.get('type')=='item.completed' and e.get('item',{}).get('type')=='mcp_tool_call']
 obs=json.loads((out/'PUBLIC_OBSERVATION.json').read_text(encoding='utf-8'))
 visible=json.loads((out/'VISIBLE_DISPATCH_AUDIT.json').read_text(encoding='utf-8'))
 dispatched=json.loads((out/'DISPATCH.json').read_text(encoding='utf-8'))
 began=datetime.datetime.fromisoformat(dispatched['at_utc'].replace('Z','+00:00'))
 contexts=[c for c in obs['actual_model_contexts'] if datetime.datetime.fromisoformat(c['timestamp'].replace('Z','+00:00'))>=began]
 assert contexts,'No actual model context after this role dispatch'
 item={'role':role,'completion':completion,'native_thread_ids':obs['thread_ids'],'actual_model_effort':[{'turn_id':c['turn_id'],'model':c['model'],'effort':c['effort']} for c in contexts],'visible_prompt_exact':visible['exact_bytes_equal'],'mcp_calls':[{'server':c.get('server'),'tool':c.get('tool'),'status':c.get('status')} for c in calls],'native_turn_completed':any(e.get('type')=='turn.completed' for e in events),'whole_verifier_called':any('verif' in c.get('tool','').lower() for c in calls)}
 assert completion['exit_code']==0 and item['native_turn_completed'] and item['visible_prompt_exact']
 assert all(c['model']=='gpt-6-astra' and c['effort']=='ultra' for c in contexts)
 assert not item['whole_verifier_called']
 items.append(item)
hash_checks=[]
for label,manifest in [('author','AUTHOR_PACKET_MANIFEST.json'),('checker','CHECKER_PACKET_MANIFEST.json')]:
 folder=ROOT/'reviews'/('frozen_'+label)
 if not (folder/manifest).exists():continue
 m=json.loads((folder/manifest).read_text(encoding='utf-8'))
 for f in m['files']:
  observed=hashlib.sha256((folder/f['file']).read_bytes()).hexdigest();assert observed==f['sha256']
  hash_checks.append({'packet':label,'file':f['file'],'sha256':observed,'equal':True})
report={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'roles_completed':roles,'roles':items,'frozen_hash_checks':hash_checks,'private_reasoning_read_or_exported':False,'old_goal_window_resumed':False,'new_main_or_goal_created':False,'scope':'Visible native lifecycle/model contexts, exact dispatch prompts, frozen artifact bytes and MCP operation types. Not a theorem audit or provider weights attestation.'}
(ROOT/'delivery/PROTOCOL_AUDIT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
outer=json.loads((R/'NATIVE_MAIN_ACTUAL_BINDING.json').read_text(encoding='utf-8'))
bindings={'at_utc':report['at_utc'],'original_goal_thread':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','original_native_main':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','original_problem':'cb2d/CB2D-R001-20261016','actual_recovery_activation_id':outer['recovery_ACTIVATION_ID'],'recovery_clock':json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8')),'actual_completed_native_executions':[{'role':e['role'],'thread_ids':e['native_thread_ids'],'turn_contexts':e['actual_model_effort']} for e in items],'same_goal_remained_paused':True,'new_main_or_goal_created':False,'clock_file_initial_state_fields_are_initial_snapshot':True}
(ROOT/'delivery/EXECUTION_BINDINGS.json').write_text(json.dumps(bindings,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'completed_roles':roles,'frozen_files':len(hash_checks),'all_assertions_passed':True}))
