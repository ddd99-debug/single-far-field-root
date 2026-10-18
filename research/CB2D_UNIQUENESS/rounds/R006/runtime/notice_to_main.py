import asyncio,hashlib,json,sys
from datetime import datetime,timezone
from pathlib import Path
from fastmcp import Client
R=Path(__file__).resolve().parent
G=R/'native/generation'
source=Path(sys.argv[1]).resolve()
assert source.is_relative_to(R.parent/'input')
data=source.read_bytes()
record={'event_type':'R006_supervisor_visible_handoff','round':'CB2D-R006-20261016','target_RUN_ID':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','parent_goal_chat':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','pre_dispatch_at_utc':datetime.now(timezone.utc).isoformat(),'prompt_path':source.relative_to(R.parent).as_posix(),'prompt_sha256':hashlib.sha256(data).hexdigest(),'visible_message':data.decode('utf-8')}
with (R/'SUPERVISOR_DISPATCH_LEDGER.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(record,ensure_ascii=False)+'\n')
with (G/'runtime/SUPERVISOR_NOTICES.md').open('a',encoding='utf-8') as f:f.write('\n\n'+record['pre_dispatch_at_utc']+' / '+source.name+'\n\n'+record['visible_message'])
async def main():
    config={'mcpServers':{'reasoning_agent':{'command':r'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe','args':[str(G/'mcp/server.py')]}}}
    async with Client(config) as client:
        result=await client.call_tool('memory_append',{'problem_id':'cb2d/CB2D-R001-20261016','channel':'events','record':record})
        output={'content':[x.model_dump(mode='json') for x in result.content],'data':result.data,'is_error':result.is_error}
        (R/(source.stem+'_ACTUAL_RETURN.json')).write_text(json.dumps(output,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(json.dumps({'prompt':source.name,'sha256':record['prompt_sha256'],'is_error':result.is_error},ensure_ascii=False))
asyncio.run(main())
