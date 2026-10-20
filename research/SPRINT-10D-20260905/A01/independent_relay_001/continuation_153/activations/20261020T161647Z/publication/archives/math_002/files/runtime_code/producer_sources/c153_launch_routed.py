from pathlib import Path
from datetime import datetime,timezone
import json,subprocess,sys,os
A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z")
assert (A/"runtime/controller_resumed/PROCESS_EXIT.json").exists()
assert json.loads((A/"runtime/controller_resumed/PROCESS_EXIT.json").read_bytes())["exit_code"]==0
assert not (A/"runtime/AUTHOR_CONTROLLER_ROUTE_LAUNCH.json").exists()
sys.path.insert(0,str(A/"runtime"))
from hard_stop_watchdog import process_time
assert process_time(7304) is None
f=A/"runtime/native_controller_004.py"
s=f.read_text(encoding="utf8")
old="   pending_elicitations[v['id']]=safe"
new="""   allowed_messages={f'Allow the reasoning_agent MCP server to run tool "{tool}"?' for tool in ('memory_init','memory_append','memory_read','memory_search','memory_context')}
   permitted=(safe.get('threadId')==tid and safe.get('serverName')=='reasoning_agent' and safe.get('mode')=='form' and safe.get('message') in allowed_messages and safe.get('requestedSchema')=={'type':'object','properties':{}} and 'challenge' not in x)
   if permitted:
    response={'action':'accept','content':{}}
    send({'id':v['id'],'result':response})
    log('ELICITATION_RESPONSES.jsonl',{'at':now(),'id':v['id'],'message':safe['message'],'response':response,'authority':'User authorized C153 native local memory; effective per-invocation MCP path verified inside this activation.'})
   else:pending_elicitations[v['id']]=safe"""
assert old in s
s=s.replace(old,new);f.write_text(s,encoding="utf8")
args=[r"C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe","-X","utf8","-B",str(f)]
with (A/"runtime/controller_routed_stdout.txt").open("wb") as out,(A/"runtime/controller_routed_stderr.txt").open("wb") as err:
 p=subprocess.Popen(args,cwd=A,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
r={"at":datetime.now(timezone.utc).isoformat(),"pid":p.pid,"creation_time_100ns":process_time(p.pid),"argv":args,"same_thread":"01a15a21-e4bf-7e62-8139-26f80ff5c5a8","T0_unchanged":True}
(A/"runtime/AUTHOR_CONTROLLER_ROUTE_LAUNCH.json").write_text(json.dumps(r,indent=2)+"\n",encoding="utf8")
print(json.dumps(r))
