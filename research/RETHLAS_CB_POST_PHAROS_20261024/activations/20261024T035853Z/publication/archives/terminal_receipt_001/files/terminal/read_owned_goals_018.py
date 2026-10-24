from pathlib import Path
from datetime import datetime, timezone
import subprocess, threading, queue, json, time, hashlib
A=Path(__file__).resolve().parents[1]
now=lambda:datetime.now(timezone.utc).isoformat()
ids=['01a16c1b-5621-7bf3-afe3-1b0ed48bdd8a', '01a16c1b-9141-7b72-930d-243a87ec5c54', '01a16c20-f12f-7da1-ad15-22a56596354d', '01a16c23-c4ed-7380-9479-41229dfd107e']
exe='C:/Users/dell/AppData/Local/OpenAI/Codex/bin/6257d9e8f63c0f2b/codex.exe'
p=subprocess.Popen([exe,'app-server','--stdio'],cwd=A,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,encoding='utf8',creationflags=subprocess.CREATE_NO_WINDOW)
q=queue.Queue(); seq=0
def reader():
 for line in p.stdout:q.put(line)
 q.put(None)
threading.Thread(target=reader,daemon=True).start()
out={'at':now(),'activation_id':'RETHLAS_CB_POST_PHAROS_20261024_20261024T035853Z','model_calls':0,'goal_mutations':0,'thread_resumes':0,'observations':[]}
def rpc(method,params):
 global seq
 seq+=1;req={'id':seq,'method':method,'params':params};p.stdin.write(json.dumps(req)+'\n');p.stdin.flush(); end=time.monotonic()+30
 while time.monotonic()<end:
  try:line=q.get(timeout=.2)
  except queue.Empty:continue
  if line is None:raise RuntimeError('app-server EOF')
  v=json.loads(line)
  if v.get('id')==seq:return req,v
 raise TimeoutError(method)
try:
 req,v=rpc('initialize',{'clientInfo':{'name':'post_pharos_readonly_closeout','version':'1'},'capabilities':{'experimentalApi':True}})
 if 'error' in v:raise RuntimeError(str(v['error']))
 p.stdin.write('{"method":"initialized","params":{}}\n');p.stdin.flush()
 for tid in ids:
  try:
   req,v=rpc('thread/goal/get',{'threadId':tid});g=v.get('result',{}).get('goal')
   o={'at':now(),'request':req,'response_id':v.get('id'),'response_sha256':hashlib.sha256(json.dumps(v,sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'goal_status':('NO_GOAL' if 'result' in v and g is None else 'UNKNOWN'),'returned_goal_id':None}
   if g is not None:o.update({'goal_status':g.get('status','UNKNOWN'),'returned_goal_id':g.get('threadId',tid),'goal_response_fields':list(g)})
   if 'error' in v:o['error']=v['error']
   out['observations'].append(o)
  except Exception as e:out['observations'].append({'at':now(),'threadId':tid,'goal_status':'UNKNOWN','error':repr(e)})
except Exception as e:out['client_error']=repr(e)
finally:
 try:p.stdin.close();p.wait(timeout=20)
 except Exception as e:out['close_error']=repr(e)
 out['client_exit']={'at':now(),'pid':p.pid,'code':p.poll()}
 (A/'runtime/OWNED_GOALS_READONLY.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 print(json.dumps(out,ensure_ascii=False))
