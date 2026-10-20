"""Activation-local non-model deadline authority. Never starts a model or timer task."""
from pathlib import Path
from datetime import datetime,timezone
import ctypes,json,os,time,hashlib
A=Path(__file__).resolve().parents[1];R=A/'runtime';K=json.loads((A/'RUN_CONTRACT.json').read_bytes())
W=R/'watchdog';W.mkdir(exist_ok=True)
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
 assert K['task']=='C154' and K['run_id']=='C154_20261020T180002Z'
 hard=datetime.fromisoformat(K['hard_end_utc']);closing=datetime.fromisoformat(K['closeout_utc']);freeze=datetime.fromisoformat(K['freeze_priority_utc']);start=datetime.fromisoformat(K['T0_utc'])
 assert (hard-start).total_seconds()==36000 and datetime.now(timezone.utc)<hard
 save(W/'READY.json',{'at':now(),'activation_id':K['run_id'],'pid':os.getpid(),'creation_time_100ns':process_time(os.getpid()),'T0_utc':K['T0_utc'],'hard_end_utc':K['hard_end_utc'],'closeout_utc':K['closeout_utc'],'role_registry':str(R/'ROLE_REGISTRY.json'),'mechanism':'persistent local non-model process; STOP_NOW gate plus creation-time-bound owned-process termination fallback','old_timers_used':False,'provider_cancellation':'UNKNOWN'})
 last=0;seen=set()
 while True:
  t=datetime.now(timezone.utc)
  if time.monotonic()-last>5:
   save(W/'HEARTBEAT.json',{'at':now(),'pid':os.getpid(),'hard_end_utc':K['hard_end_utc'],'remaining_seconds':max(0,(hard-t).total_seconds())});last=time.monotonic()
  if (R/'WATCHDOG_CLOSE.json').exists():
   try:x=json.loads((R/'WATCHDOG_CLOSE.json').read_bytes())
   except (OSError,json.JSONDecodeError) as exc:
    error_file=W/('CLOSE_READ_ERROR_'+str(time.time_ns())+'.json')
    save(error_file,{'at':now(),'error':repr(exc),'model_start_allowed':False})
    save(R/'STOP_LONG_DISPATCH.json',{'at':now(),'reason':'CLOSE_MARKER_READ_ERROR'})
    time.sleep(.5);continue
   assert x['activation_id']==K['run_id']
   reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes())
   assert all(r.get('state') in ('completed','stopped','not_started') for r in reg['roles']), 'Owned roles still active'
   save(W/'CLOSED.json',{'at':now(),'reason':x['reason'],'all_registered_roles_terminal':True});break
  elapsed=(t-start).total_seconds()
  for offset in K['mathematical_checkpoints_seconds']:
   if elapsed>=offset and offset not in seen:save(W/('CHECKPOINT_'+str(offset)+'.json'),{'at':now(),'offset_seconds':offset,'model_request_started':False});seen.add(offset)
  if t>=freeze and not (R/'FREEZE_PRIORITY.json').exists():save(R/'FREEZE_PRIORITY.json',{'at':now(),'activation_id':K['run_id']})
  if t>=closing and not (R/'STOP_LONG_DISPATCH.json').exists():save(R/'STOP_LONG_DISPATCH.json',{'at':now(),'activation_id':K['run_id'],'reason':'9.5h closeout boundary'})
  stop=(R/'STOP_NOW.json').exists()
  if t>=hard or stop:
   reason='HARD_END' if t>=hard else 'EXPLICIT_STOP'
   if not stop:save(R/'STOP_NOW.json',{'at':now(),'activation_id':K['run_id'],'reason':reason})
   # The author controller immediately sends native turn/interrupt and saves records.
   # Only this activation's explicitly registered process identities are eligible.
   time.sleep(2)
   reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes());actions=[]
   for role in reg['roles']:
    if role.get('state') in ('completed','stopped','not_started'):continue
    for proc in role.get('owned_processes',[]):
     if proc['pid']==os.getpid():continue
     current=process_time(proc['pid'])
     if current is not None and current==proc['creation_time_100ns']:
      try:result=process_time(proc['pid'],True,current);actions.append({'pid':proc['pid'],'role':role['role'],'local_termination':result})
      except Exception as e:actions.append({'pid':proc['pid'],'error':str(e)})
   save(W/'HARD_STOP_RESULT.json',{'at':now(),'reason':reason,'actions':actions,'shared_services_stopped':False,'provider_side_cancellation':'UNKNOWN'});break
