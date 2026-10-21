"""Read-only C157 Goal, author lifecycle and quota evidence; zero model calls."""
from pathlib import Path
from datetime import datetime,timezone
import json,subprocess,threading,queue,time,hashlib
A=Path(__file__).resolve().parents[2]
P=A/'coordinator'
name='NATIVE_READONLY_STATE_022.json'
assert not (P/name).exists()
exe=r'C:/Users/dell/AppData/Local/OpenAI/Codex/bin/896a0166b774037a/codex.exe'
p=subprocess.Popen([exe,'app-server','--stdio'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,encoding='utf8',cwd=A,creationflags=subprocess.CREATE_NO_WINDOW)
q=queue.Queue()
def read():
 for line in p.stdout:q.put(line)
 q.put(None)
threading.Thread(target=read,daemon=True).start()
def rpc(i,m,params):
 p.stdin.write(json.dumps({'id':i,'method':m,'params':params})+'\n');p.stdin.flush()
 end=time.monotonic()+30
 while time.monotonic()<end:
  try:line=q.get(timeout=.2)
  except queue.Empty:continue
  assert line is not None
  v=json.loads(line)
  if v.get('id')==i:
   if 'error' in v:raise RuntimeError(json.dumps(v))
   return v
 raise TimeoutError(m)
record={'at':datetime.now(timezone.utc).isoformat(),'activation_id':'C157_20261021T031027Z','model_calls':0,'mutations':0,'thread_resumed':False}
try:
 rpc(1,'initialize',{'clientInfo':{'name':'c157_readonly_settlement','version':'1'},'capabilities':{'experimentalApi':True}})
 p.stdin.write('{"method":"initialized","params":{}}\n');p.stdin.flush()
 tid='01a15c73-b2bc-7573-8dbe-d658bcae0b6c'
 record['goal_request']={'method':'thread/goal/get','params':{'threadId':tid}}
 record['goal_actual_return']=rpc(2,'thread/goal/get',{'threadId':tid})
 tr=rpc(3,'thread/read',{'threadId':tid,'includeTurns':False})['result']['thread']
 record['author_thread_metadata']={k:tr.get(k) for k in ('id','status','cwd','updatedAt')}
 record['author_source']='actual thread/read with includeTurns=false; not provider cancellation attestation'
 quota=rpc(4,'account/rateLimits/read',{})['result']
 lim=(quota.get('rateLimitsByLimitId') or {}).get('codex') or quota.get('rateLimits')
 w=lim.get('primary') if lim else None
 record['quota']={'window':w,'remaining_percent':max(0,100-w['usedPercent']) if w and w.get('usedPercent') is not None else None,'ordinaryUsageAllowed':quota.get('ordinaryUsageAllowed')}
 old=rpc(5,'thread/goal/get',{'threadId':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'})['result']['goal']
 record['protected_topology_goal_readonly']={k:old.get(k) for k in ('threadId','status')}
finally:
 p.stdin.close();p.wait(timeout=20)
 record['client_exit']={'pid':p.pid,'exit_code':p.returncode,'at':datetime.now(timezone.utc).isoformat()}
 (P/name).write_bytes((json.dumps(record,ensure_ascii=False,indent=2)+'\n').encode())
print(json.dumps({'goal_status':record.get('goal_actual_return',{}).get('result',{}).get('goal',{}).get('status'),'author_thread_metadata':record.get('author_thread_metadata'),'quota':record.get('quota'),'client_exit':record['client_exit']}))

