from pathlib import Path
from datetime import datetime,timezone
import subprocess,threading,queue,json,time,hashlib,os
from hard_stop_watchdog import process_time
R=Path(__file__).resolve().parents[1];K=json.loads((R/'RUN_CONTRACT.json').read_bytes());G=Path(K['native_workspace']);C=R/'runtime/controller';C.mkdir();O=G/'results/c143'
now=lambda:datetime.now(timezone.utc).isoformat()
def save(n,v):(C/n).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def log(n,v):
 with (C/n).open('a',encoding='utf-8') as f:f.write(json.dumps(v,ensure_ascii=False)+'\n')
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
 r=rpc('account/rateLimits/read',{});lim=(r.get('rateLimitsByLimitId') or {}).get('codex') or r['rateLimits'];w=lim.get('primary')
 if not w or w.get('windowDurationMins')!=10080:raise RuntimeError('QUOTA_UNKNOWN')
 v={'at':now(),'remaining_percent':max(0,100-w['usedPercent']),'resets_at':w.get('resetsAt'),'ordinary_usage_allowed':r.get('ordinaryUsageAllowed'),'no_consumption_target':True}
 save('LATEST_QUOTA.json',v);log('QUOTA_LEDGER.jsonl',v);lastquota=time.monotonic();return v
def stop_owned(reason):
 global stop,turn
 stop=True
 if turn:
  rr=rpc('turn/interrupt',{'threadId':tid,'turnId':turn});save('INTERRUPT_RETURN.json',{'at':now(),'response':rr,'provider_cancellation':'UNKNOWN'})
 save('STOP_EVIDENCE.json',{'at':now(),'reason':reason,'thread_id':tid,'known_turn_id':turn,'old_goal_mutated':False,'new_goal_created':False,'provider_cancellation':'UNKNOWN','no_next_round':True})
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
 out=rpc('thread/start',{'model':'gpt-6-astra','serviceTier':'priority','cwd':str(G),'allowProviderModelFallback':False,'config':{'model_reasoning_effort':'ultra'},'experimentalRawEvents':False})
 t=out['thread'];tid=t['id'];registry={'activation_id':K['run_id'],'hard_end_utc':K['hard_end_utc'],'native_verifications_inflight':0,'roles':[{'role':'author','thread_id':tid,'state':'active','owned_processes':[{'pid':p.pid,'creation_time_100ns':process_time(p.pid),'kind':'owned_author_app_server'}]}]};(R/'runtime/ROLE_REGISTRY.json').write_text(json.dumps(registry,indent=2)+'\n',encoding='utf8');safe={k:out.get(k) for k in ('model','modelProvider','serviceTier','cwd','approvalPolicy','sandbox','reasoningEffort')};safe['thread']={k:t.get(k) for k in ('id','status','cwd','modelProvider')};save('ACTUAL_THREAD_START_PUBLIC.json',safe)
 start('ACTUAL_MAIN_PROMPT.txt');print(json.dumps({'state':'C143_RESEARCH_STARTED','new_native_thread':tid,'old_goal_status':g.get('status'),'turn_id':turn,'requested_model':'gpt-6-astra','requested_effort':'ultra','requested_tier':'priority'}),flush=True)
 seen=set()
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
   if qr['remaining_percent']<=K['quota_stop_remaining_percent'] or qr['ordinary_usage_allowed'] is False or qr['resets_at']!=K['week_resets_at']:stop_owned('RESOURCE_OR_EPOCH_BOUNDARY');break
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
