from pathlib import Path
from datetime import datetime,timezone
import subprocess,threading,queue,json,time,hashlib,os
from hard_stop_watchdog import process_time
R=Path(__file__).resolve().parents[1];K=json.loads((R/'RUN_CONTRACT.json').read_bytes());G=Path(K['native_workspace']);C=R/'runtime/controller_recovery_004';C.mkdir();O=G/'results/c143'; PUB=O/'ops_recovery_004';PUB.mkdir(exist_ok=True)
now=lambda:datetime.now(timezone.utc).isoformat()
def save(n,v):
 raw=json.dumps(v,ensure_ascii=False,indent=2)+'\n';(C/n).write_text(raw,encoding='utf8')
 if n not in ('CONTROLLER_ERROR.json',):
  (PUB/(n+'.md')).write_text('# Native recovery record: '+n+'\n\n```json\n'+raw+'```\n',encoding='utf8')
def log(n,v):
 with (C/n).open('a',encoding='utf-8') as f:f.write(json.dumps(v,ensure_ascii=False)+'\n')
 if n in ('RPC_REQUESTS_SAFE.jsonl','TURN_EVENTS.jsonl','QUOTA_LEDGER.jsonl','START_RETURNS.jsonl','METER_CONFIRMATIONS.jsonl','SERVER_REQUESTS.jsonl'):
  with (PUB/(n+'.md')).open('a',encoding='utf8') as f:f.write('\n```json\n'+json.dumps(v,ensure_ascii=False)+'\n```\n')
cmd=['C:/Users/dell/AppData/Local/OpenAI/Codex/bin/9614f1d9b40d9c4f/codex.exe','app-server','--stdio']
p=subprocess.Popen(cmd,cwd=G,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,encoding='utf-8');q=queue.Queue();seq=0;tid=None;turn=None;done=False;stop=False;lastquota=0;laststate=0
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
  log('SERVER_REQUESTS.jsonl',{'at':now(),'method':method,'id':v['id'],'action':'NO_PERMISSION_ESCALATION'})
  if 'requestApproval' in method:send({'id':v['id'],'result':{'decision':'decline'}})
  else:send({'id':v['id'],'error':{'code':-32601,'message':'Unsupported client action; preserve refusal'}})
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
 try:r=rpc('account/rateLimits/read',{})
 except RuntimeError as e:
  if str(e)!='RPC timeout account/rateLimits/read':raise
  log('METER_CONFIRMATIONS.jsonl',{'at':now(),'event':'readonly_quota_transport_timeout','action':'one immediate read-only confirmation with unchanged timeout; no model request, reset, paid fallback or permission bypass'})
  r=rpc('account/rateLimits/read',{})
 lim=(r.get('rateLimitsByLimitId') or {}).get('codex') or r['rateLimits'];w=lim.get('primary')
 if not w or w.get('windowDurationMins')!=10080:raise RuntimeError('QUOTA_UNKNOWN')
 v={'at':now(),'remaining_percent':max(0,100-w['usedPercent']),'resets_at':w.get('resetsAt'),'ordinary_usage_allowed':r.get('ordinaryUsageAllowed'),'no_consumption_target':True}
 save('LATEST_QUOTA.json',v);log('QUOTA_LEDGER.jsonl',v);lastquota=time.monotonic();return v
def stop_owned(reason):
 global stop,turn
 stop=True
 if turn:
  rr=rpc('turn/interrupt',{'threadId':tid,'turnId':turn});save('INTERRUPT_RETURN.json',{'at':now(),'response':rr,'provider_cancellation':'UNKNOWN'})
 save('STOP_EVIDENCE.json',{'at':now(),'reason':reason,'thread_id':tid,'known_turn_id':turn,'old_goal_mutated':False,'new_goal_created':False,'provider_cancellation':'UNKNOWN','no_next_round':True})
