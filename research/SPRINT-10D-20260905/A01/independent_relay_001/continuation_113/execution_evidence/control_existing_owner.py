"""Supported Goal control only for a math turn dispatched to its existing owner.
No thread/resume, turn/start, model test or service/config/database modification.
"""
from pathlib import Path
from datetime import datetime,timezone
import json,subprocess,threading,queue,time,os
A=Path(__file__).resolve().parents[1];R=A.parent;G=R/'continuation_097/native/generation';P=G/'results/c018_topology/T018'
E=A/'runtime/native_execution_001';N='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';O='01a080e3-282a-72b1-9b37-66bc1ef76205'
def now():return datetime.now(timezone.utc).isoformat()
def save(name,v):
    p=E/name;assert not p.exists(),str(p);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
assert not E.exists();E.mkdir();(E/'control').mkdir()
dispatch=json.loads((A/'runtime/DESKTOP_DISPATCH_RECEIPT.json').read_bytes())
assert dispatch['native_thread_id']==N and dispatch['actual_turn_status']=='inProgress'
cmd=[r'C:\Program Files\nodejs\node.exe',r'C:\Users\dell\AppData\Roaming\npm\node_modules\@openai\codex\bin\codex.js','app-server','--stdio','-c','model="gpt-6-astra"','-c','model_reasoning_effort="ultra"']
p=subprocess.Popen(cmd,cwd=G,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,encoding='utf-8',env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
q=queue.Queue();seq=0;paused=False;active=False
def reader(s,label):
    for line in s:q.put((label,line))
for s,l in ((p.stdout,'stdout'),(p.stderr,'stderr')):threading.Thread(target=reader,args=(s,l),daemon=True).start()
def send(v):p.stdin.write(json.dumps(v,ensure_ascii=False)+'\n');p.stdin.flush()
def rpc(method,params):
    global seq
    seq+=1;i=seq;save('REQUEST_%03d.json'%i,{'id':i,'method':method,'params':params});send({'id':i,'method':method,'params':params})
    end=time.monotonic()+60
    while time.monotonic()<end:
        try:label,line=q.get(timeout=.5)
        except queue.Empty:continue
        if label!='stdout':continue
        v=json.loads(line)
        if v.get('id')==i:
            save('RESPONSE_%03d.json'%i,v)
            if 'error' in v:raise RuntimeError(str(v['error']))
            return v['result']
    raise TimeoutError(method)
try:
    rpc('initialize',{'clientInfo':{'name':'c113_existing_owner_goal_control_only','version':'1.0'},'capabilities':{'experimentalApi':True}});send({'method':'initialized','params':{}})
    old=rpc('thread/goal/get',{'threadId':O});before=rpc('thread/goal/get',{'threadId':N})
    save('OLD_GOAL_BEFORE.json',old);save('TOPOLOGY_GOAL_BEFORE.json',before)
    expected=(A/'CURRENT_GOAL_OBJECTIVE.md').read_text(encoding='utf-8').strip()
    assert old['goal']['status']=='paused' and before['goal']['objective']==expected and before['goal']['createdAt']==1790920402
    assert before['goal']['tokensUsed']>=31294247 and before['goal']['timeUsedSeconds']>=80704
    initial=json.loads((A/'runtime/readonly_native_001/RESPONSE_03.json').read_bytes())['result'];assert old==initial
    setactive=rpc('thread/goal/set',{'threadId':N,'status':'active'});active=True;save('TOPOLOGY_GOAL_ACTIVE.json',setactive)
    read=rpc('thread/goal/get',{'threadId':N});save('ACTIVE_READBACK.json',read);assert read['goal']['status']=='active' and read['goal']['objective']==expected
    binding={'at':now(),'same_goal_id':N,'same_native_uuid_actual_desktop_dispatch':dispatch['native_thread_id'],'actual_turn':dispatch['actual_turn_id'],'new_problem_id':'c018_topology/T018','prior_problem_id':'c018_topology/T017','old_goal_id':O,'old_native_uuid':'01a09429-b8f7-78d0-977a-047ebcf47f70','new_goal_created':False,'new_lead_created':False,'createdAt_preserved':True,'counters_not_reset':True,'actual_goal_registration':read,'native_entry':'Existing supported Codex desktop message owner; no stdio resume/start attempted','root_control':'Supported goal/get and goal/set only, no resume/start requests'}
    (A/'GOAL_BINDING.json').write_text(json.dumps(binding,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');(G/'GOAL_BINDING_C113.json').write_bytes((A/'GOAL_BINDING.json').read_bytes())
    save('STARTING.json',{'at':now(),'wrapper_pid':os.getpid(),'control_process_pid':p.pid,'math_process_owned_by_existing_desktop':True,'native_uuid':N,'actual_turn':dispatch['actual_turn_id'],'native_turn_started_by_this_process':False,'goal_actual':'active','model_tests':0})
    print(json.dumps({'status':'SAME_NATIVE_MATH_ACTIVE_GOAL_READBACK','turn':dispatch['actual_turn_id'],'Goal':read['goal']['status'],'new_goal_or_lead':False}),flush=True)
    handled=set();completed=None
    while completed is None:
        if (P/'FINAL_READY.json').exists() and not paused:
            v=rpc('thread/goal/set',{'threadId':N,'status':'paused'});save('FINAL_READY_GOAL_PAUSE.json',v);paused=True
        for f in sorted((E/'control').glob('*.json')):
            if f.name in handled:continue
            obj=json.loads(f.read_bytes());method=obj['method'];params=obj['params']
            assert method in ('thread/goal/get','thread/read','thread/goal/set')
            assert params['threadId']==N or (method in ('thread/goal/get','thread/read') and params['threadId']==O)
            if method=='thread/goal/set':assert params=={'threadId':N,'status':'paused'}
            v=rpc(method,params);save('CONTROL_RETURN_'+f.name,v);handled.add(f.name)
            if method=='thread/goal/set':paused=True
        f=E/'MATH_TURN_COMPLETED_FROM_SUPPORTED_APP.json'
        if f.exists():
            completed=json.loads(f.read_bytes());assert completed['native_thread_id']==N and completed['actual_turn_id']==dispatch['actual_turn_id'] and completed['actual_turn_status']=='completed'
        else:time.sleep(.3)
    if not paused:save('TOPOLOGY_GOAL_END_PAUSE.json',rpc('thread/goal/set',{'threadId':N,'status':'paused'}));paused=True
    topend=rpc('thread/goal/get',{'threadId':N});oldend=rpc('thread/goal/get',{'threadId':O})
    save('TOPOLOGY_GOAL_FINAL_READBACK.json',topend);save('OLD_GOAL_FINAL_READBACK.json',oldend)
    assert oldend==old and topend['goal']['status']=='paused' and topend['goal']['objective']==expected
    save('SAFE_NATIVE_CLOSEOUT.json',{'at':now(),'same_native_uuid':N,'same_goal':topend,'old_goal_unchanged':True,'final_turn':completed,'auto_next_batch':False,'shared_services_changed':False});print(json.dumps({'status':'PAUSED_AND_COMPLETED_READBACK','at':now()}),flush=True)
except Exception as exc:
    save('ACTUAL_CONTROL_ERROR.json',{'at':now(),'error':str(exc),'math_dispatched_to_existing_owner':True,'old_goal_never_written':True})
    if active and not paused:
        try:save('ERROR_GOAL_PAUSE.json',rpc('thread/goal/set',{'threadId':N,'status':'paused'}))
        except Exception as second:save('ERROR_PAUSE_FAILURE.json',{'error':str(second)})
    raise
finally:
    p.stdin.close()
    try:p.wait(timeout=20)
    except subprocess.TimeoutExpired:save('PROCESS_REMAINS.json',{'pid':p.pid,'not_killed':True})
    else:save('PROCESS_EXIT.json',{'at':now(),'pid':p.pid,'exit_code':p.returncode})
