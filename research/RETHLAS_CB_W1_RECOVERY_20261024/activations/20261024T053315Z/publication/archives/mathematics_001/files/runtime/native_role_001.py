from pathlib import Path
from datetime import datetime,timezone
import subprocess,threading,queue,json,time,hashlib,os,sys,ctypes
from ctypes import wintypes
A=Path(__file__).resolve().parents[1];role=sys.argv[1];assert role in ['author_001','author_002','author_003','author_004','history_001','history_002','history_003']
W=A/'native'/role;C=A/'runtime'/role;C.mkdir(exist_ok=False)
now=lambda:datetime.now(timezone.utc).isoformat()
def save(n,v):(C/n).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
def rec(n,v):
 with(C/n).open('a',encoding='utf8')as f:f.write(json.dumps(v,ensure_ascii=False)+'\n')
class Basic(ctypes.Structure):
 _fields_=[('PerProcessUserTimeLimit',ctypes.c_int64),('PerJobUserTimeLimit',ctypes.c_int64),('LimitFlags',wintypes.DWORD),('MinimumWorkingSetSize',ctypes.c_size_t),('MaximumWorkingSetSize',ctypes.c_size_t),('ActiveProcessLimit',wintypes.DWORD),('Affinity',ctypes.c_size_t),('PriorityClass',wintypes.DWORD),('SchedulingClass',wintypes.DWORD)]
class IO(ctypes.Structure):
 _fields_=[(n,ctypes.c_uint64)for n in ['ReadOperationCount','WriteOperationCount','OtherOperationCount','ReadTransferCount','WriteTransferCount','OtherTransferCount']]
class Ext(ctypes.Structure):
 _fields_=[('BasicLimitInformation',Basic),('IoInfo',IO),('ProcessMemoryLimit',ctypes.c_size_t),('JobMemoryLimit',ctypes.c_size_t),('PeakProcessMemoryUsed',ctypes.c_size_t),('PeakJobMemoryUsed',ctypes.c_size_t)]
kr=ctypes.WinDLL('kernel32',use_last_error=True)
kr.CreateJobObjectW.argtypes=[ctypes.c_void_p,wintypes.LPCWSTR];kr.CreateJobObjectW.restype=wintypes.HANDLE
kr.SetInformationJobObject.argtypes=[wintypes.HANDLE,ctypes.c_int,ctypes.c_void_p,wintypes.DWORD]
kr.AssignProcessToJobObject.argtypes=[wintypes.HANDLE,wintypes.HANDLE]
kr.GetCurrentProcess.restype=wintypes.HANDLE
job=kr.CreateJobObjectW(None,None);lim=Ext();lim.BasicLimitInformation.LimitFlags=0x2000
assert job and kr.SetInformationJobObject(job,9,ctypes.byref(lim),ctypes.sizeof(lim))
assert kr.AssignProcessToJobObject(job,kr.GetCurrentProcess())
exe='C:/Users/dell/AppData/Local/OpenAI/Codex/bin/6257d9e8f63c0f2b/codex.exe'
ov={'model':'gpt-6-astra','model_reasoning_effort':'ultra','features.multi_agent':False,'features.multi_agent_v2':False,'agents.enabled':False,'mcp_servers.reasoning_agent.disabled_tools':['verify_proof_service','search_arxiv_theorems'],'mcp_servers.reasoning_agent.args':[str(W/'mcp/server.py')],'mcp_servers.reasoning_agent.cwd':str(W/'.codex')}
cmd=[exe,'app-server','--stdio','--disable','multi_agent','--disable','multi_agent_v2']
for k,v in ov.items():cmd+=['-c',k+'='+json.dumps(v)]
p=subprocess.Popen(cmd,cwd=W,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,encoding='utf8',creationflags=subprocess.CREATE_NO_WINDOW)
q=queue.Queue();seq=0;tid=None;turn=None;done=False
save('PROCESS_START.json',{'at':now(),'role':role,'controller_pid':os.getpid(),'native_pid':p.pid,'argv':cmd,'cwd':str(W),'kill_on_owner_exit_job':True,'models_started':0,'goals_created':0})
def read():
 for l in p.stdout:q.put(l)
 q.put(None)
threading.Thread(target=read,daemon=True).start()
def err():
 for l in p.stderr:rec('STDERR_META.jsonl',{'at':now(),'bytes':len(l.encode()),'sha256':hashlib.sha256(l.encode()).hexdigest()})
threading.Thread(target=err,daemon=True).start()
def send(v):p.stdin.write(json.dumps(v,ensure_ascii=False)+'\n');p.stdin.flush()
def notice(v):
 global done,turn
 m=v.get('method','');x=v.get('params',{})
 if'id'in v and m:
  safe={k:x.get(k)for k in ['serverName','threadId','turnId','mode','message','requestedSchema','reason','command','cwd']}
  rec('SERVER_REQUESTS.jsonl',{'at':now(),'method':m,'id':v['id'],'params':safe})
  allowed={f'Allow the reasoning_agent MCP server to run tool "{t}"?'for t in ['memory_init','memory_append','memory_read','memory_search','memory_context','branch_update']}
  if m=='mcpServer/elicitation/request':
   answer={'action':'accept','content':{}}if x.get('threadId')==tid and x.get('serverName')=='reasoning_agent' and x.get('mode')=='form' and x.get('message')in allowed and x.get('requestedSchema')=={'type':'object','properties':{}}and'challenge'not in x else{'action':'decline'}
   send({'id':v['id'],'result':answer});rec('TOOL_CONSENT.jsonl',{'at':now(),'id':v['id'],'result':answer,'authority':'Explicit finite reading and own Rethlas memory authorization; no policy modification'})
  elif 'requestApproval'in m:send({'id':v['id'],'result':{'decision':'decline'}})
  else:send({'id':v['id'],'error':{'code':-32601,'message':'Outside finite reading role contract'}})
  return
 if m in ['turn/started','turn/completed']and x.get('threadId')==tid:
  t=x.get('turn',{});rec('TURN_EVENTS.jsonl',{'at':now(),'method':m,'turn':{k:t.get(k)for k in ['id','status','error']}})
  if m=='turn/completed':done=True;save('RETURN.json',{'at':now(),'turn':{k:t.get(k)for k in ['id','status','error']}})
 if m=='item/completed':
  it=x.get('item',{})
  if it.get('type')=='agentMessage'and it.get('phase')in['commentary','final_answer']:
   rec('PUBLIC_MESSAGES.jsonl',{'at':now(),'phase':it.get('phase'),'text':it.get('text','')})
  elif it.get('type')in['commandExecution','mcpToolCall']:
   rec('TOOL_COMPLETION_META.jsonl',{'at':now(),'id':it.get('id'),'type':it.get('type'),'status':it.get('status'),'command':it.get('command'),'exitCode':it.get('exitCode'),'tool':it.get('tool')})
 if m=='thread/tokenUsage/updated':save('TOKEN_USAGE.json',{'at':now(),'params':x})
 if m=='error':rec('ERRORS.jsonl',{'at':now(),'data':x})
