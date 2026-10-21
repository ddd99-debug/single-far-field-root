"""C158 sole native author/Goal writer. No fixed deadline and no permission changes."""
from pathlib import Path
from datetime import datetime,timezone
import subprocess,threading,queue,json,time,hashlib,os,ctypes
from ctypes import wintypes
A=Path(__file__).resolve().parents[1];K=json.loads((A/'RUN_CONTRACT.json').read_bytes());G=Path(K['native_workspace']);C=A/'runtime/controller001';C.mkdir(exist_ok=False)
now=lambda:datetime.now(timezone.utc).isoformat()
def save(n,v):
 p=C/n;t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(t,p)
def record(n,v):
 with (C/n).open('a',encoding='utf8')as f:f.write(json.dumps(v,ensure_ascii=False)+'\n')
def atomic(p,v):
 t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(t,p)
class Basic(ctypes.Structure):
 _fields_=[('PerProcessUserTimeLimit',ctypes.c_int64),('PerJobUserTimeLimit',ctypes.c_int64),('LimitFlags',wintypes.DWORD),('MinimumWorkingSetSize',ctypes.c_size_t),('MaximumWorkingSetSize',ctypes.c_size_t),('ActiveProcessLimit',wintypes.DWORD),('Affinity',ctypes.c_size_t),('PriorityClass',wintypes.DWORD),('SchedulingClass',wintypes.DWORD)]
class IO(ctypes.Structure):
 _fields_=[(n,ctypes.c_uint64)for n in ['ReadOperationCount','WriteOperationCount','OtherOperationCount','ReadTransferCount','WriteTransferCount','OtherTransferCount']]
class Extended(ctypes.Structure):
 _fields_=[('BasicLimitInformation',Basic),('IoInfo',IO),('ProcessMemoryLimit',ctypes.c_size_t),('JobMemoryLimit',ctypes.c_size_t),('PeakProcessMemoryUsed',ctypes.c_size_t),('PeakJobMemoryUsed',ctypes.c_size_t)]
kr=ctypes.WinDLL('kernel32',use_last_error=True)
kr.CreateJobObjectW.argtypes=[ctypes.c_void_p,wintypes.LPCWSTR];kr.CreateJobObjectW.restype=wintypes.HANDLE
kr.SetInformationJobObject.argtypes=[wintypes.HANDLE,ctypes.c_int,ctypes.c_void_p,wintypes.DWORD]
kr.AssignProcessToJobObject.argtypes=[wintypes.HANDLE,wintypes.HANDLE]
kr.GetCurrentProcess.restype=wintypes.HANDLE;kr.OpenProcess.argtypes=[wintypes.DWORD,wintypes.BOOL,wintypes.DWORD];kr.OpenProcess.restype=wintypes.HANDLE
kr.CloseHandle.argtypes=[wintypes.HANDLE]
def creation(pid):
 h=kr.OpenProcess(0x1000,False,pid)
 if not h:return None
 try:
  a,b,c,d=[wintypes.FILETIME()for _ in range(4)]
  if not kr.GetProcessTimes(h,ctypes.byref(a),ctypes.byref(b),ctypes.byref(c),ctypes.byref(d)):return None
  return(a.dwHighDateTime<<32)|a.dwLowDateTime
 finally:kr.CloseHandle(h)
