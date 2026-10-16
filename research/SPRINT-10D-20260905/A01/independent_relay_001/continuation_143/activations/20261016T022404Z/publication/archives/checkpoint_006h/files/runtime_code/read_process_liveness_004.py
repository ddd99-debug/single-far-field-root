from pathlib import Path
import ctypes,json
from ctypes import wintypes
from hard_stop_watchdog import process_time
A=Path(__file__).resolve().parents[1]
reg=json.loads((A/'runtime/ROLE_REGISTRY.json').read_bytes())
k=ctypes.WinDLL('kernel32',use_last_error=True)
k.OpenProcess.argtypes=[wintypes.DWORD,wintypes.BOOL,wintypes.DWORD];k.OpenProcess.restype=wintypes.HANDLE
k.GetExitCodeProcess.argtypes=[wintypes.HANDLE,ctypes.POINTER(wintypes.DWORD)]
k.CloseHandle.argtypes=[wintypes.HANDLE]
rows=[]
for p in reg['roles'][0]['owned_processes']:
 h=k.OpenProcess(0x1000,False,p['pid']);code=wintypes.DWORD()
 ok=k.GetExitCodeProcess(h,ctypes.byref(code)) if h else False
 rows.append({'pid':p['pid'],'expected_creation':p['creation_time_100ns'],'observed_creation':process_time(p['pid']),'query_success':bool(ok),'exit_code':code.value if ok else None,'STILL_ACTIVE':bool(ok and code.value==259)})
 if h:k.CloseHandle(h)
print(json.dumps(rows))
(A/'runtime/PROCESS_LIVENESS_READONLY_004.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf8')

