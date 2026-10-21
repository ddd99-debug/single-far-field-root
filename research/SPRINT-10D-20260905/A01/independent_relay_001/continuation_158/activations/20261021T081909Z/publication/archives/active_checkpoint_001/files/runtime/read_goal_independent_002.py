from pathlib import Path
from datetime import datetime,timezone
import subprocess,threading,queue,json,time
A=Path(__file__).resolve().parents[1];K=json.loads((A/'RUN_CONTRACT.json').read_bytes());T=K['goal_id']
p=subprocess.Popen([r'C:/Users/dell/AppData/Local/OpenAI/Codex/bin/896a0166b774037a/codex.exe','app-server','--stdio'],cwd=A,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,encoding='utf8',creationflags=subprocess.CREATE_NO_WINDOW)
q=queue.Queue()
def reader():
 for l in p.stdout:q.put(l)
 q.put(None)
threading.Thread(target=reader,daemon=True).start();seq=0
records=[]
def rpc(m,x):
 global seq
 seq+=1;req={'id':seq,'method':m,'params':x};p.stdin.write(json.dumps(req)+'\n');p.stdin.flush();until=time.monotonic()+30
 while time.monotonic()<until:
  try:l=q.get(timeout=.2)
  except queue.Empty:continue
  if l is None:raise RuntimeError('EOF')
  v=json.loads(l)
  if v.get('id')==seq:
   records.append({'at':datetime.now(timezone.utc).isoformat(),'request':req,'response':v})
   if 'error'in v:raise RuntimeError('RPC error saved')
   return v['result']
 raise TimeoutError(m)
out={'activation_id':K['activation_id'],'model_calls':0,'goal_mutations':0,'thread_resumes':0}
try:
 rpc('initialize',{'clientInfo':{'name':'c158_independent_goal_readback','version':'1'},'capabilities':{'experimentalApi':True}})
 p.stdin.write('{"method":"initialized","params":{}}\n');p.stdin.flush()
 g=rpc('thread/goal/get',{'threadId':T})['goal'];assert g['status']=='active'and K['activation_id']in g['objective']
 out['goal_id']=T;out['goal_status']=g['status'];out['goal_readback']=g
 out['protected']={}
 for tid in K['old_goals_readonly']+[K['completed_C157_readonly']]:
  r=rpc('thread/goal/get',{'threadId':tid})['goal'];out['protected'][tid]=r['status']
finally:
 p.stdin.close();p.wait(timeout=20);out['rpc_evidence']=records;out['client_exit']={'at':datetime.now(timezone.utc).isoformat(),'pid':p.pid,'code':p.returncode}
 (A/'coordinator/GOAL_INDEPENDENT_READBACK_002.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({k:out.get(k)for k in ['goal_id','goal_status','protected','client_exit']}))

