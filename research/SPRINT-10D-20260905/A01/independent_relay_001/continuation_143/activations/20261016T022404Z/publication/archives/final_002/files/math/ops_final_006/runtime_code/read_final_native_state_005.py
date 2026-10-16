from pathlib import Path
from datetime import datetime,timezone
import subprocess,threading,queue,json,time,hashlib
A=Path(__file__).resolve().parents[1]; K=json.loads((A/'RUN_CONTRACT.json').read_bytes())
C=A/'runtime/controller_recovery_probe_final_005'; C.mkdir(exist_ok=False)
now=lambda:datetime.now(timezone.utc).isoformat()
def save(n,v): (C/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf8')
cmd=['C:/Users/dell/AppData/Local/OpenAI/Codex/bin/9614f1d9b40d9c4f/codex.exe','app-server','--stdio']
p=subprocess.Popen(cmd,cwd=K['native_workspace'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,encoding='utf8')
save('PROCESS_START.json',{'at':now(),'pid':p.pid,'model_dispatch':False})
q=queue.Queue(); seq=0
def rd():
 for line in p.stdout:q.put(line)
 q.put(None)
threading.Thread(target=rd,daemon=True).start()
def send(v):p.stdin.write(json.dumps(v)+'\n');p.stdin.flush()
def rpc(method,params):
 global seq
 seq+=1;key=seq;send({'id':key,'method':method,'params':params});end=time.monotonic()+60
 while time.monotonic()<end:
  try:line=q.get(timeout=.25)
  except queue.Empty:continue
  if line is None:raise RuntimeError('app-server EOF')
  v=json.loads(line)
  if v.get('id')==key:
   if 'error'in v:raise RuntimeError(str(v['error']))
   if 'result'in v:return v['result']
  if 'id'in v and 'method'in v:send({'id':v['id'],'error':{'code':-32601,'message':'Readonly probe: no actions supported'}})
 raise TimeoutError(method)
try:
 rpc('initialize',{'clientInfo':{'name':'rethlas_c143_final_readonly','version':'1.0'},'capabilities':{'experimentalApi':True}});send({'method':'initialized','params':{}})
 tid='01a14290-ab93-7aa1-bce9-c3f8bd9f5060'
 tr=rpc('thread/read',{'threadId':tid,'includeTurns':True});t=tr.get('thread',{});turns=t.get('turns',[])
 v={'at':now(),'thread_id':t.get('id'),'cwd':t.get('cwd'),'status':t.get('status'),'turn_count':len(turns),'last_turns':[{k:z.get(k) for k in ('id','status','error')}for z in turns[-3:]],'model_dispatch':False}
 save('AUTHOR_READONLY_STATUS.json',v);print(json.dumps(v),flush=True)
 r=rpc('account/rateLimits/read',{});lim=(r.get('rateLimitsByLimitId')or{}).get('codex')or r['rateLimits'];w=lim.get('primary')
 assert w and w.get('windowDurationMins')==10080
 v={'at':now(),'remaining_percent':100-w['usedPercent'],'resets_at':w.get('resetsAt'),'ordinary_usage_allowed':r.get('ordinaryUsageAllowed'),'window_duration_mins':w.get('windowDurationMins'),'no_reset_or_purchase':True}
 save('QUOTA_READONLY.json',v);print(json.dumps(v),flush=True)
 old=rpc('thread/goal/get',{'threadId':K['old_topology_goal']});g=old.get('goal',{})
 v={'at':now(),'thread_id':K['old_topology_goal'],**{k:g.get(k) for k in ('status','createdAt','updatedAt','tokensUsed')},'objective_sha256':hashlib.sha256(g.get('objective','').encode()).hexdigest()}
 save('OLD_GOAL_READONLY.json',v);print(json.dumps(v),flush=True)
finally:
 p.stdin.close()
 try:p.wait(timeout=20);save('PROCESS_EXIT.json',{'at':now(),'pid':p.pid,'exit_code':p.returncode,'model_dispatch':False})
 except subprocess.TimeoutExpired:save('PROCESS_REMAINS.json',{'at':now(),'pid':p.pid,'state':'UNKNOWN','model_dispatch':False})

