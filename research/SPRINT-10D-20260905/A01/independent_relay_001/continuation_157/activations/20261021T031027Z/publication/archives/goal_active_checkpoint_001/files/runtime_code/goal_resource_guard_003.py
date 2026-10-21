"""C157 activation-local goal-driven resource/user-stop guard.
No research deadline, no auto-dispatch, no modification of shared services.
"""
from pathlib import Path
from datetime import datetime,timezone
import ctypes,json,os,time
A=Path(__file__).resolve().parents[1];R=A/'runtime';K=json.loads((A/'RUN_CONTRACT.json').read_bytes())
W=R/'resource_guard003';W.mkdir(exist_ok=True)
now=lambda:datetime.now(timezone.utc).isoformat()
def save(p,v):
 t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(t,p)
kernel=ctypes.WinDLL('kernel32',use_last_error=True)
kernel.OpenProcess.argtypes=[ctypes.c_uint32,ctypes.c_int,ctypes.c_uint32];kernel.OpenProcess.restype=ctypes.c_void_p
kernel.CloseHandle.argtypes=[ctypes.c_void_p]
kernel.GetProcessTimes.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p]
kernel.TerminateProcess.argtypes=[ctypes.c_void_p,ctypes.c_uint32]
def process_time(pid,terminate=False,expected=None):
 h=kernel.OpenProcess(0x1000 | (1 if terminate else 0),False,pid)
 if not h:return None
 try:
  times=[ctypes.c_uint64() for _ in range(4)]
  if not kernel.GetProcessTimes(h,*[ctypes.byref(x) for x in times]):return None
  created=times[0].value
  if terminate:
   if expected is None or created!=expected:raise RuntimeError('PID ownership/creation mismatch')
   return bool(kernel.TerminateProcess(h,124))
  return created
 finally:kernel.CloseHandle(h)
if __name__=='__main__':
 assert K['run_id']=='C157_20261021T031027Z'
 assert K['fixed_research_deadline'] is None and K['hard_end_utc'] is None
 save(W/'READY.json',{'at':now(),'activation_id':K['run_id'],'pid':os.getpid(),
 'creation_time_100ns':process_time(os.getpid()),'T0_utc':K['T0_utc'],
 'fixed_research_deadline':None,'hard_end_utc':None,
 'mechanism':'Only explicit user/resource/permission/ownership STOP_NOW; creation-time-bound owned-process fallback. No elapsed-time stop or new model dispatch.',
 'old_timers_used':False,'provider_cancellation':'UNKNOWN'})
 while True:
  save(W/'HEARTBEAT.json',{'at':now(),'pid':os.getpid(),'fixed_research_deadline':None})
  marker=R/'RESOURCE_GUARD_CLOSE.json'
  if marker.exists():
   x=json.loads(marker.read_bytes());assert x['activation_id']==K['run_id']
   reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes())
   assert all(r.get('state') in ('completed','stopped','not_started') for r in reg['roles'])
   assert reg.get('native_verifications_inflight')==0
   save(W/'CLOSED.json',{'at':now(),'reason':x['reason'],'all_registered_roles_terminal':True})
   break
  if (R/'STOP_NOW.json').exists():
   time.sleep(2)
   reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes());actions=[]
   for role in reg['roles']:
    if role.get('state') in ('completed','stopped','not_started'):continue
    for proc in role.get('owned_processes',[]):
     if proc['pid']==os.getpid():continue
     current=process_time(proc['pid'])
     if current is not None and current==proc['creation_time_100ns']:
      result=process_time(proc['pid'],True,current)
      actions.append({'pid':proc['pid'],'role':role['role'],'local_termination':result})
   save(W/'RESOURCE_STOP_RESULT.json',{'at':now(),'reason':'EXPLICIT_STOP_GATE',
    'actions':actions,'shared_services_stopped':False,'provider_side_cancellation':'UNKNOWN'})
   break
  time.sleep(2)

