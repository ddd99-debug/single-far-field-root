from pathlib import Path
from datetime import datetime,timezone
import subprocess,threading,queue,json,time,hashlib,os,ctypes
from ctypes import wintypes
from goal_resource_guard_003 import process_time
R=Path(__file__).resolve().parents[1];K=json.loads((R/'RUN_CONTRACT.json').read_bytes());G=Path(K['native_workspace']);C=R/'runtime/controller004';C.mkdir(exist_ok=True);O=G/'results/c157'
now=lambda:datetime.now(timezone.utc).isoformat()
def atomic(p,v):
 t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(t,p)
def save(n,v):atomic(C/n,v)
def log(n,v):
 with (C/n).open('a',encoding='utf-8') as f:f.write(json.dumps(v,ensure_ascii=False)+'\n')
cmd=['C:/Users/dell/AppData/Local/OpenAI/Codex/bin/896a0166b774037a/codex.exe','app-server','--stdio','--disable','multi_agent','--disable','multi_agent_v2','-c','agents.enabled=false','-c','mcp_servers.reasoning_agent.disabled_tools=["verify_proof_service"]']
cmd += ['-c','mcp_servers.reasoning_agent.args='+json.dumps([str(G/'mcp/server.py')]),'-c','mcp_servers.reasoning_agent.cwd='+json.dumps(str(G/'.codex'))]
class Basic(ctypes.Structure):
 _fields_=[('PerProcessUserTimeLimit',ctypes.c_int64),('PerJobUserTimeLimit',ctypes.c_int64),('LimitFlags',wintypes.DWORD),('MinimumWorkingSetSize',ctypes.c_size_t),('MaximumWorkingSetSize',ctypes.c_size_t),('ActiveProcessLimit',wintypes.DWORD),('Affinity',ctypes.c_size_t),('PriorityClass',wintypes.DWORD),('SchedulingClass',wintypes.DWORD)]
class IO(ctypes.Structure):
 _fields_=[(n,ctypes.c_uint64) for n in ['ReadOperationCount','WriteOperationCount','OtherOperationCount','ReadTransferCount','WriteTransferCount','OtherTransferCount']]
class Extended(ctypes.Structure):
 _fields_=[('BasicLimitInformation',Basic),('IoInfo',IO),('ProcessMemoryLimit',ctypes.c_size_t),('JobMemoryLimit',ctypes.c_size_t),('PeakProcessMemoryUsed',ctypes.c_size_t),('PeakJobMemoryUsed',ctypes.c_size_t)]
kernel=ctypes.WinDLL('kernel32',use_last_error=True)
kernel.CreateJobObjectW.argtypes=[ctypes.c_void_p,wintypes.LPCWSTR];kernel.CreateJobObjectW.restype=wintypes.HANDLE
kernel.SetInformationJobObject.argtypes=[wintypes.HANDLE,ctypes.c_int,ctypes.c_void_p,wintypes.DWORD]
kernel.AssignProcessToJobObject.argtypes=[wintypes.HANDLE,wintypes.HANDLE]
kernel.GetCurrentProcess.restype=wintypes.HANDLE;kernel.CloseHandle.argtypes=[wintypes.HANDLE]
job=kernel.CreateJobObjectW(None,None);assert job,'Cannot create bounded native job; no author started'
limits=Extended();limits.BasicLimitInformation.LimitFlags=0x2000
assert kernel.SetInformationJobObject(job,9,ctypes.byref(limits),ctypes.sizeof(limits)),'Cannot set job containment; no author started'
assert kernel.AssignProcessToJobObject(job,kernel.GetCurrentProcess()),'Cannot bind own author job; no author started'

p=subprocess.Popen(cmd,cwd=G,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,encoding='utf-8');q=queue.Queue();seq=0;tid=None;turn=None;done=False;stop=False;lastquota=0;laststate=0;pending_elicitations={};pending_approvals={}
save('PROCESS_START.json',{'at':now(),'pid':p.pid,'controller_pid':os.getpid(),'argv':cmd,'cwd':str(G),'old_goal_mutated':False})
def rd():
 for line in p.stdout:q.put(line)
 q.put(None)
