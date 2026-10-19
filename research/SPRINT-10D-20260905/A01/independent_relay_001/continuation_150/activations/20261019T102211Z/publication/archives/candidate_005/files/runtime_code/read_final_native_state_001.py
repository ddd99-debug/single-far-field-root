"""Read only the owned author's metadata and the protected old Goal. No model turn."""
from pathlib import Path
from datetime import datetime, timezone
import ctypes, hashlib, json, os, queue, subprocess, threading, time
from ctypes import wintypes
from hard_stop_watchdog import process_time
A=Path(__file__).resolve().parents[1]; R=A/'runtime'; C=R/'controller'
K=json.loads((A/'RUN_CONTRACT.json').read_bytes())
reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes())
assert reg['native_verifications_inflight']==0
assert all(x['state'] in ('completed','stopped','not_started') for x in reg['roles'])
assert (C/'STOP_EVIDENCE.json').exists()
now=lambda:datetime.now(timezone.utc).isoformat()
def save(p,v):
    assert not p.exists(),str(p)
    t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(t,p)
class Basic(ctypes.Structure):
    _fields_=[('PerProcessUserTimeLimit',ctypes.c_int64),('PerJobUserTimeLimit',ctypes.c_int64),('LimitFlags',wintypes.DWORD),('MinimumWorkingSetSize',ctypes.c_size_t),('MaximumWorkingSetSize',ctypes.c_size_t),('ActiveProcessLimit',wintypes.DWORD),('Affinity',ctypes.c_size_t),('PriorityClass',wintypes.DWORD),('SchedulingClass',wintypes.DWORD)]
class IO(ctypes.Structure):
    _fields_=[(n,ctypes.c_uint64) for n in ['ReadOperationCount','WriteOperationCount','OtherOperationCount','ReadTransferCount','WriteTransferCount','OtherTransferCount']]
class Extended(ctypes.Structure):
    _fields_=[('BasicLimitInformation',Basic),('IoInfo',IO),('ProcessMemoryLimit',ctypes.c_size_t),('JobMemoryLimit',ctypes.c_size_t),('PeakProcessMemoryUsed',ctypes.c_size_t),('PeakJobMemoryUsed',ctypes.c_size_t)]
k=ctypes.WinDLL('kernel32',use_last_error=True)
k.CreateJobObjectW.argtypes=[ctypes.c_void_p,wintypes.LPCWSTR];k.CreateJobObjectW.restype=wintypes.HANDLE
k.SetInformationJobObject.argtypes=[wintypes.HANDLE,ctypes.c_int,ctypes.c_void_p,wintypes.DWORD]
k.AssignProcessToJobObject.argtypes=[wintypes.HANDLE,wintypes.HANDLE];k.GetCurrentProcess.restype=wintypes.HANDLE
job=k.CreateJobObjectW(None,None);assert job
limits=Extended();limits.BasicLimitInformation.LimitFlags=0x2000
assert k.SetInformationJobObject(job,9,ctypes.byref(limits),ctypes.sizeof(limits))
assert k.AssignProcessToJobObject(job,k.GetCurrentProcess())
cmd=['C:/Users/dell/AppData/Local/OpenAI/Codex/bin/896a0166b774037a/codex.exe','app-server','--stdio']
p=subprocess.Popen(cmd,cwd=K['native_workspace'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,encoding='utf8',creationflags=0x08000000)
save(C/'READONLY_HELPER_START.json',{'at':now(),'helper_pid':os.getpid(),'helper_creation_100ns':process_time(os.getpid()),'child_pid':p.pid,'child_creation_100ns':process_time(p.pid),'model_requests':0,'actions':['initialize','thread/goal/get','thread/read'],'goal_mutations':0})
q=queue.Queue();seq=0
def reader():
    for line in p.stdout:q.put(line)
    q.put(None)
threading.Thread(target=reader,daemon=True).start()
def send(v):p.stdin.write(json.dumps(v)+'\n');p.stdin.flush()
def rpc(method,params):
    global seq
    seq+=1;i=seq;send({'id':i,'method':method,'params':params});end=time.monotonic()+30
    while time.monotonic()<end:
        try:line=q.get(timeout=.25)
        except queue.Empty:continue
        if line is None:raise RuntimeError('read-only app-server EOF')
        v=json.loads(line)
        if v.get('id')==i and ('result' in v or 'error' in v):
            if 'error' in v:raise RuntimeError(json.dumps(v['error']))
            return v['result']
        if 'id' in v and 'method' in v:send({'id':v['id'],'error':{'code':-32601,'message':'Read-only metadata helper; no client actions authorized'}})
    raise TimeoutError(method)
try:
    rpc('initialize',{'clientInfo':{'name':'c150_final_readonly','version':'1.0'},'capabilities':{'experimentalApi':True}});send({'method':'initialized','params':{}})
    r=rpc('thread/goal/get',{'threadId':K['old_topology_goal']});g=r.get('goal') or {}
    old={'at':now(),'thread_id':K['old_topology_goal'],**{key:g.get(key) for key in ('status','createdAt','updatedAt','tokensUsed')},'objective_sha256':hashlib.sha256(g.get('objective','').encode()).hexdigest(),'read_only':True,'goal_mutations':0}
    save(R/'OLD_GOAL_FINAL_READONLY.json',old)
    r=rpc('thread/read',{'threadId':K['author_thread'],'includeTurns':False});t=r.get('thread') or {}
    current={'at':now(),**{key:t.get(key) for key in ('id','status','cwd','modelProvider')},'includeTurns':False,'model_requests':0}
    save(C/'CURRENT_THREAD_FINAL_METADATA.json',current)
    before=json.loads((C/'OLD_GOAL_BEFORE_METADATA.json').read_bytes())
    save(C/'READONLY_FINAL_BINDING.json',{'at':now(),'old_goal_status':old['status'],'old_goal_same_objective_hash':old['objective_sha256']==before['objective_sha256'],'old_goal_metadata_equal':all(old.get(z)==before.get(z) for z in ('status','createdAt','updatedAt','tokensUsed')),'author_thread':K['author_thread'],'model_requests':0,'goal_mutations':0})
    print(json.dumps({'old_goal':old,'author':current,'model_requests':0}))
except Exception as e:
    save(C/'READONLY_FINAL_FAILURE.json',{'at':now(),'error_type':type(e).__name__,'error':str(e),'no_retry':True,'model_requests':0,'goal_mutations':0})
    raise
finally:
    p.stdin.close()
    try:
        p.wait(timeout=15)
        save(C/'READONLY_HELPER_PROCESS_EXIT.json',{'at':now(),'child_pid':p.pid,'exit_code':p.returncode,'model_requests':0})
    except subprocess.TimeoutExpired:
        save(C/'READONLY_HELPER_PROCESS_EXIT.json',{'at':now(),'child_pid':p.pid,'exit_code':None,'child_status':'UNKNOWN_AT_TIMEOUT; owned job closes on helper exit','model_requests':0})