job=kr.CreateJobObjectW(None,None);assert job
lim=Extended();lim.BasicLimitInformation.LimitFlags=0x2000
assert kr.SetInformationJobObject(job,9,ctypes.byref(lim),ctypes.sizeof(lim))
assert kr.AssignProcessToJobObject(job,kr.GetCurrentProcess())
exe=r'C:/Users/dell/AppData/Local/OpenAI/Codex/bin/896a0166b774037a/codex.exe'
overrides={'model':'gpt-6-astra','model_reasoning_effort':'ultra','features.multi_agent':False,'features.multi_agent_v2':False,'agents.enabled':False,'mcp_servers.reasoning_agent.disabled_tools':['verify_proof_service'],'mcp_servers.reasoning_agent.args':[str(G/'mcp/server.py')],'mcp_servers.reasoning_agent.cwd':str(G/'.codex')}
cmd=[exe,'app-server','--stdio','--disable','multi_agent','--disable','multi_agent_v2']
for k,v in overrides.items():cmd+=['-c',k+'='+json.dumps(v)]
p=subprocess.Popen(cmd,cwd=G,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,encoding='utf8',creationflags=subprocess.CREATE_NO_WINDOW)
q=queue.Queue();seq=0;tid=None;turn=None;stop=False;lastquota=0;laststate=0;author_done=False
save('PROCESS_START.json',{'at':now(),'activation_id':K['activation_id'],'pid':p.pid,'controller_pid':os.getpid(),'argv':cmd,'cwd':str(G),'fixed_research_deadline':None,'job_kill_on_owner_exit':True,'controller_creation':creation(os.getpid()),'appserver_creation':creation(p.pid)})
def read():
 for l in p.stdout:q.put(l)
 q.put(None)
threading.Thread(target=read,daemon=True).start()
def err():
 for l in p.stderr:record('STDERR_METADATA.jsonl',{'at':now(),'bytes':len(l.encode()),'sha256':hashlib.sha256(l.encode()).hexdigest()})
threading.Thread(target=err,daemon=True).start()
def send(v):p.stdin.write(json.dumps(v,ensure_ascii=False)+'\n');p.stdin.flush()
def notice(v):
 global turn,author_done
 method=v.get('method','');x=v.get('params',{})
 if 'id'in v and method:
  safe={k:x.get(k)for k in ['serverName','threadId','turnId','mode','message','requestedSchema','reason','command','cwd','availableDecisions']}
  save('SERVER_REQUEST_'+str(v['id'])+'.json',{'at':now(),'method':method,'params':safe})
  allowed={f'Allow the reasoning_agent MCP server to run tool "{t}"?'for t in ['memory_init','memory_append','memory_read','memory_search','memory_context','branch_update','search_arxiv_theorems']}
  if method=='mcpServer/elicitation/request' and x.get('threadId')==tid and x.get('serverName')=='reasoning_agent' and x.get('mode')=='form' and x.get('message')in allowed and x.get('requestedSchema')=={'type':'object','properties':{}} and 'challenge'not in x:
   r={'action':'accept','content':{}};send({'id':v['id'],'result':r});record('ELICITATION_DISPOSITIONS.jsonl',{'at':now(),'id':v['id'],'result':r,'authority':'Explicit C158 authorization of native local research tools. No approval policy or permission changed.'})
  elif method=='mcpServer/elicitation/request':
   send({'id':v['id'],'result':{'action':'decline'}});record('ELICITATION_DISPOSITIONS.jsonl',{'at':now(),'id':v['id'],'action':'decline','reason':'Outside scoped current native contract; no bypass'})
  elif 'requestApproval'in method:
   send({'id':v['id'],'result':{'decision':'decline'}});record('APPROVAL_DISPOSITIONS.jsonl',{'at':now(),'id':v['id'],'action':'decline','reason':'No escalation or approval-mode modification authorized'})
  else:send({'id':v['id'],'error':{'code':-32601,'message':'Unsupported action; no permission changes'}})
  return
 if method in ['turn/started','turn/completed']and x.get('threadId')==tid:
  t=x.get('turn',{});turn=t.get('id')if method=='turn/started'else None;author_done=method=='turn/completed'
  record('TURN_EVENTS.jsonl',{'at':now(),'method':method,'thread_id':tid,'turn':{k:t.get(k)for k in ['id','status','error']}})
  if author_done:save('LAST_AUTHOR_RETURN.json',{'at':now(),'thread_id':tid,'turn':{k:t.get(k)for k in ['id','status','error']}})
 if method=='item/completed':
  it=x.get('item',{})
  if it.get('type')=='agentMessage'and it.get('phase')in ['commentary','final_answer']:
   record('PUBLIC_MESSAGES.jsonl',{'at':now(),'thread_id':x.get('threadId'),'phase':it.get('phase'),'text':it.get('text','')})
 if method=='error':record('ERRORS.jsonl',{'at':now(),'data':x})