threading.Thread(target=rd,daemon=True).start()
def err():
 for line in p.stderr:
  log('STDERR_METADATA.jsonl',{'at':now(),'bytes':len(line.encode()),'sha256':hashlib.sha256(line.encode()).hexdigest()})
threading.Thread(target=err,daemon=True).start()
def send(v):p.stdin.write(json.dumps(v,ensure_ascii=False)+'\n');p.stdin.flush()
def notice(v):
 global turn,done
 method=v.get('method','');x=v.get('params',{})
 if 'id' in v and method:
  log('SERVER_REQUESTS.jsonl',{'at':now(),'method':method,'id':v['id'],'action':'INSPECT_DOCUMENTED_REQUEST_NO_PERMISSION_CHANGE'})
  if method=='mcpServer/elicitation/request':
   safe={k:x.get(k) for k in ('serverName','threadId','turnId','mode','message','title','description','requestedSchema')}
   save('ELICITATION_'+str(v['id'])+'.json',{'at':now(),'request':safe,'device_challenge_present':'challenge' in x,'id':v['id']})
   allowed_messages={f'Allow the reasoning_agent MCP server to run tool "{tool}"?' for tool in ('memory_init','memory_append','memory_read','memory_search','memory_context','branch_update','search_arxiv_theorems')}
   permitted=(safe.get('threadId')==tid and safe.get('serverName')=='reasoning_agent' and safe.get('mode')=='form' and safe.get('message') in allowed_messages and safe.get('requestedSchema')=={'type':'object','properties':{}} and 'challenge' not in x)
   if permitted:
    response={'action':'accept','content':{}}
    send({'id':v['id'],'result':response})
    log('ELICITATION_RESPONSES.jsonl',{'at':now(),'id':v['id'],'message':safe['message'],'response':response,'authority':'User authorized C157 native local memory; effective per-invocation MCP path verified inside this activation.'})
   else:pending_elicitations[v['id']]=safe
  elif 'requestApproval' in method:
   # Preserve the actual request for scoped coordinator inspection; no blanket decline or approval.
   safe={k:x.get(k) for k in ('threadId','turnId','itemId','reason','command','cwd','availableDecisions')}
   save('APPROVAL_'+str(v['id'])+'.json',{'at':now(),'method':method,'id':v['id'],'request':safe})
   pending_approvals[v['id']]=safe
  else:send({'id':v['id'],'error':{'code':-32601,'message':'Unsupported client action; no new permission'}})
  return
 if method in ('turn/started','turn/completed') and x.get('threadId')==tid:
  t=x.get('turn',{});turn=t.get('id') if method=='turn/started' else None;done=method=='turn/completed'
  log('TURN_EVENTS.jsonl',{'at':now(),'method':method,'thread_id':tid,'turn':{k:t.get(k) for k in ('id','status','error')}})
  if done:save('MAIN_LAST_RETURN.json',{'at':now(),'thread_id':tid,'turn':{k:t.get(k) for k in ('id','status','error')}});print(json.dumps({'state':'MAIN_RETURNED','status':t.get('status')}),flush=True)
 if method=='item/completed':
  it=x.get('item',{})
  if it.get('type')=='agentMessage' and it.get('phase') in ('commentary','final_answer'):
   log('PUBLIC_MESSAGES.jsonl',{'at':now(),'thread_id':x.get('threadId'),'phase':it.get('phase'),'text':it.get('text','')})
 if method=='error':log('ERRORS.jsonl',{'at':now(),'data':x})
