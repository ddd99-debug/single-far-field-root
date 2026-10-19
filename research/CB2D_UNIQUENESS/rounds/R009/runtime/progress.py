from pathlib import Path
import json,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
for out in sorted((R/'dispatches').iterdir()):
 p=out/'events.jsonl'
 if not p.exists():continue
 messages=[];life=[];calls=0;ids=[]
 for line in p.read_bytes().splitlines():
  try:e=json.loads(line)
  except ValueError:continue
  typ=e.get('type');it=e.get('item',{})
  if typ in {'thread.started','turn.started','turn.completed','turn.failed','error'}:life.append(e)
  if typ=='item.completed' and it.get('type')=='agent_message':messages.append(it.get('text',''))
  if typ=='item.completed' and it.get('type') in {'command_execution','mcp_tool_call'}:calls+=1
 old=out/'LAST_PROGRESS.json';prior=json.loads(old.read_text(encoding='utf-8')) if old.exists() else {}
 state={'calls':calls,'messages':len(messages),'lifecycle':len(life),'completed':(out/'COMPLETION.json').exists()}
 if state!=prior:
  print(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stage':out.name,**state,'last_lifecycle':life[-1:],'last_message':messages[-1:]},ensure_ascii=True));old.write_text(json.dumps(state),encoding='utf-8')