def rpc(m,x,timeout=45):
 global seq
 seq+=1;i=seq;send({'id':i,'method':m,'params':x});end=time.monotonic()+timeout
 while time.monotonic()<end:
  try:l=q.get(timeout=.2)
  except queue.Empty:continue
  if l is None:raise RuntimeError('native EOF')
  v=json.loads(l)
  if v.get('id')==i and('result'in v or'error'in v):
   if'error'in v:save('RPC_ERROR_'+str(i)+'.json',v);raise RuntimeError(m+' error; response saved')
   return v['result']
  notice(v)
 raise TimeoutError(m)
try:
 rpc('initialize',{'clientInfo':{'name':'rh_w1_finite_role','version':'1'},'capabilities':{'experimentalApi':True}});send({'method':'initialized','params':{}})
 cfg=rpc('config/read',{'includeLayers':False,'cwd':str(W)}).get('config',{})
 gate={'at':now(),'features':{k:cfg.get('features',{}).get(k)for k in['multi_agent','multi_agent_v2']},'agents_enabled':cfg.get('agents',{}).get('enabled'),'model':cfg.get('model'),'effort':cfg.get('model_reasoning_effort'),'mcp':{k:cfg.get('mcp_servers',{}).get('reasoning_agent',{}).get(k)for k in ['args','cwd','disabled_tools']},'approval_policy':cfg.get('approval_policy'),'approvals_reviewer':cfg.get('approvals_reviewer')}
 save('CAPABILITY_GATE.json',gate)
 assert gate['features']=={'multi_agent':False,'multi_agent_v2':False}and gate['agents_enabled']is False
 assert gate['model']=='gpt-6-astra'and gate['effort']=='ultra'
 assert 'verify_proof_service'in(gate['mcp']['disabled_tools']or[])
 r=rpc('thread/start',{'cwd':str(W),'model':'gpt-6-astra','serviceTier':'priority','allowProviderModelFallback':False,'config':ov})
 tid=r['thread']['id'];assert r.get('model')=='gpt-6-astra'and r.get('reasoningEffort')=='ultra'
 save('THREAD_START.json',{'at':now(),'thread_id':tid,**{k:r.get(k)for k in['model','modelProvider','serviceTier','cwd','approvalPolicy','sandbox','reasoningEffort']},'backend_response_attestation':'UNKNOWN'})
 prompt=(W/'input/ACTUAL_DISPATCH_STAGED_002.md').read_text(encoding='utf8')
 req={'threadId':tid,'model':'gpt-6-astra','effort':'ultra','serviceTier':'priority','input':[{'type':'text','text':prompt}]}
 save('ACTUAL_DISPATCH.json',{'at':now(),'method':'turn/start','params':req,'prompt_sha256':hashlib.sha256(prompt.encode()).hexdigest()})
 r=rpc('turn/start',req);turn=r['turn']['id'];save('TURN_START.json',{'at':now(),'result':r})
 print(json.dumps({'role':role,'status':'ACTIVE','thread_id':tid,'turn_id':turn,'pid':p.pid}),flush=True)
 last=0
 while not done:
  try:l=q.get(timeout=1)
  except queue.Empty:l=''
  if l is None:raise RuntimeError('native EOF during reading')
  if l:notice(json.loads(l))
  if time.monotonic()-last>30:
   save('OBSERVED_STATE.json',{'at':now(),'role':role,'thread_id':tid,'turn_id':turn,'status':'RETURNED'if done else'IN_FLIGHT','native_verifications_inflight':0,'no_auto_continuation':True});last=time.monotonic()
  if(C/'STOP_REQUEST.json').exists()and not done:
   rr=rpc('turn/interrupt',{'threadId':tid,'turnId':turn});save('INTERRUPT_RETURN.json',{'at':now(),'result':rr});break
except Exception as e:
 save('CONTROLLER_ERROR.json',{'at':now(),'error':repr(e),'thread_id':tid,'turn_id':turn})
 print(json.dumps({'role':role,'status':'FAILED','error':repr(e)}),flush=True)
finally:
 try:p.stdin.close();p.wait(timeout=30)
 except Exception:pass
 save('CLOSE.json',{'at':now(),'role':role,'thread_id':tid,'turn_id':turn,'native_return_observed':done,'native_exit':p.poll(),'controller_exit':'ending; own job closes only own descendants'})
 print(json.dumps({'role':role,'returned':done,'native_exit':p.poll()}),flush=True)

