"""Audit actual completed R007 native dispatches, without changing any control state."""
from publication import *

clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
def dt(s):return datetime.datetime.fromisoformat(s.replace('Z','+00:00'))
rows=[];events=[];tool_counts={}
for out in sorted((R/'dispatches').iterdir()):
 if not out.is_dir() or not (out/'DISPATCH.json').exists():continue
 load=lambda name:json.loads((out/name).read_text(encoding='utf-8'))
 dispatch=load('DISPATCH.json');manifest=load('PROMPT_MANIFEST.json')
 completion=load('COMPLETION.json');audit=load('VISIBLE_DISPATCH_AUDIT.json')
 observation=load('PUBLIC_OBSERVATION.json')
 raw=Path(manifest['file']).read_bytes();actual=(out/'ACTUAL_VISIBLE_PROMPT.md').read_bytes()
 assert raw==actual and hashlib.sha256(raw).hexdigest()==manifest['sha256']==dispatch['prompt_sha256']
 assert audit['exact_bytes_equal']
 assert dt(manifest['saved_before_dispatch_at_utc'])<=dt(dispatch['at_utc'])<dt(clock['hard_end_utc'])
 assert completion['exit_code']==0 and completion['final_exists']
 assert any(x['type']=='turn.completed' for x in observation['lifecycle'])
 assert not any(x['type'] in {'turn.failed','error'} for x in observation['lifecycle'])
 contexts=observation['actual_model_contexts'];assert contexts
 assert all(x['model']=='gpt-6-astra' and x['effort']=='ultra' for x in contexts)
 if dispatch['role']=='main':assert observation['thread_ids']==['01a142a8-a0ec-7a13-bc4a-d08725f2f8cf']
 stage_tools=[]
 for line in (out/'PUBLIC_EVENTS.jsonl').read_bytes().splitlines():
  ev=json.loads(line);it=ev.get('item',{})
  if ev.get('type')=='item.completed' and it.get('type')=='mcp_tool_call':
   name=it.get('server','')+'/'+it.get('tool','');stage_tools.append(name);tool_counts[name]=tool_counts.get(name,0)+1
 assert not any(name.rsplit('/',1)[-1] in {'verify_proof','generate_proof','run_one_cycle','spawn_agent','formalize_proof'} for name in stage_tools),('Unexpected whole-verifier or additional-model tool requires inspection',out.name,stage_tools)
 events.extend([(dt(dispatch['at_utc']),1,out.name),(dt(completion['at_utc']),-1,out.name)])
 rows.append({'stage':out.name,'role':dispatch['role'],'thread_ids':observation['thread_ids'],
  'saved_before_dispatch_at_utc':manifest['saved_before_dispatch_at_utc'],'dispatched_at_utc':dispatch['at_utc'],
  'completed_at_utc':completion['at_utc'],'prompt_sha256':manifest['sha256'],'actual_prompt_equal':True,
  'native_turn_completed':True,'local_exit_code':completion['exit_code'],'actual_mcp_tool_names':sorted(set(stage_tools)),
  'actual_model_effort':[{'turn_id':x['turn_id'],'model':x['model'],'effort':x['effort']} for x in contexts]})
active=set();peak=0
for stamp,change,stage in sorted(events):
 if change==1:active.add(stage)
 else:active.remove(stage)
 peak=max(peak,len(active))
assert peak<=4 and not active
target=D/'COMPLETED_RUN_AUDIT.json';assert not target.exists()
put(target,{'at_utc':now(),'activation_id':clock['activation_id'],'clock':clock,'dispatch_count':len(rows),
 'all_visible_prompts_saved_before_dispatch_and_exact':True,'all_native_turns_completed':True,
 'all_local_runner_exit_codes_zero':True,'max_overlapping_registered_runs':peak,
 'provider_weight_attestation':False,'provider_cancellation_receipt':'Not claimed; turns completed naturally.',
 'no_quota_target':True,'actual_mcp_tool_counts':tool_counts,'dispatches':rows})
print(json.dumps({'dispatches':len(rows),'max_overlap':peak,'all_completed':True}))
