from pathlib import Path
from datetime import datetime,timezone
import json,subprocess,sys,ctypes,hashlib
A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_156/activations/20261021T012247Z')
R=A/'runtime';P=A/'native/generation/results/c156/review_001'
sys.path.insert(0,str(R));from hard_stop_watchdog import process_time
q=json.loads((R/'PRE_REVIEW_QUOTA_GATE.json').read_bytes())
assert q['ordinaryUsageAllowed'] and q['remaining_percent']>5 and q['within_same_recorded_week']
reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes())
assert reg['native_verifications_inflight']==0
assert all(r['state'] in ('completed','stopped','not_started') for r in reg['roles'])
assert json.loads((R/'controller/MAIN_LAST_RETURN.json').read_bytes())['turn']['status']=='completed'
assert (R/'controller/PROCESS_EXIT.json').is_file()
assert not (R/'NATIVE_REVIEW_LAUNCH_001.json').exists()
kernel=ctypes.WinDLL('kernel32',use_last_error=True)
kernel.OpenProcess.argtypes=[ctypes.c_uint32,ctypes.c_int,ctypes.c_uint32];kernel.OpenProcess.restype=ctypes.c_void_p
kernel.GetExitCodeProcess.argtypes=[ctypes.c_void_p,ctypes.POINTER(ctypes.c_uint32)]
kernel.WaitForSingleObject.argtypes=[ctypes.c_void_p,ctypes.c_uint32]
kernel.CloseHandle.argtypes=[ctypes.c_void_p]
observed=[]
for role in reg['roles']:
 for row in role.get('owned_processes',[]):
  h=kernel.OpenProcess(0x100000|0x1000,False,row['pid'])
  if not h:
   observed.append({**row,'observed':'not_openable','win_error':ctypes.get_last_error()});continue
  try:
   code=ctypes.c_uint32();assert kernel.GetExitCodeProcess(h,ctypes.byref(code))
   wait=kernel.WaitForSingleObject(h,0);current=process_time(row['pid'])
   assert current!=row['creation_time_100ns'] or wait==0,'Author-owned process still active'
   observed.append({**row,'current_creation_100ns':current,'exit_code':code.value,'wait_result':wait,'observed':'exited_or_PID_reused'})
  finally:kernel.CloseHandle(h)
(R/'AUTHOR_FINAL_READBACK.json').write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'native_turn':'completed','processes':observed,'provider_internal_state':'UNKNOWN'},indent=2)+'\n',encoding='utf8')
for row in json.loads((P/'FROZEN_MANIFEST.json').read_bytes())['files']:
 raw=(P/row['path']).read_bytes();assert len(raw)==row['bytes'] and hashlib.sha256(raw).hexdigest()==row['sha256']
py='C:/Users/dell/src/Rethlas/agents/verification/.venv-win/Scripts/python.exe'
cmd=[py,'-X','utf8','-B',str(R/'native_review_owned_001.py'),str(P)]
with (R/'native_review_stdout_001.txt').open('wb') as out,(R/'native_review_stderr_001.txt').open('wb') as err:
 proc=subprocess.Popen(cmd,stdout=out,stderr=err,cwd=R,creationflags=subprocess.CREATE_NO_WINDOW)
record={'at':datetime.now(timezone.utc).isoformat(),'pid':proc.pid,'creation_time_100ns':process_time(proc.pid),'argv':cmd,'launch_is_not_mathematical_verdict':True,'old_goal_mutated':False}
(R/'NATIVE_REVIEW_LAUNCH_001.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf8');print(json.dumps(record))
