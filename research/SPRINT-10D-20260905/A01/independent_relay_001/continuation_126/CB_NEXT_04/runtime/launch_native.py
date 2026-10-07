"""Adapt existing C098 finite app-server entry for SAME C122 owner, never a new Goal.
No permission overrides, config file edits, model tests, private transcript logging,
Goal activation, service restarts, or forced process termination.
"""
from pathlib import Path
from datetime import datetime, timezone
import json, subprocess, threading, queue, time, os, hashlib

A=Path(__file__).resolve().parents[1]
G=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation')
P=G/'results/c018_topology/T031'
E=A/'runtime/native_execution_001'
N='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
O='01a080e3-282a-72b1-9b37-66bc1ef76205'
bound=json.loads((A/'BOUNDARY.json').read_bytes())
now=lambda:datetime.now(timezone.utc).isoformat()
def save(n,v):
    f=E/n;assert not f.exists(),str(f)
    f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def turn_meta(t):
    return {k:t.get(k) for k in ('id','status','error','startedAt','completedAt')}
def response_meta(m,r):
    if m=='thread/resume':
        return {k:v for k,v in r.items() if k!='thread'}|{'thread':{
            k:r['thread'].get(k) for k in ('id','model','modelProvider','cwd','status')}|
            {'turns':[turn_meta(t) for t in r['thread'].get('turns',[])]},
            'private_items_omitted':True}
    if m=='thread/read':
        return {'thread':{k:r['thread'].get(k) for k in ('id','modelProvider','cwd','status')},
                'turns':[turn_meta(t) for t in r['thread'].get('turns',[])],
                'private_items_omitted':True}
    if m in ('turn/start','turn/steer'):
        return {'turn':turn_meta(r.get('turn',{})),
                'result_keys':list(r),'private_items_omitted':True}
    return r

assert not E.exists(),'Existing execution must be observed, not duplicated.'
assert datetime.now(timezone.utc)<datetime.fromisoformat(bound['hard_deadline_utc'])
E.mkdir();(E/'control').mkdir()
cmd=[r'C:\Program Files\nodejs\node.exe',
     r'C:\Users\dell\AppData\Roaming\npm\node_modules\@openai\codex\bin\codex.js',
     'app-server','--stdio','-c','model="gpt-6-astra"',
     '-c','model_reasoning_effort="max"']
