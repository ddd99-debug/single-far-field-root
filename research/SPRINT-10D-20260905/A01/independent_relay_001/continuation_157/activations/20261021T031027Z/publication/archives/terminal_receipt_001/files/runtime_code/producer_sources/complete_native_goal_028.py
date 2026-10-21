"""Complete only the real C157 Goal, after accepted math + separate receipt readbacks.
No research request, thread resume, shared config, direct database edit or old Goal mutation.
"""
from pathlib import Path
from datetime import datetime,timezone
import json,subprocess,threading,queue,time,hashlib,importlib.util
A=Path(__file__).resolve().parents[2];R=A/'runtime';P=A/'publication';C=A/'coordinator'
D=C/'goal_completion_001';tid='01a15c73-b2bc-7573-8dbe-d658bcae0b6c'
assert not D.exists(),'Never repeat a potentially completed Goal mutation.'
sha=lambda b:hashlib.sha256(b).hexdigest()
now=lambda:datetime.now(timezone.utc).isoformat()
def save(p,v):p.write_bytes((json.dumps(v,ensure_ascii=False,indent=2)+'\n').encode())
acc=json.loads((C/'accepted_math_001/ACCEPTANCE.json').read_bytes())
assert acc['native_verdict']=='correct' and acc['evidence_grade']=='CERTIFIED_NUMERIC'
readbacks={}
for label in ('mathematics_002','terminal_receipt_001'):
 f=P/'snapshots'/label/'REMOTE_READBACK.json';b=f.read_bytes();v=json.loads(b)
 assert v['remote_all_bytes_equal'] and all(x['exact'] for x in v['files'])
 assert v['C064_absent'] and v['PR91_preserved'] and v['local_head_index_branch_policy_preserved']
 readbacks[label]={'file':str(f),'sha256':sha(b),'head':v['head'],'new_paths':len(v['files'])}
assert readbacks['mathematics_002']['head']!=readbacks['terminal_receipt_001']['head']
assert json.loads((P/'LAST_PUBLICATION.json').read_bytes())['head']==readbacks['terminal_receipt_001']['head']
reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes());assert reg['native_verifications_inflight']==0
assert all(x['state'] in ('stopped','completed','not_started') for x in reg['roles'])
spec=importlib.util.spec_from_file_location('guard028',R/'goal_resource_guard_003.py')
guard=importlib.util.module_from_spec(spec);spec.loader.exec_module(guard)
for role in reg['roles']:
 for proc in role['owned_processes']:assert guard.process_time(proc['pid'])!=proc['creation_time_100ns']
assert (R/'resource_guard003/CLOSED.json').exists()
D.mkdir()
for label in readbacks:
 (D/(label.upper()+'_REMOTE_READBACK.json')).write_bytes(Path(readbacks[label]['file']).read_bytes())