def rpc(method,params,timeout=60):
 global seq
 seq+=1;key=seq
 safe=params if method not in ('turn/start','turn/steer') else {k:params.get(k) for k in ('threadId','model','effort','serviceTier','expectedTurnId')}
 log('RPC_REQUESTS_SAFE.jsonl',{'at':now(),'id':key,'method':method,'params':safe});send({'id':key,'method':method,'params':params});end=time.monotonic()+timeout
 while time.monotonic()<end:
  try:line=q.get(timeout=.2)
  except queue.Empty:continue
  if line is None:raise RuntimeError('app-server EOF')
  v=json.loads(line)
  if v.get('id')==key and ('result' in v or 'error' in v):
   if 'error'in v:save('RPC_ERROR_'+str(key)+'.json',v['error']);raise RuntimeError('RPC error '+method+' '+str(v['error']))
   return v['result']
  notice(v)
 raise RuntimeError('RPC timeout '+method)
def quota():
 global lastquota
 r=rpc('account/rateLimits/read',{});lim=(r.get('rateLimitsByLimitId') or {}).get('codex') or r['rateLimits'];w=lim.get('primary')
 if not w or w.get('windowDurationMins')!=10080:raise RuntimeError('QUOTA_UNKNOWN')
 v={'at':now(),'remaining_percent':max(0,100-w['usedPercent']),'resets_at':w.get('resetsAt'),'ordinary_usage_allowed':r.get('ordinaryUsageAllowed'),'no_consumption_target':True}
 save('LATEST_QUOTA.json',v);log('QUOTA_LEDGER.jsonl',v);lastquota=time.monotonic();return v
def stop_owned(reason):
 global stop,turn
 stop=True
 if turn:
  rr=rpc('turn/interrupt',{'threadId':tid,'turnId':turn});save('INTERRUPT_RETURN.json',{'at':now(),'response':rr,'provider_cancellation':'UNKNOWN'})
 save('STOP_EVIDENCE.json',{'at':now(),'reason':reason,'thread_id':tid,'known_turn_id':turn,'old_goal_mutated':False,'own_goal_binding':str(R/'runtime/goal_amendment/GOAL_BINDING.json'),'provider_cancellation':'UNKNOWN','no_next_round':True})
def start(promptfile):
 global turn,done
 assert not (R/'runtime/STOP_NOW.json').exists()
 assert K['fixed_research_deadline'] is None
 ready=json.loads((R/'runtime/resource_guard003/READY.json').read_bytes());hb=json.loads((R/'runtime/resource_guard003/HEARTBEAT.json').read_bytes())
 assert ready['activation_id']==K['run_id'] and ready['fixed_research_deadline'] is None
 assert process_time(ready['pid'])==ready['creation_time_100ns']
 assert (datetime.now(timezone.utc)-datetime.fromisoformat(hb['at'])).total_seconds()<15
 assert turn is None
 prompt=(R/promptfile).read_text(encoding='utf-8');r=rpc('turn/start',{'threadId':tid,'model':'gpt-6-astra','effort':'ultra','serviceTier':'priority','input':[{'type':'text','text':prompt}]});turn=r['turn']['id'];done=False
 log('START_RETURNS.jsonl',{'at':now(),'thread_id':tid,'turn':{k:r['turn'].get(k) for k in ('id','status','error')},'prompt_file':promptfile,'prompt_sha256':hashlib.sha256(prompt.encode()).hexdigest()})
