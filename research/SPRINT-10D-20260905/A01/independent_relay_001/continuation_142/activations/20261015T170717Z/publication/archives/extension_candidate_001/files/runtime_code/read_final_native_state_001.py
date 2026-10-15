"""Supported read-only native state query after safe author/model closeout."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os,queue,subprocess,threading,time
A=Path(__file__).resolve().parents[1];K=json.loads((A/'RUN_CONTRACT.json').read_bytes());C=A/'runtime/controller'
assert (C/'STOP_EVIDENCE.json').exists(),'Only run after explicit safe author stop'
reg=json.loads((A/'runtime/ROLE_REGISTRY.json').read_bytes());assert reg['native_verifications_inflight']==0
assert all(r['state'] in ('completed','stopped','not_started') for r in reg['roles'])
author=next(r['thread_id'] for r in reg['roles'] if r['role']=='author')
cmd=['C:/Users/dell/AppData/Local/OpenAI/Codex/bin/9614f1d9b40d9c4f/codex.exe','app-server','--stdio']
p=subprocess.Popen(cmd,cwd=K['native_workspace'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,encoding='utf8',creationflags=0x08000000 if os.name=='nt' else 0)
Q=queue.Queue();seq=0;calls=[];now=lambda:datetime.now(timezone.utc).isoformat()
def reader():
    for line in p.stdout:Q.put(line)
    Q.put(None)
threading.Thread(target=reader,daemon=True).start()
def send(v):p.stdin.write(json.dumps(v)+'\n');p.stdin.flush()
def rpc(method,params):
    global seq
    assert method in ('initialize','thread/goal/get','thread/read','account/rateLimits/read')
    seq+=1;key=seq;calls.append({'at':now(),'method':method,'params':params})
    send({'id':key,'method':method,'params':params});end=time.monotonic()+20
    while time.monotonic()<end:
        try:line=Q.get(timeout=.1)
        except queue.Empty:continue
        if line is None:raise RuntimeError('read-only native client EOF')
        v=json.loads(line)
        if v.get('id')==key and ('result' in v or 'error' in v):
            if 'error' in v:raise RuntimeError('read-only RPC error '+method+': '+str(v['error']))
            return v['result']
        if 'id' in v and v.get('method'):
            send({'id':v['id'],'error':{'code':-32601,'message':'Read-only client; no interactive or approval action'}})
    raise RuntimeError('read-only native RPC timeout '+method)
def save(name,v):(C/name).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
try:
    rpc('initialize',{'clientInfo':{'name':'rethlas_c142_final_readonly','version':'1.0'},'capabilities':{'experimentalApi':True}})
    send({'method':'initialized','params':{}})
    g=rpc('thread/goal/get',{'threadId':K['old_topology_goal']}).get('goal',{})
    before=json.loads((C/'OLD_GOAL_BEFORE_METADATA.json').read_bytes())
    h=hashlib.sha256(g.get('objective','').encode()).hexdigest()
    goal={'at':now(),'thread_id':K['old_topology_goal'],**{k:g.get(k) for k in ('status','createdAt','updatedAt','tokensUsed','elapsedSeconds')},'objective_sha256':h,'same_objective_hash_as_before':h==before['objective_sha256'],'source_method':'supported thread/goal/get','goal_mutated':False}
    save('OLD_GOAL_AFTER_METADATA.json',goal)
    t=rpc('thread/read',{'threadId':author,'includeTurns':False}).get('thread',{})
    save('CURRENT_THREAD_FINAL_METADATA.json',{'at':now(),**{k:t.get(k) for k in ('id','status','cwd','modelProvider','createdAt','updatedAt')},'source_method':'supported thread/read includeTurns=false','thread_resumed':False})
    r=rpc('account/rateLimits/read',{});lim=(r.get('rateLimitsByLimitId') or {}).get('codex') or r.get('rateLimits',{});w=lim.get('primary',{})
    if w.get('windowDurationMins')==10080:
        save('LATEST_QUOTA.json',{'at':now(),'remaining_percent':max(0,100-w['usedPercent']),'resets_at':w.get('resetsAt'),'ordinary_usage_allowed':r.get('ordinaryUsageAllowed'),'no_consumption_target':True,'shared_account_not_run_attribution':True})
    print(json.dumps({'old_goal_status':g.get('status'),'same_old_objective':goal['same_objective_hash_as_before'],'author_thread':t.get('id'),'author_status':t.get('status'),'no_model_request':True}),flush=True)
except Exception as exc:
    save('FINAL_READ_ERROR.json',{'at':now(),'error_type':type(exc).__name__,'error':str(exc),'no_state_change_attempted':True});raise
finally:
    p.stdin.close();terminated=False
    try:p.wait(timeout=15)
    except subprocess.TimeoutExpired:
        p.terminate();terminated=True;p.wait(timeout=10)
    save('READONLY_FINAL_BINDING.json',{'at':now(),'pid':p.pid,'exit_code':p.returncode,'owned_readonly_client_terminated_after_EOF_timeout':terminated,'methods':calls,'model_requests':0,'goal_mutations':0,'threads_created':0,'existing_services_restarted':False,'full_transcripts_exported':False})