p=subprocess.Popen(cmd,cwd=G,stdin=subprocess.PIPE,stdout=subprocess.PIPE,
                   stderr=subprocess.PIPE,text=True,encoding='utf-8',
                   env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
q=queue.Queue();seq=0;started=False;attempted=False;paused=False;turn=None
def reader(s,label):
    for line in s:q.put((label,line))
    q.put((label,None))
for s,l in ((p.stdout,'stdout'),(p.stderr,'stderr')):
    threading.Thread(target=reader,args=(s,l),daemon=True).start()
def send(v):p.stdin.write(json.dumps(v,ensure_ascii=False)+'\n');p.stdin.flush()
def event(wait=.3):
    try:label,line=q.get(timeout=wait)
    except queue.Empty:return None
    if label!='stdout':return None
    if line is None:
        if p.poll() is not None:raise RuntimeError('Native client ended: '+str(p.returncode))
        return None
    v=json.loads(line)
    # Store metadata only, never hidden reasoning or private user/assistant items.
    with (E/'EVENT_METADATA.jsonl').open('a',encoding='utf-8') as f:
        ps=v.get('params',{})
        f.write(json.dumps({'at':now(),'method':v.get('method'),'id':v.get('id'),
            'threadId':ps.get('threadId'),'turnId':ps.get('turnId'),
            'turn':turn_meta(ps.get('turn',{})) if 'turn' in ps else None})+'\n')
    return v
def rpc(m,ps):
    global seq
    seq+=1;i=seq;req={'id':i,'method':m,'params':ps}
    save('REQUEST_%03d.json'%i,req);send(req);end=time.monotonic()+60
    while time.monotonic()<end:
        v=event(.3)
        if v and v.get('id')==i:
            if 'error' in v:
                save('RESPONSE_%03d.json'%i,v);raise RuntimeError(m+': '+str(v['error']))
            r=v['result'];save('RESPONSE_%03d.json'%i,{'id':i,'result':response_meta(m,r)})
            return r
    raise TimeoutError(m)

try:
    save('STARTING.json',{'at':now(),'T0':bound['T0'],'wrapper_pid':os.getpid(),
        'native_client_pid':p.pid,'entry':'Existing C098 supported finite app-server entry adapted',
        'same_native_uuid':N,'new_goal_or_lead':False,'config_file_changes':0,
        'permission_overrides':0,'model_test_requests':0,'hidden_backend':'UNKNOWN'})
    rpc('initialize',{'clientInfo':{'name':'cb_next04_existing_topology_finite_entry','version':'1.0'},
                      'capabilities':{'experimentalApi':True}})
    send({'method':'initialized','params':{}})
    old=rpc('thread/goal/get',{'threadId':O})
    top=rpc('thread/goal/get',{'threadId':N})
    expected=(A/'CURRENT_GOAL_OBJECTIVE.md').read_text(encoding='utf-8').strip()
    assert old['goal']['status']=='paused'
    assert top['goal']['status']=='paused' and top['goal']['objective']==expected
    assert top['goal']['createdAt']==1790920402
    before=rpc('thread/read',{'threadId':N,'includeTurns':False})
    assert before['thread']['status'].get('type') in ('notLoaded','idle'),before['thread'].get('status')
    assert before['thread']['id']==N and Path(before['thread']['cwd']).resolve()==G.resolve()
    resumed=rpc('thread/resume',{'threadId':N,'cwd':str(G),'model':'gpt-6-astra',
                              'allowProviderModelFallback':False})
    assert resumed['thread']['id']==N
    assert resumed['thread'].get('status',{}).get('type') not in ('active','inProgress','running')
    latest=resumed['thread'].get('turns',[])[-1] if resumed['thread'].get('turns') else None
    if latest:assert latest['status']=='completed' and latest.get('error') is None
    binding={'at':now(),'same_goal_native':N,'goal_status':top['goal']['status'],
        'same_objective':True,'createdAt_preserved':True,'counters_not_reset':True,
        'old_goal_unchanged':True,'native_problem':'c018_topology/T030',
        'entry':'Supported SAME thread/resume is context loading, NOT Goal resume',
        'resume_return_settings':response_meta('thread/resume',resumed),
        'new_goal_or_lead':False,'Goal_activation':False}
    (A/'GOAL_BINDING.json').write_text(json.dumps(binding,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (G/'GOAL_BINDING_CB_NEXT_04.json').write_bytes((A/'GOAL_BINDING.json').read_bytes())
    prompt=(A/'NATIVE_STAGE_PROMPT.md').read_text(encoding='utf-8')
    attempted=True
    ret=rpc('turn/start',{'threadId':N,'input':[{'type':'text','text':prompt}],
                        'model':'gpt-6-astra','effort':'max'})
    turn=ret['turn']['id'];started=True
    save('NATIVE_TURN_STARTED.json',{'at':now(),'turn':turn_meta(ret['turn']),
        'native_uuid':N,'Goal_status_separate':top['goal']['status'],
        'actual_visible_prompt_sha256':hashlib.sha256(prompt.encode()).hexdigest()})
    print(json.dumps({'status':'FINITE_CB_NEXT_04_MATH_STARTED','native_uuid':N,
        'turn':turn,'Goal':top['goal']['status'],'new_goal_or_lead':False}),flush=True)
    handled=set();final=None
    while final is None:
        for f in sorted((E/'control').glob('*.json')):
            if f.name in handled:continue
            obj=json.loads(f.read_bytes());m=obj['method'];ps=obj['params']
            assert m in ('thread/goal/get','thread/read','turn/steer','thread/goal/set')
            assert ps['threadId']==N or (m in ('thread/goal/get','thread/read') and ps['threadId']==O)
            if m=='thread/goal/set':assert ps=={'threadId':N,'status':'paused'}
            if m=='turn/steer':assert ps['expectedTurnId']==turn
            r=rpc(m,ps);save('CONTROL_RETURN_'+f.name,response_meta(m,r));handled.add(f.name)
        v=event(.3)
        if v and v.get('method')=='turn/completed' and v.get('params',{}).get('threadId')==N:
            final={'at':now(),'native_uuid':N,'turn':turn_meta(v['params']['turn'])}
            save('NATIVE_TURN_COMPLETED.json',final)
    end=rpc('thread/goal/set',{'threadId':N,'status':'paused'});paused=True
    last=rpc('thread/goal/get',{'threadId':N});oldend=rpc('thread/goal/get',{'threadId':O})
    assert last['goal']['status']=='paused' and last['goal']['objective']==expected and oldend==old
    save('SAFE_NATIVE_CLOSEOUT.json',{'at':now(),'same_goal_native':N,
        'Goal_status':last['goal']['status'],'old_unchanged':True,'math_turn':final,
        'automatic_next_batch':False,'shared_service_changes':0})
    print(json.dumps({'status':'PAUSED_AND_TURN_COMPLETED_READBACK','turn':turn,'at':now()}),flush=True)
except Exception as e:
    save('ACTUAL_NATIVE_INTERFACE_ERROR.json',{'at':now(),'error':str(e),
        'turn_start_attempted':attempted,'math_turn_started':started,'turn':turn,
        'old_goal_never_written':True,'not_retried':True})
    print(json.dumps({'status':'ERROR','error':str(e),'math_started':started}),flush=True)
    raise
finally:
    p.stdin.close()
    try:p.wait(timeout=20)
    except subprocess.TimeoutExpired:save('PROCESS_REMAINS.json',{'pid':p.pid,'not_killed':True,'math_started':started})
    else:save('PROCESS_EXIT.json',{'at':now(),'pid':p.pid,'exit_code':p.returncode})
