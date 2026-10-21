from pathlib import Path
from datetime import datetime,timezone
import ctypes,json,hashlib
A=Path(r"G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_157/activations/20261021T031027Z");O=A/'native/generation/results/c157'
K=ctypes.WinDLL('kernel32',use_last_error=True)
K.OpenProcess.argtypes=[ctypes.c_uint32,ctypes.c_int,ctypes.c_uint32];K.OpenProcess.restype=ctypes.c_void_p
K.GetProcessTimes.argtypes=[ctypes.c_void_p]*5;K.CloseHandle.argtypes=[ctypes.c_void_p]
def created(pid):
 h=K.OpenProcess(0x1000,False,pid)
 if not h:return None
 try:
  v=[ctypes.c_uint64() for _ in range(4)]
  if not K.GetProcessTimes(h,*[ctypes.byref(x) for x in v]):return None
  return v[0].value
 finally:K.CloseHandle(h)
rows=[]
for pid,script,log in [(50968,'resume_surface_serial_004.py','SURFACE_SERIAL_RUN_004.jsonl'),(19040,'serial_author_continuation_001.py','AUTHOR_SERIAL_PIPELINE_RUN_001.jsonl')]:
 p=O/script
 rows.append({'pid':pid,'creation_time_100ns':created(pid),'script':str(p),'script_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'launch_identity_evidence':str(O/log),'model_role':False,'state':'RUNNING_OBSERVED' if created(pid) else 'NOT_RUNNING'})
r={'at':datetime.now(timezone.utc).isoformat(),'activation_id':'C157_20261021T031027Z','scope':'Only identified C157 ordinary serial certificate jobs; no task/Goal or process mutation','processes':rows}
(A/'runtime/OWNED_COMPUTATION_OBSERVATION_002.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r))
