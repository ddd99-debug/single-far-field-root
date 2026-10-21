from pathlib import Path
from datetime import datetime,timezone
import json,subprocess,threading,queue,time,hashlib,os,ctypes
A=Path(r"G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_157/activations/20261021T031027Z");G=A/'runtime/goal_amendment';G.mkdir(exist_ok=True)
K=json.loads((A/'RUN_CONTRACT.json').read_bytes());T=K['author_thread']
assert T=='01a15c73-b2bc-7573-8dbe-d658bcae0b6c' and K['run_id']=='C157_20261021T031027Z'
assert json.loads((A/'runtime/ROLE_REGISTRY.json').read_bytes())['roles'][0]['thread_id']==T
exe=r"C:/Users/dell/AppData/Local/OpenAI/Codex/bin/896a0166b774037a/codex.exe"
cmd=[exe,'app-server','--stdio','--disable','multi_agent','--disable','multi_agent_v2','-c','agents.enabled=false']
now=lambda:datetime.now(timezone.utc).isoformat()
def save(n,x):
 (G/n).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p=subprocess.Popen(cmd,cwd=A,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,encoding='utf8',creationflags=subprocess.CREATE_NO_WINDOW)
q=queue.Queue()
def reader():
 for l in p.stdout:q.put(l)
 q.put(None)
threading.Thread(target=reader,daemon=True).start();seq=0
save('GOAL_CLIENT_START.json',{'at':now(),'pid':p.pid,'commands':['initialize','thread/goal/get','thread/goal/set'],'thread_resume':False,'turn_start':False,'model_calls_requested':0,'activation_id':K['run_id']})
def rpc(method,params,label):
 global seq
 seq+=1;req={'id':seq,'method':method,'params':params}
 if method=='thread/goal/set':assert params['threadId']==T and params['origin']=='user'
 save(label+'_REQUEST.json',{'at':now(),**req});p.stdin.write(json.dumps(req,ensure_ascii=False)+'\n');p.stdin.flush()
 end=time.monotonic()+45
 while time.monotonic()<end:
  try:l=q.get(timeout=.2)
  except queue.Empty:continue
  if l is None:raise RuntimeError('Goal client EOF')
  r=json.loads(l)
  if r.get('id')==seq:
   save(label+'_RETURN.json',{'at':now(),**r})
   if 'error' in r:raise RuntimeError('Goal API error; preserved exact return')
   return r['result']
 raise TimeoutError('Goal RPC timed out; unknown mutation outcome requires readback')
try:
 rpc('initialize',{'clientInfo':{'name':'c157_owned_goal_binding','version':'1'},'capabilities':{'experimentalApi':True}},'INITIALIZE')
 p.stdin.write('{"method":"initialized","params":{}}\n');p.stdin.flush()
 before=rpc('thread/goal/get',{'threadId':T},'C157_BEFORE')
 prior=before.get('goal')
 if prior:
  assert K['run_id'] in prior.get('objective',''),'Existing goal ownership does not match C157'
 objective="""C157 A157 only, activation C157_20261021T031027Z, author thread 01a15c73-b2bc-7573-8dbe-d658bcae0b6c. Original root coordinator is the sole dispatcher; reuse the current native author and existing serial certificate pipeline, never duplicate it.
Prove for K={sum_j(x_j^4+x_j^2)<1}, d=e1, original coefficient-one exp(i k x1), every rho in[19/25,77/100], k in[16,65/4], that R=U_(rho K)|partial K is nonzero with an explicit rigorous positive physical observation margin. Pay all exact geometry, full continuous residual and infinite complements, parameter variation and radiation.
Done only after complete A157 strict certificate/proof, frozen full dependencies and actual independent nonauthor native acceptance, private mathematics and separate receipt commits with all new paths exact raw-byte readback, owned research/computation/verification settled, native in-flight zero and true Goal completion readback.
Latest authority bacb482f252ff18eca4e468414f1781671df81d4 GOAL_DRIVEN_20261021: no fixed total research deadline, no hourly forced stop/switch, no fixed repair-count cap. T0 2026-10-21T03:10:27.046261+00:00 is provenance only. Checkpoints and subbox results are not completion; repair concrete defects and continue meaningful scoped work. Actual resource, permission and ownership boundaries remain.
All activity including root/descendants<=3 model roles; native<=1. No old Goal, Pharos or C158; protect main, PR91, control, C064, old archives and other projects. General homothetic family, T_QN and CB are not completed by A157.
Current physical certificate work and all exact bytes are at """+str(A)+""". Consult runtime/ROLE_REGISTRY.json and the current serial logs before any dispatch. A new Goal is NOT permission to start duplicate authors, rerun fits, or bypass approvals."""
 request={'threadId':T,'objective':objective,'status':'active','origin':'user'}
 returned=rpc('thread/goal/set',request,'C157_SET')
 back=rpc('thread/goal/get',{'threadId':T},'C157_READBACK')
 assert returned['goal']==back['goal'] and back['goal']['threadId']==T and back['goal']['status']=='active'
 assert back['goal']['objective']==objective
 record={'at':now(),'activation_id':K['run_id'],'goal_id':T,'goal_id_semantics':'Native ThreadGoal is keyed by threadId; API exposes no separate goal UUID','native_status':back['goal']['status'],'created_or_reused':'created' if prior is None else 'updated_existing_owned_goal','native_created_at':back['goal']['createdAt'],'native_token_budget':back['goal'].get('tokenBudget'),'native_deadline_field':'NOT_IN_SCHEMA; project deadline removed in local controls separately','native_goal_readback_equal':True,'old_goal_mutations':0,'thread_resumes':0,'turn_starts':0,'model_calls_requested':0,'amendment_commit':'bacb482f252ff18eca4e468414f1781671df81d4','request_sha256':hashlib.sha256((G/'C157_SET_REQUEST.json').read_bytes()).hexdigest(),'readback_sha256':hashlib.sha256((G/'C157_READBACK_RETURN.json').read_bytes()).hexdigest()}
 save('GOAL_BINDING.json',record);print(json.dumps(record))
except Exception as e:
 save('GOAL_BINDING_FAILURE.json',{'at':now(),'error':repr(e),'no_goal_success_claim':True});raise
finally:
 p.stdin.close()
 try:p.wait(timeout=20);save('GOAL_CLIENT_EXIT.json',{'at':now(),'pid':p.pid,'exit_code':p.returncode,'model_calls_requested':0})
 except subprocess.TimeoutExpired:save('GOAL_CLIENT_EXIT.json',{'at':now(),'pid':p.pid,'status':'UNKNOWN; not terminated','model_calls_requested':0})
