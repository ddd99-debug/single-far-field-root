"""Read-only app-server metadata; starts no turn and changes no Goal."""
from pathlib import Path
from datetime import datetime,timezone
import subprocess,json,hashlib
A=Path(__file__).resolve().parents[1]
C=A/'runtime/controller'
contract=json.loads((A/'RUN_CONTRACT.json').read_bytes())
native=json.loads((C/'ACTUAL_THREAD_START_PUBLIC.json').read_bytes())['thread']['id']
exe='C:/Users/dell/AppData/Local/OpenAI/Codex/bin/9614f1d9b40d9c4f/codex.exe'
p=subprocess.Popen([exe,'app-server','--stdio'],cwd=A,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,encoding='utf-8')
seq=0
def rpc(method,params):
    global seq
    seq+=1; key=seq
    p.stdin.write(json.dumps({'id':key,'method':method,'params':params})+'\n');p.stdin.flush()
    for line in p.stdout:
        v=json.loads(line)
        if v.get('id')==key:
            if 'error' in v: raise RuntimeError(str(v['error']))
            return v['result']
    raise RuntimeError('Read-only app-server EOF')
def save(name,obj): (C/name).write_text(json.dumps(obj,indent=2)+'\n',encoding='utf-8')
now=lambda:datetime.now(timezone.utc).isoformat()
try:
    rpc('initialize',{'clientInfo':{'name':'c136_final_readonly_metadata','version':'1'},'capabilities':{'experimentalApi':True}})
    p.stdin.write(json.dumps({'method':'initialized','params':{}})+'\n');p.stdin.flush()
    old=rpc('thread/goal/get',{'threadId':contract['old_topology_goal']}).get('goal') or {}
    save('OLD_GOAL_AFTER_METADATA.json',{'at':now(),'thread_id':contract['old_topology_goal'],**{k:old.get(k) for k in ('status','createdAt','updatedAt','tokensUsed')},'objective_sha256':hashlib.sha256(old.get('objective','').encode()).hexdigest(),'read_only':True,'no_mutation_requested':True})
    t=rpc('thread/read',{'threadId':native,'includeTurns':False}).get('thread',{})
    current_goal=rpc('thread/goal/get',{'threadId':native}).get('goal')
    save('CURRENT_THREAD_FINAL_METADATA.json',{'at':now(),**{k:t.get(k) for k in ('id','status','cwd')},'goal_present':current_goal is not None,'goal_status':(current_goal or {}).get('status'),'read_only':True,'turns_read':False,'model_request_started':False})
    print(json.dumps({'old_goal_status':old.get('status'),'C136_thread':native,'C136_status':t.get('status'),'read_only':True}))
finally:
    p.stdin.close()
    try:p.wait(timeout=20)
    except subprocess.TimeoutExpired:print(json.dumps({'reader_process_status':'UNKNOWN_NOT_KILLED','pid':p.pid}))
