"""Public native lifecycle/context/prompt observation. Hidden reasoning never exported."""
from pathlib import Path
import json,hashlib,datetime,sys,collections
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def put(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for out in sorted((R/'dispatches').iterdir()):
 if len(sys.argv)>1 and out.name not in sys.argv[1:]:continue
 if not (out/'events.jsonl').exists():continue
 dispatch=json.loads((out/'DISPATCH.json').read_text(encoding='utf-8'));start=dispatch['at_utc'];raw=(out/'events.jsonl').read_bytes()
 end=json.loads((out/'COMPLETION.json').read_text(encoding='utf-8'))['at_utc'] if (out/'COMPLETION.json').exists() else (json.loads((out/'INTERRUPTION.json').read_text(encoding='utf-8'))['at_utc'] if (out/'INTERRUPTION.json').exists() else None)
 kept=[];ids=[];life=[];messages=[];commands=[];omitted=collections.Counter();partial=0
 for line in raw.splitlines():
  try:e=json.loads(line)
  except ValueError:partial+=1;continue
  typ=e.get('type');it=e.get('item',{});kind=it.get('type')
  if typ=='thread.started':ids.append(e.get('thread_id'))
  if typ in {'thread.started','turn.started','turn.completed','turn.failed','error'}:life.append(e);kept.append(e)
  elif typ.startswith('item.') and kind in {'command_execution','mcp_tool_call','agent_message','file_change','web_search','todo_list'}:kept.append(e)
  else:omitted[(typ,kind)]+=1
  if typ=='item.completed' and kind=='agent_message':messages.append(it.get('text',''))
  if typ=='item.completed' and kind=='command_execution':commands.append({'id':it.get('id'),'command':it.get('command','')[:300],'exit_code':it.get('exit_code')})
 contexts=[];hits=[];prepared=Path(json.loads((out/'PROMPT_MANIFEST.json').read_text(encoding='utf-8'))['file']).read_bytes()
 for identity in set(ids):
  for f in Path(r'C:\Users\dell\.codex\sessions').rglob('*'+identity+'.jsonl'):
   for number,line in enumerate(f.open('rb'),1):
    try:e=json.loads(line)
    except ValueError:continue
    stamp=e.get('timestamp','')
    if stamp<start[:19] or (end and stamp>end):continue
    q=e.get('payload',{})
    if e.get('type')=='turn_context' and q.get('cwd')==str(ROOT/'native'/('generation' if dispatch['role']=='main' else dispatch['role'])):
     contexts.append({'timestamp':e.get('timestamp'),**{k:q.get(k) for k in ['turn_id','cwd','model','effort','approval_policy','sandbox_policy','permission_profile']}})
    if e.get('type')=='response_item' and q.get('type')=='message' and q.get('role')=='user':
     text=''.join(c.get('text','') for c in q.get('content',[]) if c.get('type') in {'input_text','text'})
     if text.startswith(prepared.decode().splitlines()[0]):hits.append({'source_file':str(f),'line':number,'at_utc':e.get('timestamp'),'text':text})
 if hits:
  exact=[h for h in hits if h['text'].encode()==prepared];hit=(exact or hits)[0];actual=hit.pop('text').encode();(out/'ACTUAL_VISIBLE_PROMPT.md').write_bytes(actual)
  put(out/'VISIBLE_DISPATCH_AUDIT.json',{'at_utc':now(),'prepared_sha256':hashlib.sha256(prepared).hexdigest(),'actual_sha256':hashlib.sha256(actual).hexdigest(),'exact_bytes_equal':actual==prepared,'source':hit,'matching_public_records':len(hits),'hidden_payloads_read':False})
 payload=('\n'.join(json.dumps(e,ensure_ascii=False,separators=(',',':')) for e in kept)+'\n').encode();(out/'PUBLIC_EVENTS.jsonl').write_bytes(payload)
 put(out/'PUBLIC_EXPORT_SCOPE.json',{'at_utc':now(),'raw_local_only_sha256':hashlib.sha256(raw).hexdigest(),'public_sha256':hashlib.sha256(payload).hexdigest(),'kept_events':len(kept),'omitted_types':[{'type':k[0],'item_type':k[1],'count':v} for k,v in omitted.items()],'partial_lines':partial,'private_reasoning_exported':False})
 put(out/'PUBLIC_OBSERVATION.json',{'observed_at_utc':now(),'thread_ids':list(set(ids)),'lifecycle':life,'actual_model_contexts':contexts,'public_messages':messages,'public_commands':commands,'provider_weights_attested':False})
 print(json.dumps({'stage':out.name,'thread_ids':list(set(ids)),'contexts':[{'turn_id':c['turn_id'],'model':c['model'],'effort':c['effort']} for c in contexts],'lifecycle':life,'command_count':len(commands),'last_command':commands[-1:],'last_message':[s[:1600] for s in messages[-1:]],'prompt_exact':bool(hits and (exact or hits)[0].get('text','').encode()==prepared) if False else ((out/'VISIBLE_DISPATCH_AUDIT.json').exists() and json.loads((out/'VISIBLE_DISPATCH_AUDIT.json').read_text())['exact_bytes_equal'])},ensure_ascii=True))