def rpc(method,params,timeout=60):
 global seq
 seq+=1;i=seq
 safe=params if method not in ['turn/start','turn/steer']else{k:params.get(k)for k in ['threadId','model','effort','serviceTier','expectedTurnId']}
 record('RPC_REQUESTS.jsonl',{'at':now(),'id':i,'method':method,'params':safe});send({'id':i,'method':method,'params':params});end=time.monotonic()+timeout
 while time.monotonic()<end:
  try:l=q.get(timeout=.2)
  except queue.Empty:continue
  if l is None:raise RuntimeError('appserver EOF')
  v=json.loads(l)
  if v.get('id')==i and('result'in v or'error'in v):
   if 'error'in v:save('RPC_ERROR_'+str(i)+'.json',v);raise RuntimeError(method+' failed; actual response saved')
   return v['result']
  notice(v)
 raise TimeoutError(method)
def quota():
 global lastquota
 r=rpc('account/rateLimits/read',{});lim=(r.get('rateLimitsByLimitId')or{}).get('codex')or r.get('rateLimits',{});w=lim.get('primary')or{}
 out={'at':now(),'weekly_window':w,'remaining_percent':max(0,100-w['usedPercent'])if w.get('usedPercent')is not None else None,'ordinary_usage_allowed':r.get('ordinaryUsageAllowed'),'no_quota_consumption_target':True}
 save('LATEST_QUOTA.json',out);record('QUOTA_LEDGER.jsonl',out);lastquota=time.monotonic();return out
def registry(state):
 atomic(A/'runtime/ROLE_REGISTRY.json',{'activation_id':K['activation_id'],'fixed_research_deadline':None,'native_verifications_inflight':0,'max_active_roles':3,'root_count':1,'roles':[{'role':'author','thread_id':tid,'state':state,'turn_id':turn,'owned_processes':[{'pid':os.getpid(),'creation_time_100ns':creation(os.getpid()),'kind':'controller_kill_on_close_job'},{'pid':p.pid,'creation_time_100ns':creation(p.pid),'kind':'native_appserver'}]}]})
