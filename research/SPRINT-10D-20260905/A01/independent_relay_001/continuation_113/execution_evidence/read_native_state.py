"""Read supported Goal/thread state without starting a model turn or mutating Goal."""
from pathlib import Path
from datetime import datetime,timezone
import subprocess,json,os,queue,threading,time
A=Path(__file__).resolve().parents[1];E=A/'runtime/readonly_native_001';E.mkdir()
G=A.parent/'continuation_097/native/generation'
N='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';O='01a080e3-282a-72b1-9b37-66bc1ef76205'
cmd=[r'C:\Program Files\nodejs\node.exe',r'C:\Users\dell\AppData\Roaming\npm\node_modules\@openai\codex\bin\codex.js','app-server','--stdio','-c','model="gpt-6-astra"','-c','model_reasoning_effort="ultra"']
p=subprocess.Popen(cmd,cwd=G,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,encoding='utf-8',env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
q=queue.Queue();seq=0
def reader(s,label):
    for line in s:q.put((label,line))
for s,l in ((p.stdout,'stdout'),(p.stderr,'stderr')):threading.Thread(target=reader,args=(s,l),daemon=True).start()
def save(n,v):(E/n).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def send(o):p.stdin.write(json.dumps(o)+'\n');p.stdin.flush()
def rpc(method,params):
    global seq
    seq+=1;i=seq;send({'id':i,'method':method,'params':params});end=time.monotonic()+60
    while time.monotonic()<end:
        try:l,line=q.get(timeout=.5)
        except queue.Empty:continue
        if l!='stdout':continue
        o=json.loads(line)
        if o.get('id')==i:
            save('RESPONSE_%02d.json'%i,o)
            if 'error'in o:raise RuntimeError(str(o['error']))
            return o['result']
    raise TimeoutError(method)
try:
    rpc('initialize',{'clientInfo':{'name':'c113_readonly_binding','version':'1.0'},'capabilities':{'experimentalApi':True}})
    send({'method':'initialized','params':{}})
    top=rpc('thread/goal/get',{'threadId':N});old=rpc('thread/goal/get',{'threadId':O})
    state=rpc('thread/read',{'threadId':N,'includeTurns':False})
    expected=(A/'CURRENT_GOAL_OBJECTIVE.md').read_text(encoding='utf-8').strip()
    assert top['goal']['objective']==expected and top['goal']['threadId']==N
    assert old['goal']['status']=='paused'
    out={'observed_utc':datetime.now(timezone.utc).isoformat(),'same_goal_native':N,'topology_goal_status':top['goal']['status'],'old_goal_status':old['goal']['status'],'tokensUsed':top['goal']['tokensUsed'],'timeUsedSeconds':top['goal']['timeUsedSeconds'],'createdAt':top['goal']['createdAt'],'thread_status':state['thread'].get('status'),'native_turn_started':False,'model_test_requests':0,'goal_mutations':0,'config_mutations':0,'hidden_global_backend':'UNKNOWN'}
    save('READONLY_RECEIPT.json',out);print(json.dumps(out))
finally:
    p.stdin.close()
    try:p.wait(timeout=20)
    except subprocess.TimeoutExpired:save('PROCESS_REMAINS.json',{'pid':p.pid,'not_killed':True})
    else:save('PROCESS_EXIT.json',{'pid':p.pid,'exit_code':p.returncode})