save(D/'COMPLETION_PRECONDITION_AUDIT.json',{'at':now(),'activation_id':reg['activation_id'],'readbacks':readbacks,'mathematics_accepted':True,'native_inflight':0,'owned_research_identities_absent':True,'goal_already_completed':False})
marker=P/'FINAL_ARCHIVE_DONE.json';assert not marker.exists()
save(marker,{'at':now(),'activation_id':reg['activation_id'],'head':readbacks['terminal_receipt_001']['head'],'mathematics_commit':readbacks['mathematics_002']['head'],'mathematics_and_independent_receipt_readback_complete':True,'goal_completion':'PENDING_SUPPORTED_API_CALL','final_completion_ack_will_be_additive':True,'model_calls':0})
arch=json.loads((R/'deadline_archive/READY.json').read_bytes())
end=time.monotonic()+20
while guard.process_time(arch['pid'])==arch['creation_time_100ns'] and time.monotonic()<end:time.sleep(.5)
assert guard.process_time(arch['pid'])!=arch['creation_time_100ns'],'Owned idle archiver has not exited.'
save(D/'OWNED_ARCHIVER_STATE.json',{'at':now(),'registered_identity':arch,'original_identity_live':False,'closed_record':json.loads((R/'deadline_archive/CLOSED.json').read_bytes()),'no_forced_termination':True})
exe=r'C:/Users/dell/AppData/Local/OpenAI/Codex/bin/896a0166b774037a/codex.exe'
p=subprocess.Popen([exe,'app-server','--stdio'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,encoding='utf8',cwd=A,creationflags=subprocess.CREATE_NO_WINDOW)
q=queue.Queue()
def read():
 for line in p.stdout:q.put(line)
 q.put(None)
threading.Thread(target=read,daemon=True).start()
def rpc(i,m,params):
 p.stdin.write(json.dumps({'id':i,'method':m,'params':params})+'\n');p.stdin.flush()
 end=time.monotonic()+30
 while time.monotonic()<end:
  try:line=q.get(timeout=.2)
  except queue.Empty:continue
  assert line is not None
  v=json.loads(line)
  if v.get('id')==i:return v
 raise TimeoutError(m)
try:
 init=rpc(1,'initialize',{'clientInfo':{'name':'c157_goal_completion','version':'1'},'capabilities':{'experimentalApi':True}})
 assert 'error' not in init
 p.stdin.write('{"method":"initialized","params":{}}\n');p.stdin.flush()
 before=rpc(2,'thread/goal/get',{'threadId':tid});save(D/'GOAL_BEFORE_READBACK.json',{'at':now(),'actual_return':before})
 goal=before['result']['goal'];expected=json.loads((R/'goal_amendment/C157_SET_REQUEST.json').read_bytes())['params']['objective']
 assert goal['threadId']==tid and goal['status']=='active' and goal['objective']==expected
 protected={}
 for i,old in enumerate(('01a0fb2c-a632-7ac3-bb69-45d6ec7d9611','01a080e3-282a-72b1-9b37-66bc1ef76205'),3):
  z=rpc(i,'thread/goal/get',{'threadId':old})['result']['goal'];protected[old]={k:z.get(k) for k in ('threadId','status')}
 save(D/'PROTECTED_GOALS_READONLY.json',{'at':now(),'goals':protected,'mutations':0})
 params={'threadId':tid,'status':'complete','origin':'automatic'}
 save(D/'GOAL_COMPLETION_REQUEST.json',{'at':now(),'method':'thread/goal/set','params':params,'authorization':'bacb482f252ff18eca4e468414f1781671df81d4; actual accepted complete scoped target and required archives','direct_database_edit':False})
 result=rpc(5,'thread/goal/set',params);save(D/'GOAL_COMPLETION_ACTUAL_RETURN.json',{'at':now(),'actual_return':result})
 assert 'error' not in result
 after=rpc(6,'thread/goal/get',{'threadId':tid});save(D/'GOAL_COMPLETION_READBACK.json',{'at':now(),'actual_return':after})
 g=after['result']['goal'];assert g['status']=='complete' and g['objective']==expected and g['threadId']==tid
 tr=rpc(7,'thread/read',{'threadId':tid,'includeTurns':False})['result']['thread']
 save(D/'FINAL_NATIVE_THREAD_STATE.json',{'at':now(),'thread':{k:tr.get(k) for k in ('id','status','cwd','updatedAt')},'thread_resumed':False,'model_requests':0})
 rate=rpc(8,'account/rateLimits/read',{})['result'];lim=(rate.get('rateLimitsByLimitId') or {}).get('codex') or rate.get('rateLimits');w=lim.get('primary') if lim else None
 save(D/'FINAL_QUOTA_STATE.json',{'at':now(),'window':w,'remaining_percent':max(0,100-w['usedPercent']) if w else None,'ordinary_usage_allowed':rate.get('ordinaryUsageAllowed'),'shared_account_usage_attribution':'UNKNOWN','consumption_target':False})
 save(D/'ACTUAL_FINAL_STATE.json',{'at':now(),'activation_id':reg['activation_id'],'goal_id':tid,'native_goal_status':'complete','mathematical_status':'COMPLETED_CERTIFIED_NUMERIC','A157':'COMPLETE_ORIGINAL_CLOSED_BOX','general_homothetic_family':'UNRESOLVED','T_QN':'UNRESOLVED','general_CB':'UNRESOLVED','native_inflight':0,'owned_research_and_controls_settled':True,'protected_goals_readonly':protected,'new_model_calls':0,'C158_started':False,'final_ack_archive_pending':True})
 print(json.dumps({'goal_id':tid,'status':g['status'],'A157':'CERTIFIED_NUMERIC','native_inflight':0,'protected_goal_states':protected}))
except BaseException as e:
 save(D/'GOAL_COMPLETION_FAILURE.json',{'at':now(),'error':repr(e),'no_blind_mutation_retry':True,'status':'RECONCILE_ACTUAL_RETURN_OR_READ_ONLY_GET'})
 raise
finally:
 p.stdin.close();p.wait(timeout=20)
 save(D/'COMPLETION_CLIENT_EXIT.json',{'at':now(),'pid':p.pid,'exit_code':p.returncode,'model_calls':0})

