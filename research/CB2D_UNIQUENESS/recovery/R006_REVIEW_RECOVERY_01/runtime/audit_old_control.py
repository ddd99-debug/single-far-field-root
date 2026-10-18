from pathlib import Path
import json,hashlib,datetime,subprocess
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3]
OLD=REPO/'research/CB2D_UNIQUENESS/rounds/R006'
OUTER=Path(r'C:\Users\dell\.codex\sessions\2026\10\16\rollout-2026-10-16T10-55-26-01a142a2-c65a-7932-8fcb-cc05c5f7674b.jsonl')
def put(name,obj):
 p=ROOT/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
baseline='f2dca3b52dd6849c7c80390443edceaec896e717'
paths=['runtime/RUN_CLOCK.json','runtime/ACTIVATION_BINDING.json','runtime/NATIVE_MAIN_DISPATCH.json','runtime/NATIVE_PROCESS_STOP.json','runtime/GOAL_BEFORE_LATE_PAUSE.json','runtime/GOAL_PAUSE_RESPONSE.json','runtime/GOAL_AFTER_PAUSE.json','runtime/GOAL_PAUSE_OBSERVED_TIME.json','runtime/FINAL_GOAL_OBSERVATION.json','runtime/STOP_EVIDENCE.json','runtime/FINAL_STOP_EVIDENCE.json','runtime/FINAL_STOP_EVIDENCE_002.json','runtime/run_native_resume.py','results/PROOF_INVENTORY.json','delivery/FINAL_STATUS.md']
manifest=[]
for rel in paths:
 src=OLD/rel;data=src.read_bytes();repo_rel=src.relative_to(REPO).as_posix()
 fixed=subprocess.check_output(['git','show',baseline+':'+repo_rel],cwd=REPO)
 assert fixed==data,repo_rel
 target=ROOT/'control/frozen_R006'/rel;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
 manifest.append({'path':repo_rel,'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data),'fixed_commit_equal':True})
put('control/BASELINE_CONTROL_MANIFEST.json',{'baseline':baseline,'files':manifest})
start='2026-10-17T04:00:00';end='2026-10-18T11:00:00';deadline='2026-10-17T10:07:39'
calls=[];outputs={};lifecycle=[];line_count=0;public_times=[];types={};parse_errors=[]
with OUTER.open('rb') as f:
 for lineno,raw in enumerate(f,1):
  line_count=lineno
  try:e=json.loads(raw)
  except ValueError:parse_errors.append(lineno);continue
  ts=e.get('timestamp','')
  if not start<=ts[:19]<=end:continue
  typ=e.get('type');types[typ]=types.get(typ,0)+1;p=e.get('payload',{})
  if typ=='response_item' and p.get('type') in ['function_call','custom_tool_call']:
   name=p.get('name','');body=p.get('arguments',p.get('input',''));cid=p.get('call_id')
   if not isinstance(body,str):body=json.dumps(body,ensure_ascii=False)
   public_times.append(ts)
   if any(s in name+' '+body for s in ['get_goal','update_goal','create_goal','thread/goal','NATIVE_PROCESS_STOP','GOAL_PAUSE']):
    calls.append({'line':lineno,'timestamp':ts,'name':name,'call_id':cid,'body':body,'contains_pause_request':'update_goal' in body and ('paused' in body or '\\"paused\\"' in body),'type':p.get('type')})
  elif typ=='response_item' and p.get('type') in ['function_call_output','custom_tool_call_output']:
   cid=p.get('call_id')
   if any(c['call_id']==cid for c in calls):outputs[cid]={'line':lineno,'timestamp':ts,'output':p.get('output')}
  elif typ=='event_msg' and p.get('type') in ['task_started','task_complete','task_complete_failed','turn_aborted','error']:
   lifecycle.append({'line':lineno,'timestamp':ts,'type':p.get('type'),'turn_id':p.get('turn_id'),'reason':p.get('reason'),'message':p.get('message')})
put('control/OUTER_PUBLIC_GOAL_CALLS.json',{'source':str(OUTER),'source_sha256_at_observation':hashlib.sha256(OUTER.read_bytes()).hexdigest(),'total_lines_scanned':line_count,'time_filter_utc':[start,end],'parse_error_lines':parse_errors,'calls':calls,'matched_outputs':outputs,'lifecycle':lifecycle,'record_type_counts':types,'last_public_tool_before_deadline':max([x for x in public_times if x[:19]<=deadline],default=None),'first_public_tool_after_deadline':min([x for x in public_times if x[:19]>deadline],default=None),'protected_payloads_decrypted':False,'reasoning_read':False})
print(json.dumps({'fixed_control_files':len(manifest),'goal_related_public_calls':len(calls),'matched_outputs':len(outputs),'lifecycle':lifecycle,'parse_errors':len(parse_errors)},ensure_ascii=True))
