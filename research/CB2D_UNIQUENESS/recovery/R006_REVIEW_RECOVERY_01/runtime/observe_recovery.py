"""Public-interface and lifecycle observation only; no hidden reasoning."""
from pathlib import Path
import json,hashlib,datetime,sys
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';role=sys.argv[1] if len(sys.argv)>1 else 'main';out=R/role
events=[];messages=[];commands=[];ids=[]
for raw in (out/'events.jsonl').read_bytes().splitlines():
 try:e=json.loads(raw)
 except ValueError:continue
 typ=e.get('type')
 if typ=='thread.started':ids.append(e.get('thread_id'))
 if typ in ['thread.started','turn.started','turn.completed','turn.failed','error']:events.append(e)
 item=e.get('item',{})
 if typ=='item.completed' and item.get('type')=='agent_message':messages.append(item.get('text',''))
 if typ=='item.completed' and item.get('type')=='command_execution':commands.append({'id':item.get('id'),'command':item.get('command'),'exit_code':item.get('exit_code')})
 if typ=='item.completed' and item.get('type')=='mcp_tool_call':commands.append({'id':item.get('id'),'server':item.get('server'),'tool':item.get('tool'),'status':item.get('status')})
contexts=[]
for identity in set(ids):
 for p in Path(r'C:\Users\dell\.codex\sessions').rglob('*'+identity+'.jsonl'):
  with p.open('rb') as f:
   for raw in f:
    try:e=json.loads(raw)
    except ValueError:continue
    if e.get('type')=='turn_context' and e.get('timestamp','')>'2026-10-18T13:19':
     payload=e.get('payload',{});contexts.append({'timestamp':e.get('timestamp'),**{k:payload.get(k) for k in ['turn_id','cwd','model','effort','approval_policy','sandbox_policy','permission_profile']}})
receipt={'observed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'role':role,'thread_ids':list(set(ids)),'lifecycle':events,'actual_model_contexts':contexts,'public_commands':commands,'public_messages':messages,'provider_weights_attested':False}
dest=out/'PUBLIC_OBSERVATION.json';dest.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
brief=[dict(x,command=x.get('command','')[:250]) for x in commands[-3:]]
print(json.dumps({'role':role,'thread_ids':receipt['thread_ids'],'contexts':[{'id':c['turn_id'],'model':c['model'],'effort':c['effort']} for c in contexts],'lifecycle':events,'commands':len(commands),'last_commands':brief,'last_message':messages[-1:]},ensure_ascii=True))
