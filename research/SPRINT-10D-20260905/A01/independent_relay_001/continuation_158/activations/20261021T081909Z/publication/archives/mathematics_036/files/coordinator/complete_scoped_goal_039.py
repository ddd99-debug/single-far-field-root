"""Complete only C158 through the supported native API after actual review and two readbacks."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,subprocess,threading,queue,time,importlib.util
A=Path(__file__).resolve().parents[1];R=A/'runtime';P=A/'publication';C=A/'coordinator'
D=C/'goal_completion_001';tid='01a15d91-84b5-7412-9695-2251e97f48f3'
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):p.write_bytes((json.dumps(v,ensure_ascii=False,indent=2)+'\n').encode())
assert not D.exists(),'Reconcile any existing mutation; never blind retry.'
acc=json.loads((C/'accepted_math_001/ACCEPTANCE.json').read_bytes())
assert acc['native_verdict']=='correct' and acc['A158_full_scope_accepted'] is True
assert acc['evidence_grade']=='CERTIFIED_NUMERIC'
readbacks={}
for label in ('mathematics_036','terminal_receipt_037'):
 p=P/'snapshots'/label/'REMOTE_READBACK.json';b=p.read_bytes();v=json.loads(b)
 assert v['all_new_paths_raw_equal'] and all(x['raw_equal'] for x in v['files'])
 pub=json.loads((p.parent/'PUBLISHED.json').read_bytes())
 assert pub['protected_write_requests']==0 and pub['main_before']==pub['main_after'] and pub['pr91_before']==pub['pr91_after']
 assert pub['local_before']==pub['local_after'] and pub['commit']==v['commit']
 readbacks[label]=dict(commit=v['commit'],file=str(p),sha256=sha(b),new_paths=len(v['files']))
assert readbacks['mathematics_036']['commit']!=readbacks['terminal_receipt_037']['commit']
assert json.loads((P/'LAST_PUBLICATION.json').read_bytes())['commit']==readbacks['terminal_receipt_037']['commit']
reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes())
assert reg['activation_id']=='C158_20261021T081909Z' and reg['native_verifications_inflight']==0
spec=importlib.util.spec_from_file_location('c158_guard039',R/'process_identity_016.py')
guard=importlib.util.module_from_spec(spec);spec.loader.exec_module(guard)
for role in reg['roles']:
 assert role['state'] in ('completed','stopped','not_started')
 for p in role.get('owned_processes',[]):assert guard.process_time(p['pid'])!=p['creation_time_100ns']
hist=json.loads((A/'native/generation/results/c158/OWNED_COMPUTATIONS.json').read_bytes())['history']
ended={(x['process']['pid'],x['process']['creation_time_100ns']) for x in hist if x['event']=='finished'}
for x in hist:
 if x['event']=='started':
  p=x['process'];assert (p['pid'],p['creation_time_100ns']) in ended
  assert guard.process_time(p['pid'])!=p['creation_time_100ns']
D.mkdir()
save(D/'COMPLETION_PRECONDITIONS.json',dict(at=now(),activation_id=reg['activation_id'],
 accepted_math_sha256=sha((C/'accepted_math_001/ACCEPTANCE.json').read_bytes()),
 readbacks=readbacks,owned_roles_and_computations_settled=True,native_inflight=0,model_requests=0))
exe='C:/Users/dell/AppData/Local/OpenAI/Codex/bin/6257d9e8f63c0f2b/codex.exe'
p=subprocess.Popen([exe,'app-server','--stdio'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,
 text=True,encoding='utf8',cwd=A,creationflags=subprocess.CREATE_NO_WINDOW)
save(D/'CLIENT_IDENTITY.json',dict(at=now(),pid=p.pid,creation_time_100ns=guard.process_time(p.pid),kind='owned_nonmodel_goal_api_client',model_requests=0))
q=queue.Queue()
def reader():
 for line in p.stdout:q.put(line)
 q.put(None)
threading.Thread(target=reader,daemon=True).start()
def rpc(i,m,params):
 p.stdin.write(json.dumps(dict(id=i,method=m,params=params))+'\n');p.stdin.flush();end=time.monotonic()+30
 while time.monotonic()<end:
  try:line=q.get(timeout=.2)
  except queue.Empty:continue
  assert line is not None
  v=json.loads(line)
  if v.get('id')==i:return v
 raise TimeoutError(m)
try:
 ini=rpc(1,'initialize',dict(clientInfo=dict(name='c158_goal_completion',version='1'),capabilities=dict(experimentalApi=True)))
 assert 'error' not in ini;p.stdin.write('{"method":"initialized","params":{}}\n');p.stdin.flush()
 before=rpc(2,'thread/goal/get',dict(threadId=tid));save(D/'BEFORE.json',dict(at=now(),actual_return=before))
 expected=json.loads((R/'controller002/BEFORE_CLOSE_GOAL.json').read_bytes())['return']['goal']['objective']
 g=before['result']['goal'];assert g['threadId']==tid and g['status']=='active' and g['objective']==expected
 protected={}
 for i,old in enumerate(('01a15c73-b2bc-7573-8dbe-d658bcae0b6c','01a0fb2c-a632-7ac3-bb69-45d6ec7d9611','01a080e3-282a-72b1-9b37-66bc1ef76205'),3):
  z=rpc(i,'thread/goal/get',dict(threadId=old))['result']['goal'];protected[old]={k:z.get(k) for k in ('threadId','status')}
 assert protected['01a15c73-b2bc-7573-8dbe-d658bcae0b6c']['status']=='complete'
 assert all(protected[x]['status']=='paused' for x in protected if x!='01a15c73-b2bc-7573-8dbe-d658bcae0b6c')
 save(D/'PROTECTED_GOALS_READONLY.json',dict(at=now(),goals=protected,mutations=0))
 params=dict(threadId=tid,status='complete',origin='automatic')
 save(D/'REQUEST.json',dict(at=now(),method='thread/goal/set',params=params,authorization='C158 task94c1846 and user execute instruction; accepted complete A158 plus required readbacks',database_edits=0))
 actual=rpc(6,'thread/goal/set',params);save(D/'ACTUAL_RETURN.json',dict(at=now(),actual_return=actual));assert 'error' not in actual
 after=rpc(7,'thread/goal/get',dict(threadId=tid));save(D/'READBACK.json',dict(at=now(),actual_return=after))
 z=after['result']['goal'];assert z['threadId']==tid and z['status']=='complete' and z['objective']==expected
 tr=rpc(8,'thread/read',dict(threadId=tid,includeTurns=False))['result']['thread']
 save(D/'THREAD_STATE.json',dict(at=now(),thread={k:tr.get(k) for k in ('id','status','cwd','updatedAt')},thread_resumed=False,model_requests=0))
 qr=rpc(9,'account/rateLimits/read',{})['result'];lim=(qr.get('rateLimitsByLimitId') or {}).get('codex') or qr.get('rateLimits') or {}
 windows=[lim.get('primary'),lim.get('secondary')];w=next((x for x in windows if x and x.get('windowDurationMins')==10080),None)
 save(D/'QUOTA.json',dict(at=now(),weekly_window=w,remaining_percent=max(0,100-w['usedPercent']) if w else None,
 ordinary_usage_allowed=qr.get('ordinaryUsageAllowed'),account_usage_attribution='UNKNOWN',quota_consumption_target=False))
 save(D/'FINAL_STATE.json',dict(at=now(),activation_id=reg['activation_id'],goal_id=tid,status='complete',
 mathematical_status='COMPLETED_CERTIFIED_NUMERIC',A158='PROVED_UNDER_EXPLICIT_ARITHMETIC_PREMISES',
 all_positive_frequency='UNRESOLVED',arbitrary_incident_direction='UNRESOLVED',T_QN='UNRESOLVED',general_CB='UNRESOLVED',
 Xi_interval='UNCHANGED',native_inflight=0,owned_research_settled=True,C159_started=False,protected_goals_readonly=protected,
 model_requests=0,completion_ack_archive_pending=True))
 print(json.dumps(dict(goal_id=tid,status=z['status'],native_inflight=0,C159_started=False)))
except BaseException as e:
 save(D/'FAILURE.json',dict(at=now(),error=repr(e),blind_retry=False,required_action='Read-only reconciliation; no fictitious completion'));raise
finally:
 p.stdin.close();p.wait(timeout=20)
 save(D/'CLIENT_EXIT.json',dict(at=now(),pid=p.pid,exit_code=p.returncode,model_requests=0))
