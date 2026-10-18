"""Archive only visible native commands, returns, edits, messages and lifecycle."""
from pathlib import Path
import json,sys,hashlib,datetime,collections
ROOT=Path(__file__).resolve().parents[1]
role=sys.argv[1];out=ROOT/'runtime'/role
src=out/'events.jsonl';raw=src.read_bytes()
visible_items={'command_execution','mcp_tool_call','agent_message','file_change','web_search','todo_list'}
lifecycle={'thread.started','turn.started','turn.completed','turn.failed','error'}
kept=[];omitted=collections.Counter();partial=0
for line in raw.splitlines():
 try:e=json.loads(line)
 except ValueError:partial+=1;continue
 if e.get('type') in lifecycle or (e.get('type','').startswith('item.') and e.get('item',{}).get('type') in visible_items):kept.append(e)
 else:omitted[(e.get('type','UNKNOWN'),e.get('item',{}).get('type',''))]+=1
payload=('\n'.join(json.dumps(e,ensure_ascii=False,separators=(',',':')) for e in kept)+'\n').encode('utf-8')
(out/'PUBLIC_EVENTS.jsonl').write_bytes(payload)
receipt={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'role':role,'raw_file_local_only':str(src),'raw_sha256':hashlib.sha256(raw).hexdigest(),'public_bytes':len(payload),'public_sha256':hashlib.sha256(payload).hexdigest(),'kept_events':len(kept),'omitted_types':[{'type':k[0],'item_type':k[1],'count':v} for k,v in omitted.items()],'partial_json_lines':partial,'private_reasoning_exported':False}
(out/'PUBLIC_EXPORT_SCOPE.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(receipt,ensure_ascii=True))
