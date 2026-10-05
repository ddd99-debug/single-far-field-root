"""C116 supported Goal pause/readback only AFTER actual finite turn/role completion."""
from pathlib import Path
from datetime import datetime,timezone
import json,subprocess,threading,queue,time,os
A=Path(__file__).resolve().parents[1];G=A.parent/'continuation_097/native/generation'
E=A/'runtime/native_execution_001';N='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';O='01a080e3-282a-72b1-9b37-66bc1ef76205'
completion=json.loads((A/'ROOT_NATIVE_STAGE_COMPLETION.json').read_bytes())
assert completion['native_thread_id']==N and completion['latest_mathematical_turn_status']=='completed'
assert completion['actual_native_thread_status'] in ('idle','notLoaded') and completion['all_C116_owned_roles_closed'] is True
assert completion['latest_mathematical_turn_id']=='01a10ce0-952b-7de2-a027-516cd272aadb' and completion['latest_mathematical_turn_error'] is None
assert not E.exists();E.mkdir()
def save(n,v):
    f=E/n;assert not f.exists(),str(f)
    f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
cmd=[r'C:\Program Files\nodejs\node.exe',r'C:\Users\dell\AppData\Roaming\npm\node_modules\@openai\codex\bin\codex.js',
'app-server','--stdio','-c','model="gpt-6-astra"','-c','model_reasoning_effort="ultra"']
p=subprocess.Popen(cmd,cwd=G,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,encoding='utf-8',
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
q=queue.Queue();seq=0
def reader(s,label):
    for line in s:q.put((label,line))
for s,l in ((p.stdout,'stdout'),(p.stderr,'stderr')):threading.Thread(target=reader,args=(s,l),daemon=True).start()
def send(v):p.stdin.write(json.dumps(v,ensure_ascii=False)+'\n');p.stdin.flush()
def rpc(m,ps):
    global seq
    seq+=1;i=seq;save('REQUEST_%03d.json'%i,{'id':i,'method':m,'params':ps})
    send({'id':i,'method':m,'params':ps});end=time.monotonic()+60
    while time.monotonic()<end:
        try:label,line=q.get(timeout=.5)
        except queue.Empty:continue
        if label!='stdout':continue
        v=json.loads(line)
        if v.get('id')==i:
            save('RESPONSE_%03d.json'%i,v)
            if 'error' in v:raise RuntimeError(str(v['error']))
            return v['result']
    raise TimeoutError(m)
try:
    rpc('initialize',{'clientInfo':{'name':'c116_finite_closeout_only','version':'1.0'},'capabilities':{'experimentalApi':True}})
    send({'method':'initialized','params':{}})
    old=rpc('thread/goal/get',{'threadId':O});top=rpc('thread/goal/get',{'threadId':N})
    save('OLD_GOAL_BEFORE.json',old);save('TOPOLOGY_GOAL_BEFORE.json',top)
    expected=(A/'CURRENT_GOAL_OBJECTIVE.md').read_text(encoding='utf-8').strip()
    initial=json.loads((A/'runtime/readonly_native_001/RESPONSE_03.json').read_bytes())['result']
    assert old==initial and old['goal']['status']=='paused'
    assert top['goal']['objective']==expected and top['goal']['createdAt']==1790920402
    ret=rpc('thread/goal/set',{'threadId':N,'status':'paused'});save('TOPOLOGY_GOAL_END_PAUSE.json',ret)
    final=rpc('thread/goal/get',{'threadId':N});oldfinal=rpc('thread/goal/get',{'threadId':O})
    save('TOPOLOGY_GOAL_FINAL_READBACK.json',final);save('OLD_GOAL_FINAL_READBACK.json',oldfinal)
    assert final['goal']['status']=='paused' and final['goal']['objective']==expected and oldfinal==old
    save('SAFE_NATIVE_CLOSEOUT.json',{'at':datetime.now(timezone.utc).isoformat(),'same_native_uuid':N,'same_goal':final,
        'old_goal_unchanged':True,'final_turn':completion,'no_resume_or_turn_start':True,'automatic_C117':False,'new_goal_or_lead':False,
        'model_test_requests':0,'shared_services_restarted':False})
    print(json.dumps({'status':'SUPPORTED_PAUSED_READBACK','same_native':N,'old_unchanged':True,'Goal':final['goal']['status']}),flush=True)
except Exception as e:
    save('ACTUAL_CONTROL_ERROR.json',{'error':str(e),'at':datetime.now(timezone.utc).isoformat(),'math_turn_not_started_by_helper':True})
    raise
finally:
    p.stdin.close()
    try:p.wait(timeout=20)
    except subprocess.TimeoutExpired:save('PROCESS_REMAINS.json',{'pid':p.pid,'not_killed':True})
    else:save('PROCESS_EXIT.json',{'at':datetime.now(timezone.utc).isoformat(),'pid':p.pid,'exit_code':p.returncode})