try:
 rpc('initialize',{'clientInfo':{'name':'c158_native_author_goal_owner','version':'1'},'capabilities':{'experimentalApi':True}});send({'method':'initialized','params':{}})
 cfg=rpc('config/read',{'includeLayers':False,'cwd':str(G)}).get('config',{})
 gate={'at':now(),'final_argv':cmd,'features':{k:cfg.get('features',{}).get(k)for k in ['multi_agent','multi_agent_v2']},'agents_enabled':cfg.get('agents',{}).get('enabled'),'mcp':{k:cfg.get('mcp_servers',{}).get('reasoning_agent',{}).get(k)for k in ['args','cwd','disabled_tools']},'approval_policy':cfg.get('approval_policy'),'approvals_reviewer':cfg.get('approvals_reviewer'),'model':cfg.get('model'),'effort':cfg.get('model_reasoning_effort'),'no_model_request_yet':True}
 save('EFFECTIVE_CAPABILITY_GATE.json',gate)
 assert gate['features']=={'multi_agent':False,'multi_agent_v2':False}and gate['agents_enabled']is False
 assert 'verify_proof_service'in(gate['mcp']['disabled_tools']or[])and gate['mcp']['args']==[str(G/'mcp/server.py')]
 qr=quota();assert qr['remaining_percent']is not None and qr['remaining_percent']>0 and qr['ordinary_usage_allowed']is not False
 assert K['actual_author_dispatched']is False and K.get('goal_id')is None
 r=rpc('thread/start',{'cwd':str(G),'model':'gpt-6-astra','serviceTier':'priority','allowProviderModelFallback':False,'config':overrides})
 t=r['thread'];tid=t['id'];assert r.get('model')=='gpt-6-astra'and r.get('reasoningEffort')=='ultra'
 save('AUTHOR_THREAD_START.json',{'at':now(),**{k:r.get(k)for k in ['model','modelProvider','serviceTier','cwd','approvalPolicy','sandbox','reasoningEffort']},'thread':{k:t.get(k)for k in ['id','status','cwd','modelProvider']},'provider_attestation':'UNKNOWN'})
 K.update(author_thread=tid,status='AUTHOR_THREAD_CREATED',actual_author_dispatched=False);atomic(A/'RUN_CONTRACT.json',K);registry('created_idle')
 prompt=(A/'prompts/AUTHOR_001.md').read_text(encoding='utf8');req={'threadId':tid,'model':'gpt-6-astra','effort':'ultra','serviceTier':'priority','input':[{'type':'text','text':prompt}]}
 save('ACTUAL_AUTHOR_START_REQUEST.json',{'at':now(),'method':'turn/start','params':req,'prompt_sha256':hashlib.sha256(prompt.encode()).hexdigest()})
 r=rpc('turn/start',req);turn=r['turn']['id'];save('ACTUAL_AUTHOR_START_RETURN.json',{'at':now(),'return':r})
 K.update(actual_author_dispatched=True,status='AUTHOR_ACTIVE_GOAL_BINDING');atomic(A/'RUN_CONTRACT.json',K);registry('active')
 objective=('C158 A158 only; activation '+K['activation_id']+'; native author '+tid+'. Root coordinator is sole dispatcher/status owner. '+
 'Prove for K={sum_j(x_j^4+x_j^2)<1}, every 0<rho<1, every 0<k<=20 and d in {+-e1,+-e2,+-e3}, coefficient-one original plane wave, that complete complex far fields F_(rhoK) and F_K differ, with all resonances and multiplicities. '+
 'Actual task commit 94c1846a7d77e8099aab0cf5a2a5ec04f7144c4a. Full mandatory inputs and fixed dependencies are in data/c158.refs; read data/c158.md and prompts dispatch as carried. '+
 'No fixed research deadline/duration/repair count. Checkpoints and partial boxes are progress, not completion. Continue meaningful work in this same native author, no duplicate authors. '+
 'Done only after full exact coverage, complete physical/numeric proof, actual independent nonauthor native acceptance of all carrying objects, two-stage private GitHub archive and all-new-path raw-byte readbacks, owned work settled/native0 and coordinator actual completion readback. '+
 'Author must not mark Goal complete or mutate its status. Root handles verification and publication; after candidate save all files and report ready. Do not run verifier/children yourself. Total model roles incl root<=3/native<=1, effective delegation disabled. '+
 'Protected completed C157 and both old paused Goals must never be resumed or changed. No C159, Pharos, other projects, shared configuration/permission/account changes, purchases or reset. '+
 'Workspace '+str(G)+'. First required work: exact C155 coverage reduction, new full-Green error bound, then actual finite-source frequency families and complete continuous H1/nonzero observation coverage; not only framework or conditional claims.')
 gr={'threadId':tid,'objective':objective,'status':'active','origin':'user'}
 save('GOAL_SET_REQUEST.json',{'at':now(),'method':'thread/goal/set','params':gr})
 ret=rpc('thread/goal/set',gr);save('GOAL_SET_RETURN.json',{'at':now(),'return':ret})
 back=rpc('thread/goal/get',{'threadId':tid});save('GOAL_READBACK.json',{'at':now(),'return':back})
 assert back['goal']['threadId']==tid and back['goal']['status']=='active'and back['goal']['objective']==objective
 save('GOAL_BINDING.json',{'at':now(),'activation_id':K['activation_id'],'goal_id':tid,'id_semantics':'Native supported ThreadGoal is keyed by threadId; no separate UUID exposed.','status':'active','fixed_research_deadline':None,'goal_api_deadline_field':'absent','author_thread':tid,'request':'GOAL_SET_REQUEST.json','actual_return':'GOAL_SET_RETURN.json','readback':'GOAL_READBACK.json','old_goal_mutations':0})
 K.update(goal_id=tid,goal_status='active',status='ACTIVE');atomic(A/'RUN_CONTRACT.json',K);registry('active')
 print(json.dumps({'activation_id':K['activation_id'],'author_thread':tid,'goal_id':tid,'goal_status':'active','turn_id':turn,'fixed_research_deadline':None}),flush=True)
 seen=set()
 while not stop:
  try:
   l=q.get(timeout=.25)
   if l is None:raise RuntimeError('appserver EOF')
   notice(json.loads(l))
  except queue.Empty:pass
  if time.monotonic()-laststate>15:
   save('LIVE_STATUS.json',{'at':now(),'thread_id':tid,'turn_id':turn,'author_returned':author_done,'fixed_research_deadline':None});registry('active'if turn else'idle');laststate=time.monotonic()
  if time.monotonic()-lastquota>300:
   qr=quota()
   if qr['ordinary_usage_allowed']is False or qr['remaining_percent']==0:
    save('RESOURCE_STOP.json',qr);stop=True
  for f in sorted((A/'runtime/commands').glob('*.json')):
   if f.name in seen:continue
   seen.add(f.name);x=json.loads(f.read_bytes());assert x.get('activation_id')==K['activation_id']
   if x['action']=='stop':save('COORDINATOR_STOP.json',{'at':now(),'command':x});stop=True;break
   if x['action']=='read_goal':save('GOAL_READ_'+f.stem+'.json',{'at':now(),'return':rpc('thread/goal/get',{'threadId':tid})})
   if x['action']in ['steer','continue']:
    pf=A/x['prompt_file'];txt=pf.read_text(encoding='utf8')
    if turn:
     rr=rpc('turn/steer',{'threadId':tid,'expectedTurnId':turn,'input':[{'type':'text','text':txt}]})
    else:
     rr=rpc('turn/start',{'threadId':tid,'model':'gpt-6-astra','effort':'ultra','serviceTier':'priority','input':[{'type':'text','text':txt}]});turn=rr['turn']['id'];author_done=False
    save('COMMAND_RETURN_'+f.stem+'.json',{'at':now(),'prompt_file':str(pf.relative_to(A)),'prompt_sha256':hashlib.sha256(txt.encode()).hexdigest(),'return':rr})
  if (A/'runtime/STOP_NOW.json').exists():stop=True
 if turn:
  rr=rpc('turn/interrupt',{'threadId':tid,'turnId':turn});save('OWNED_INTERRUPT_RETURN.json',{'at':now(),'return':rr,'provider_cancellation':'UNKNOWN'})
  until=time.monotonic()+45
  while turn and time.monotonic()<until:
   try:l=q.get(timeout=.2)
   except queue.Empty:continue
   if l is None:break
   notice(json.loads(l))
 save('BEFORE_CLOSE_GOAL.json',{'at':now(),'return':rpc('thread/goal/get',{'threadId':tid})})
except Exception as e:
 save('CONTROLLER_FAILURE.json',{'at':now(),'error':repr(e),'thread_id':tid,'turn_id':turn,'no_success_claim':True})
 print(json.dumps({'failure':repr(e),'thread_id':tid}),flush=True)
finally:
 try:p.stdin.close();p.wait(timeout=20)
 except Exception as e:save('CLIENT_CLOSE_UNKNOWN.json',{'at':now(),'error':repr(e),'pid':p.pid})
 save('EXIT.json',{'at':now(),'thread_id':tid,'turn_id_last_known':turn,'appserver_exit':p.poll(),'provider_cancellation':'UNKNOWN','fixed_research_deadline':None})
 registry('controller_exiting')