def owned_live(proc):
 current=process_time(proc['pid'])
 if current is None or current!=proc['creation_time_100ns']:return False
 import ctypes
 from ctypes import wintypes
 k=ctypes.WinDLL('kernel32',use_last_error=True)
 k.OpenProcess.argtypes=[wintypes.DWORD,wintypes.BOOL,wintypes.DWORD];k.OpenProcess.restype=wintypes.HANDLE
 k.GetExitCodeProcess.argtypes=[wintypes.HANDLE,ctypes.POINTER(wintypes.DWORD)];k.CloseHandle.argtypes=[wintypes.HANDLE]
 h=k.OpenProcess(0x1000,False,proc['pid']);assert h,'Unable to query owned process liveness'
 try:
  code=wintypes.DWORD();assert k.GetExitCodeProcess(h,ctypes.byref(code)),'Owned process exit status UNKNOWN'
  log('OWNED_LIVENESS.jsonl',{'at':now(),'pid':proc['pid'],'creation':current,'exit_code':code.value,'still_active':code.value==259})
  return code.value==259
 finally:k.CloseHandle(h)

def start(promptfile):
 global turn,done
 assert not (R/'runtime/STOP_NOW.json').exists() and not (R/'runtime/STOP_LONG_DISPATCH.json').exists()
 assert datetime.now(timezone.utc)<datetime.fromisoformat(K['hard_end_utc'])
 ready=json.loads((R/'runtime/watchdog/READY.json').read_bytes());hb=json.loads((R/'runtime/watchdog/HEARTBEAT.json').read_bytes())
 assert ready['activation_id']==K['run_id'] and ready['hard_end_utc']==K['hard_end_utc']
 assert process_time(ready['pid'])==ready['creation_time_100ns']
 assert (datetime.now(timezone.utc)-datetime.fromisoformat(hb['at'])).total_seconds()<15
 assert turn is None
 prompt=(R/promptfile).read_text(encoding='utf-8');r=rpc('turn/start',{'threadId':tid,'model':'gpt-6-astra','effort':'ultra','serviceTier':'priority','input':[{'type':'text','text':prompt}]});turn=r['turn']['id'];done=False
 log('START_RETURNS.jsonl',{'at':now(),'thread_id':tid,'turn':{k:r['turn'].get(k) for k in ('id','status','error')},'prompt_file':promptfile,'prompt_sha256':hashlib.sha256(prompt.encode()).hexdigest()})