try:
 rpc('initialize',{'clientInfo':{'name':'rethlas_c157_goal_driven_controller','version':'1.0'},'capabilities':{'experimentalApi':True}});send({'method':'initialized','params':{}})
 effective=rpc('config/read',{'includeLayers':False,'cwd':str(G)})
 cfg=effective.get('config',{})
 gate={'at':now(),'argv':cmd,'features':{k:cfg.get('features',{}).get(k) for k in ('multi_agent','multi_agent_v2')},'agents_enabled':cfg.get('agents',{}).get('enabled'),'reasoning_agent_disabled_tools':cfg.get('mcp_servers',{}).get('reasoning_agent',{}).get('disabled_tools'),'reasoning_agent_args':cfg.get('mcp_servers',{}).get('reasoning_agent',{}).get('args'),'reasoning_agent_cwd':cfg.get('mcp_servers',{}).get('reasoning_agent',{}).get('cwd'),'no_model_request_yet':True}
 save('EFFECTIVE_CAPABILITY_GATE.json',gate)
 assert gate['features']['multi_agent'] is False and gate['features']['multi_agent_v2'] is False and gate['agents_enabled'] is False,'Per-invocation effective delegation disable not confirmed; no model dispatched'
 assert 'verify_proof_service' in (gate['reasoning_agent_disabled_tools'] or []),'Author native verify capability not disabled'
 assert gate['reasoning_agent_args']==[str(G/'mcp/server.py')]
 assert gate['reasoning_agent_cwd']==str(G/'.codex')
 old=rpc('thread/goal/get',{'threadId':K['old_topology_goal']});g=old.get('goal',{})
 save('OLD_GOAL_BEFORE_METADATA.json',{'at':now(),'thread_id':K['old_topology_goal'],**{k:g.get(k) for k in ('status','createdAt','updatedAt','tokensUsed')},'objective_sha256':hashlib.sha256(g.get('objective','').encode()).hexdigest()})
 tr=rpc('thread/read',{'threadId':K['old_topology_goal'],'includeTurns':False});t=tr.get('thread',{});save('OLD_THREAD_METADATA.json',{'at':now(),**{k:t.get(k) for k in ('id','status','cwd')}})
 qr=quota();assert qr['remaining_percent']>K['quota_stop_remaining_percent'] and qr['ordinary_usage_allowed'] is not False
 assert abs(qr['resets_at']-K['week_resets_at'])<=300;K['last_recovery_remaining']=qr['remaining_percent'];atomic(R/'RUN_CONTRACT.json',K)
 tid=K['author_thread']
 out=rpc('thread/resume',{'threadId':'01a15c73-b2bc-7573-8dbe-d658bcae0b6c','model':'gpt-6-astra','serviceTier':'priority','cwd':str(G),'config':{'model_reasoning_effort':'ultra','features.multi_agent':False,'features.multi_agent_v2':False,'agents.enabled':False,'mcp_servers.reasoning_agent.disabled_tools':['verify_proof_service'],'mcp_servers.reasoning_agent.args':[str(G/'mcp/server.py')],'mcp_servers.reasoning_agent.cwd':str(G/'.codex')}})
 assert out.get('model')=='gpt-6-astra' and out.get('reasoningEffort')=='ultra'
 t=out['thread'];tid=t['id'];registry={'activation_id':K['run_id'],'hard_end_utc':K['hard_end_utc'],'native_verifications_inflight':0,'roles':[{'role':'author','thread_id':tid,'state':'active','owned_processes':[{'pid':os.getpid(),'creation_time_100ns':process_time(os.getpid()),'kind':'owned_controller_kill_on_close_job'},{'pid':p.pid,'creation_time_100ns':process_time(p.pid),'kind':'owned_author_app_server'}]}]};atomic(R/'runtime/ROLE_REGISTRY.json',registry);safe={k:out.get(k) for k in ('model','modelProvider','serviceTier','cwd','approvalPolicy','sandbox','reasoningEffort')};safe['thread']={k:t.get(k) for k in ('id','status','cwd','modelProvider')};save('ACTUAL_THREAD_RESUME_PUBLIC.json',safe)
 K.update(status='SAME_AUTHOR_CONTROL_RESUMED',no_model_dispatched=False,author_thread=tid,actual_author_dispatched=True);atomic(R/'RUN_CONTRACT.json',K)
 # Bind from the EXISTING thread's sole supported writer, after its old writer
 # exited. No duplicate author and no model turn is dispatched by Goal binding.
 request=json.loads((R/'runtime/goal_amendment/C157_SET_REQUEST.json').read_bytes())['params']
 assert request['threadId']==tid and K['run_id'] in request['objective']
 before=rpc('thread/goal/get',{'threadId':tid});save('C157_GOAL_BEFORE.json',before)
 if before.get('goal') is not None:
  assert K['run_id'] in before['goal'].get('objective',''),'Unrelated Goal; do not overwrite'
 if before.get('goal') is None or before['goal']['status']!='active' or before['goal']['objective']!=request['objective']:
  save('C157_GOAL_SET_REQUEST.json',{'at':now(),'method':'thread/goal/set','params':request})
  returned=rpc('thread/goal/set',request);save('C157_GOAL_SET_RETURN.json',returned)
 else:
  save('C157_GOAL_REUSED.json',{'at':now(),'goal_id':tid,'no_mutation':True,'native_status':'active'})
 readback=rpc('thread/goal/get',{'threadId':tid});save('C157_GOAL_READBACK.json',readback)
 goal=readback['goal'];assert goal['threadId']==tid and goal['status']=='active'
 assert goal['objective']==request['objective']
 binding={'at':now(),'activation_id':K['run_id'],'native_goal_id':goal['threadId'],
  'id_semantics':'Supported native Goal is keyed by threadId; no separate UUID is exposed.',
  'author_thread_id':tid,'status':goal['status'],'goal':goal,
  'original_creation_request_path':str(R/'runtime/controller003/C157_GOAL_SET_REQUEST.json'),'original_creation_return_path':str(R/'runtime/controller003/C157_GOAL_SET_RETURN.json'),
  'readback_path':str(C/'C157_GOAL_READBACK.json'),'same_native_control_session':True,
  'new_author_created':False,'native_goal_may_auto_continue_same_thread':True,'explicit_duplicate_turn_start':False,
  'fixed_research_deadline':None,'fixed_substantive_repair_attempt_cap':None,
  'old_goals_unchanged':True,'authority_commit':'bacb482f252ff18eca4e468414f1781671df81d4'}
 atomic(R/'runtime/goal_amendment/GOAL_BINDING_004.json',binding)
 K.update(status=('GOAL_BOUND_AUTHOR_TURN_ACTIVE' if turn else 'GOAL_BOUND_CONTROLLER_IDLE'),no_model_dispatched=False,
          actual_author_dispatched=True,goal_id=tid,goal_status='active')
 atomic(R/'RUN_CONTRACT.json',K)
 done=turn is None
 print(json.dumps({'state':'C157_SAME_THREAD_GOAL_BOUND','thread_id':tid,
                   'goal_id':tid,'goal_status':'active','turn_id':None,'fixed_research_deadline':None}),flush=True)

 seen={f.name for f in (R/'runtime/commands').glob('*.json')}
 while not stop:
  try:
   line=q.get(timeout=.25)
   if line is None:raise RuntimeError('app-server EOF')
   notice(json.loads(line))
  except queue.Empty:pass
  for request_id, req in list(pending_elicitations.items()):
   response_file=C/('ELICITATION_RESPONSE_'+str(request_id)+'.json')
   if response_file.is_file():
    response=json.loads(response_file.read_bytes())
    assert req.get('threadId')==tid
    assert req.get('mode')!='openai/userVerification','Device-authenticated proof cannot be supplied by this client'
    assert response.get('action') in ('accept','decline','cancel')
    send({'id':request_id,'result':response})
    log('ELICITATION_RESPONSES.jsonl',{'at':now(),'id':request_id,'response':response,'authorization_record':'runtime/CLIENT_PROTOCOL_CORRECTION_001.json'})
    del pending_elicitations[request_id]
  for request_id,req in list(pending_approvals.items()):
   response_file=C/('APPROVAL_RESPONSE_'+str(request_id)+'.json')
   if response_file.is_file():
    response=json.loads(response_file.read_bytes())
    assert req.get('threadId')==tid
    assert response.get('decision') in ('accept','decline','cancel')
    send({'id':request_id,'result':response})
    log('APPROVAL_RESPONSES.jsonl',{'at':now(),'id':request_id,'response':response,'source':'explicit scoped coordinator disposition; not a claimed human decision'})
    del pending_approvals[request_id]
  if (R/'runtime/STOP_NOW.json').exists():stop_owned('NONMODEL_STOP_GATE');break
  if time.monotonic()-lastquota>300:
   qr=quota()
   if abs(qr['resets_at']-K['week_resets_at'])>300:
    first=qr; qr=quota();log('EPOCH_CONFIRMATION.jsonl',{'at':now(),'first':first,'confirmation':qr})
   if qr['remaining_percent']<=K['quota_stop_remaining_percent'] or qr['ordinary_usage_allowed'] is False or abs(qr['resets_at']-K['week_resets_at'])>300:stop_owned('CONFIRMED_RESOURCE_RESERVE_OR_EPOCH_BOUNDARY');break
  if time.monotonic()-laststate>30:
   save('LIVE_STATUS.json',{'at':now(),'thread_id':tid,'turn_id':turn,'main_returned':done,'old_goal_unchanged':True,'fixed_research_deadline':None,'own_goal_id':tid});laststate=time.monotonic()
  for f in sorted((R/'runtime/commands').glob('*.json')) if (R/'runtime/commands').exists() else []:
   if f.name in seen:continue
   seen.add(f.name);x=json.loads(f.read_bytes())
   if x['action']=='stop':stop_owned(x['reason']);break
   if x['action']=='steer':
    if not turn:
     save('UNDELIVERED_'+f.stem+'.json',{'at':now(),'reason':'turn already returned; do not auto restart','command':f.name});continue
    try:
     v=rpc('turn/steer',{'threadId':tid,'expectedTurnId':turn,'input':[{'type':'text','text':x['text']}]});save('STEER_'+f.stem+'.json',{'at':now(),'return':v})
    except RuntimeError as exc:
     if 'no active turn to steer' not in str(exc):raise
     save('UNDELIVERED_'+f.stem+'.json',{'at':now(),'reason':str(exc),'command':f.name,'do_not_restart_automatically':True})
   if x['action']=='goal_read':
    value=rpc('thread/goal/get',{'threadId':tid})
    save('GOAL_READ_'+f.stem+'.json',{'at':now(),'response':value})
   if x['action']=='goal_set':
    assert x['thread_id']==tid and x['activation_id']==K['run_id']
    request={'threadId':tid,'status':x['status'],'origin':'user'}
    assert request['status'] in ('active','paused','complete')
    value=rpc('thread/goal/set',request)
    readback=rpc('thread/goal/get',{'threadId':tid})
    save('GOAL_SET_'+f.stem+'.json',{'at':now(),'request':request,'return':value,'readback':readback})
   if x['action']=='continue':
    # Native Goal can already have started the SAME author's continuation.
    # Reuse that turn instead of treating it as an error or duplicating work.
    if turn:
     prompt=(R/x['prompt_file']).read_text(encoding='utf8')
     value=rpc('turn/steer',{'threadId':tid,'expectedTurnId':turn,'input':[{'type':'text','text':prompt}]})
     save('CONTINUATION_STEER_'+f.stem+'.json',{'at':now(),'thread_id':tid,'turn_id':turn,
      'prompt_file':x['prompt_file'],'prompt_sha256':hashlib.sha256(prompt.encode()).hexdigest(),
      'return':value,'native_goal_existing_turn':True,'duplicate_turn_started':False})
    else:
     start(x['prompt_file'])
except Exception as e:
 save('CONTROLLER_ERROR.json',{'at':now(),'error':str(e),'thread_id':tid,'turn_id':turn});print(json.dumps({'state':'ERROR','error':str(e)}),flush=True)
 if turn:
  try:stop_owned('CONTROLLER_ERROR')
  except Exception:pass
finally:
 regpath=R/'runtime/ROLE_REGISTRY.json'
 if regpath.exists():
  reg=json.loads(regpath.read_bytes())
  for role in reg['roles']:
   if role.get('thread_id')==tid:role['state']='stopped' if stop else ('completed' if done else 'UNKNOWN')
  atomic(regpath,reg)
 p.stdin.close()
 try:p.wait(timeout=20);save('PROCESS_EXIT.json',{'at':now(),'pid':p.pid,'exit_code':p.returncode})
 except subprocess.TimeoutExpired:save('PROCESS_REMAINS.json',{'at':now(),'pid':p.pid,'not_killed':True,'status':'UNKNOWN'})
