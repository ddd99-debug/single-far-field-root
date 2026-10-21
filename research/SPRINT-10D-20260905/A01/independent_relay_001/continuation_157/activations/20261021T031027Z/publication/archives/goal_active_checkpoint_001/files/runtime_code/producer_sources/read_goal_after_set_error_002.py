from pathlib import Path
from datetime import datetime,timezone
import json,subprocess,threading,queue,time
A=Path(r"G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_157/activations/20261021T031027Z");G=A/'runtime/goal_amendment'
p=subprocess.Popen([r'C:/Users/dell/AppData/Local/OpenAI/Codex/bin/896a0166b774037a/codex.exe','app-server','--stdio'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,encoding='utf8',cwd=A,creationflags=subprocess.CREATE_NO_WINDOW)
q=queue.Queue()
def r():
 for l in p.stdout:q.put(l)
 q.put(None)
threading.Thread(target=r,daemon=True).start()
def call(i,m,params):
 p.stdin.write(json.dumps({'id':i,'method':m,'params':params})+'\n');p.stdin.flush();end=time.monotonic()+30
 while time.monotonic()<end:
  try:l=q.get(timeout=.2)
  except queue.Empty:continue
  assert l is not None
  v=json.loads(l)
  if v.get('id')==i:return v
 raise TimeoutError(m)
try:
 call(1,'initialize',{'clientInfo':{'name':'c157_goal_error_readback','version':'1'},'capabilities':{'experimentalApi':True}})
 p.stdin.write('{"method":"initialized","params":{}}\n');p.stdin.flush()
 out=call(2,'thread/goal/get',{'threadId':'01a15c73-b2bc-7573-8dbe-d658bcae0b6c'})
 record={'at':datetime.now(timezone.utc).isoformat(),'goal_get_actual_return':out,'model_calls':0,'mutations':0}
 (G/'C157_AFTER_SET_ERROR_READBACK.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record))
finally:
 p.stdin.close();p.wait(timeout=20)
