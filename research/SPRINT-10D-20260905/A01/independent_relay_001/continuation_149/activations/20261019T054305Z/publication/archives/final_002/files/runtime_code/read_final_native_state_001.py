"""C149-only owned-process audit and readonly old Goal observation. No model call."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,subprocess,threading,queue,time,os
from hard_stop_watchdog import process_time

R=Path('\\\\?\\'+str(Path(__file__).resolve().parents[1]));C=R/'runtime/controller'
K=json.loads((R/'RUN_CONTRACT.json').read_bytes())
now=lambda:datetime.now(timezone.utc).isoformat()
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
registry=json.loads((R/'runtime/ROLE_REGISTRY.json').read_bytes())
assert registry['activation_id']==K['run_id']
assert registry['native_verifications_inflight']==0
assert all(x['state'] in ('completed','stopped','closed') for x in registry['roles'])
checks=[]
for role in registry['roles']:
    for x in role.get('owned_processes',[]):
        actual=process_time(x['pid']);matching=actual==x['creation_time_100ns']
        checks.append({**x,'role':role['role'],'observed_creation_time_100ns':actual,'same_owned_process_alive':matching})
assert not any(x['same_owned_process_alive'] for x in checks),'C149 owned model process still alive'
save(R/'runtime/FINAL_PROCESS_STATE.json',{'at':now(),'activation_id':K['run_id'],'registered_model_processes':checks,'all_registered_model_processes_closed':True,'native_verifications_inflight':0,'provider_internal_cancellation':'UNKNOWN','other_projects_inspected_or_managed':False})

cmd=['C:/Users/dell/AppData/Local/OpenAI/Codex/bin/896a0166b774037a/codex.exe','app-server','--stdio']
p=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,encoding='utf8',cwd=str(R/'native/generation'),creationflags=subprocess.CREATE_NO_WINDOW)
save(C/'READONLY_HELPER_START.json',{'at':now(),'pid':p.pid,'creation_time_100ns':process_time(p.pid),'argv':cmd,'model_calls':0,'scope':'readonly exact old topology Goal and C149 native thread; no other project'})
q=queue.Queue()
def reader():
    for line in p.stdout:q.put(line)
    q.put(None)
threading.Thread(target=reader,daemon=True).start();seq=0
def send(x):p.stdin.write(json.dumps(x,ensure_ascii=False)+'\n');p.stdin.flush()
def rpc(method,params):
    global seq
    seq+=1;id=seq;send({'id':id,'method':method,'params':params});end=time.monotonic()+20
    while time.monotonic()<end:
        try:line=q.get(timeout=.25)
        except queue.Empty:continue
        if line is None:raise RuntimeError('READONLY_APP_SERVER_EOF')
        v=json.loads(line)
        if v.get('id')==id:
            if 'error' in v:raise RuntimeError('READONLY_RPC_ERROR_'+method)
            if 'result' in v:return v['result']
    raise RuntimeError('READONLY_RPC_TIMEOUT_'+method)
result={'at':now(),'activation_id':K['run_id'],'model_calls':0,'goal_mutations':0,'old_goal_status':'UNKNOWN','author_processes_closed':True}
try:
    rpc('initialize',{'clientInfo':{'name':'rethlas_c149_readonly_closeout','version':'1.0'},'capabilities':{'experimentalApi':True}});send({'method':'initialized','params':{}})
    goal=rpc('thread/goal/get',{'threadId':K['old_topology_goal']}).get('goal') or {}
    meta={'at':now(),'thread_id':K['old_topology_goal'],**{k:goal.get(k) for k in ('status','createdAt','updatedAt','tokensUsed')},'objective_sha256':hashlib.sha256(goal.get('objective','').encode()).hexdigest(),'read_only':True,'restored':False}
    before=json.loads((C/'OLD_GOAL_BEFORE_METADATA.json').read_bytes())
    meta['same_objective_hash']=meta['objective_sha256']==before['objective_sha256']
    meta['same_updatedAt']=meta['updatedAt']==before['updatedAt']
    save(R/'runtime/OLD_GOAL_FINAL_READONLY.json',meta);save(C/'OLD_GOAL_AFTER_METADATA.json',meta)
    result['old_goal_status']=goal.get('status','UNKNOWN')
    result['old_goal_last_observed_at']=meta['at']
    for label,tid in [('OLD_THREAD_FINAL_METADATA.json',K['old_topology_goal']),('CURRENT_THREAD_FINAL_METADATA.json','01a152b4-831b-7492-ae82-370d5faf2357')]:
        tr=rpc('thread/read',{'threadId':tid,'includeTurns':False}).get('thread',{})
        save(C/label,{'at':now(),**{k:tr.get(k) for k in ('id','status','cwd','modelProvider')},'include_turns':False,'model_calls':0})
    rate=rpc('account/rateLimits/read',{})
    lim=(rate.get('rateLimitsByLimitId') or {}).get('codex') or rate.get('rateLimits') or {}
    window=lim.get('primary') or {}
    result['quota_observed']={'at':now(),'remaining_percent':max(0,100-window['usedPercent']) if window.get('windowDurationMins')==10080 and window.get('usedPercent') is not None else 'UNKNOWN','resets_at':window.get('resetsAt'),'ordinary_usage_allowed':rate.get('ordinaryUsageAllowed'),'no_reset_or_purchase':True}
except Exception as e:
    result['readonly_error']=str(e)
    result['pause_pending']=result['old_goal_status']=='UNKNOWN'
finally:
    p.stdin.close()
    try:p.wait(timeout=15)
    except subprocess.TimeoutExpired:
        # Only this newly created nonmodel observer subprocess.
        p.terminate();p.wait(timeout=10)
    save(C/'READONLY_HELPER_PROCESS_EXIT.json',{'at':now(),'pid':p.pid,'exit_code':p.returncode,'model_calls':0})
    result['finished_at']=now();save(C/'READONLY_FINAL_BINDING.json',result)
print(json.dumps(result,ensure_ascii=False))
