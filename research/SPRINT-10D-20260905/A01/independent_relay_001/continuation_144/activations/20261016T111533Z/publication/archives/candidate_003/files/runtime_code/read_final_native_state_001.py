from pathlib import Path
from datetime import datetime,timezone
import subprocess,threading,queue,json,time,hashlib
A=Path(__file__).resolve().parents[1];K=json.loads((A/'RUN_CONTRACT.json').read_bytes());C=A/'runtime/controller'
now=lambda:datetime.now(timezone.utc).isoformat()
def save(n,v):
 p=C/n
 assert not p.exists(), 'Do not overwrite final state evidence'
 p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
cmd=['C:/Users/dell/AppData/Local/OpenAI/Codex/bin/e78bad9887fa50cf/codex.exe','app-server','--stdio']
p=subprocess.Popen(cmd,cwd=K['native_workspace'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,encoding='utf8',creationflags=subprocess.CREATE_NO_WINDOW)
q=queue.Queue();seq=0;methods=[]
def read():
 for line in p.stdout:q.put(line)
 q.put(None)
threading.Thread(target=read,daemon=True).start()
def send(v):p.stdin.write(json.dumps(v)+'\n');p.stdin.flush()
def rpc(method,params):
 global seq
 assert method in ('initialize','thread/goal/get','thread/read')
 seq+=1;key=seq;methods.append(method);send({'id':key,'method':method,'params':params});end=time.monotonic()+45
 while time.monotonic()<end:
  try:line=q.get(timeout=.2)
  except queue.Empty:continue
  if line is None:raise RuntimeError('Readonly app-server EOF')
  v=json.loads(line)
  if v.get('id')==key and ('result'in v or 'error'in v):
   if 'error'in v:raise RuntimeError('Readonly RPC error '+method)
   return v['result']
  if 'id'in v and 'method'in v:send({'id':v['id'],'error':{'code':-32601,'message':'Read-only metadata inspection; no client actions authorized'}})
 raise RuntimeError('Readonly RPC timeout '+method)
try:
 rpc('initialize',{'clientInfo':{'name':'c144_final_readonly_state','version':'1.0'},'capabilities':{'experimentalApi':True}});send({'method':'initialized','params':{}})
 old=rpc('thread/goal/get',{'threadId':K['old_topology_goal']});g=old.get('goal',{})
 safe={'at':now(),'thread_id':K['old_topology_goal'],**{k:g.get(k) for k in ('status','createdAt','updatedAt','tokensUsed')},'objective_sha256':hashlib.sha256(g.get('objective','').encode()).hexdigest(),'full_objective_exported':False,'mutation_performed':False}
 save('OLD_GOAL_AFTER_METADATA.json',safe)
 tid=json.loads((C/'ACTUAL_THREAD_START_PUBLIC.json').read_bytes())['thread']['id']
 t=rpc('thread/read',{'threadId':tid,'includeTurns':False}).get('thread',{})
 save('CURRENT_THREAD_FINAL_METADATA.json',{'at':now(),**{k:t.get(k) for k in ('id','status','cwd')},'includeTurns':False,'model_request_started':False})
 save('READONLY_FINAL_BINDING.json',{'at':now(),'methods':methods,'old_goal_status':g.get('status'),'old_goal_thread':K['old_topology_goal'],'author_thread':tid,'author_status':t.get('status'),'model_calls':0,'goal_mutations':0,'transcript_exported':False})
 print(json.dumps({'old_goal':K['old_topology_goal'],'status':g.get('status'),'author':tid,'author_status':t.get('status'),'model_calls':0}))
finally:
 p.stdin.close()
 try:p.wait(timeout=15)
 except subprocess.TimeoutExpired:p.terminate();p.wait(timeout=10)
 save('READONLY_HELPER_PROCESS_EXIT.json',{'at':now(),'pid':p.pid,'exit_code':p.returncode,'only_own_ephemeral_readonly_process':True,'model_calls':0})