try:
 rpc('initialize',{'clientInfo':{'name':'rethlas_c143_finite_controller','version':'1.0'},'capabilities':{'experimentalApi':True}});send({'method':'initialized','params':{}})
 old=rpc('thread/goal/get',{'threadId':K['old_topology_goal']});g=old.get('goal',{});assert g.get('status')=='paused'
 save('OLD_GOAL_BEFORE_METADATA.json',{'at':now(),'thread_id':K['old_topology_goal'],**{k:g.get(k) for k in ('status','createdAt','updatedAt','tokensUsed')},'objective_sha256':hashlib.sha256(g.get('objective','').encode()).hexdigest()})
 tr=rpc('thread/read',{'threadId':K['old_topology_goal'],'includeTurns':False});t=tr.get('thread',{});save('OLD_THREAD_METADATA.json',{'at':now(),**{k:t.get(k) for k in ('id','status','cwd')}})
 qr=quota();assert qr['remaining_percent']>K['quota_stop_remaining_percent'] and qr['ordinary_usage_allowed'] is not False
 assert not (R/'publication/FINAL_ARCHIVE_DONE.json').exists()
 assert not (R/'runtime/watchdog/HARD_STOP_RESULT.json').exists()
 regpath=R/'runtime/ROLE_REGISTRY.json'; registry=json.loads(regpath.read_bytes())
 assert registry['activation_id']==K['run_id'] and registry['native_verifications_inflight']==0
 authors=[x for x in registry['roles'] if x['role']=='author']; assert len(authors)==1
 role=authors[0]; tid=role['thread_id'];assert tid=='01a14290-ab93-7aa1-bce9-c3f8bd9f5060' and role['state'] in ('stopped','UNKNOWN')
 assert all(not owned_live(x) for x in role['owned_processes'])
 state=rpc('thread/read',{'threadId':tid,'includeTurns':True})['thread']
 assert state['id']==tid and Path(state['cwd'])==G
 assert state['turns'][-1]['status']=='interrupted' and state['turns'][-1]['id']=='01a143b0-b296-7261-8dca-dfc362264821'
 assert qr['resets_at']==K['week_resets_at']
 save('RECOVERY_BINDING.json',{'at':now(),'activation_id':K['run_id'],'thread_id':tid,'prior_turn_id':state['turns'][-1]['id'],'prior_status':'interrupted','T0_utc':K['T0_utc'],'hard_end_utc':K['hard_end_utc'],'new_activation':False,'goal_resumed':False,'same_week_confirmed':True})
 out=rpc('thread/resume',{'threadId':tid,'model':'gpt-6-astra','serviceTier':'priority','cwd':str(G),'config':{'model_reasoning_effort':'ultra'}})
 t=out['thread'];assert t['id']==tid
 assert out.get('model')=='gpt-6-astra' and out.get('reasoningEffort')=='ultra'
 role['state']='active';role['owned_processes'].append({'pid':p.pid,'creation_time_100ns':process_time(p.pid),'kind':'owned_author_app_server_recovery_004'})
 role['recovery_count']=2
 regpath.write_text(json.dumps(registry,indent=2)+'\n',encoding='utf8')
 safe={k:out.get(k) for k in ('model','modelProvider','serviceTier','cwd','approvalPolicy','sandbox','reasoningEffort')};safe['thread']={k:t.get(k) for k in ('id','status','cwd','modelProvider')}
 save('ACTUAL_THREAD_RESUME_PUBLIC.json',safe)
 start('ACTUAL_RECOVERY_PROMPT_004.txt')
 print(json.dumps({'state':'C143_SAME_ACTIVATION_RESUMED','thread_id':tid,'turn_id':turn,'T0_utc':K['T0_utc'],'hard_end_utc':K['hard_end_utc'],'requested_model':'gpt-6-astra','requested_effort':'ultra','requested_tier':'priority'}),flush=True)
 seen={f.name for f in (R/'runtime/commands').glob('*.json')}
 while not stop:
  try:
   line=q.get(timeout=.25)
   if line is None:raise RuntimeError('app-server EOF')
   notice(json.loads(line))
  except queue.Empty:pass
  if (R/'runtime/STOP_NOW.json').exists():stop_owned('NONMODEL_STOP_GATE');break
  if datetime.now(timezone.utc)>=datetime.fromisoformat(K['hard_end_utc']):stop_owned('HARD_END');break
  if time.monotonic()-lastquota>300:
   qr=quota()
   if qr['resets_at']!=K['week_resets_at']:
    first=qr; qr=quota()
    log('METER_CONFIRMATIONS.jsonl',{'at':now(),'first':first,'confirmation':qr,'same_original_epoch_on_confirmation':qr['resets_at']==K['week_resets_at'],'policy':'read-only immediate confirmation; no reset, no new period, no threshold change'})
   if qr['remaining_percent']<=K['quota_stop_remaining_percent'] or qr['ordinary_usage_allowed'] is False or qr['resets_at']!=K['week_resets_at']:stop_owned('CONFIRMED_RESOURCE_OR_EPOCH_BOUNDARY');break
  if time.monotonic()-laststate>30:
   save('LIVE_STATUS.json',{'at':now(),'thread_id':tid,'turn_id':turn,'main_returned':done,'old_goal_unchanged':True});laststate=time.monotonic()
  for f in sorted((R/'runtime/commands').glob('*.json')) if (R/'runtime/commands').exists() else []:
   if f.name in seen:continue
   seen.add(f.name);x=json.loads(f.read_bytes())
   if x['action']=='stop':stop_owned(x['reason']);break
   if x['action']=='steer':
    assert turn;v=rpc('turn/steer',{'threadId':tid,'expectedTurnId':turn,'input':[{'type':'text','text':x['text']}]});save('STEER_'+f.stem+'.json',{'at':now(),'return':v})
   if x['action']=='continue':
    assert datetime.now(timezone.utc)<datetime.fromisoformat(K['research_cutoff_utc']);start(x['prompt_file'])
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
  regpath.write_text(json.dumps(reg,indent=2)+'\n',encoding='utf8')
 p.stdin.close()
 try:p.wait(timeout=20);save('PROCESS_EXIT.json',{'at':now(),'pid':p.pid,'exit_code':p.returncode})
 except subprocess.TimeoutExpired:save('PROCESS_REMAINS.json',{'at':now(),'pid':p.pid,'not_killed':True,'status':'UNKNOWN'})
