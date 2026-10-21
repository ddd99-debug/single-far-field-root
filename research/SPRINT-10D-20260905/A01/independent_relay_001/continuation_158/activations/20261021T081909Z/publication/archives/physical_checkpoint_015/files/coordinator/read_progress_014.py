"""Read-only compact observation of registered C158 work; not a watcher."""
from pathlib import Path
from datetime import datetime,timezone
import json,ctypes
A=Path(__file__).resolve().parents[1];O=A/'native/generation/results/c158';C=A/'runtime/controller002'
def read(p):return json.loads(p.read_bytes())
k=ctypes.WinDLL('kernel32',use_last_error=True)
k.OpenProcess.argtypes=[ctypes.c_uint32,ctypes.c_bool,ctypes.c_uint32];k.OpenProcess.restype=ctypes.c_void_p
k.CloseHandle.argtypes=[ctypes.c_void_p]
k.GetProcessTimes.argtypes=[ctypes.c_void_p,*([ctypes.POINTER(ctypes.c_uint64)]*4)]
def creation(pid):
    h=k.OpenProcess(0x1000,False,pid)
    if not h:return None
    try:
        a,b,c,d=[ctypes.c_uint64() for _ in range(4)]
        return a.value if k.GetProcessTimes(h,ctypes.byref(a),ctypes.byref(b),ctypes.byref(c),ctypes.byref(d)) else None
    finally:k.CloseHandle(h)
history=read(O/'OWNED_COMPUTATIONS.json')['history'];ends={(x['process']['pid'],x['process']['creation_time_100ns']) for x in history if x['event']=='finished'}
live=[]
for h in history:
    if h['event']!='started':continue
    z=h['process'];key=(z['pid'],z['creation_time_100ns'])
    if key in ends:continue
    live.append(dict(target=h['target'],pid=z['pid'],created=z['creation_time_100ns'],identity_live=creation(z['pid'])==z['creation_time_100ns']))
families=[]
for n in range(11,17):
    p=O/f'certificate_013/POINT_CERTIFICATE_{n}.json';s=O/f'certificate_013/SURFACE_NODES_{n}.json';l=O/f'certificate_013/SURFACE_RUN_{n}.jsonl'
    last=None
    if l.exists():
        lines=l.read_text(encoding='utf8').splitlines()
        if lines:
            try:last=json.loads(lines[-1])
            except json.JSONDecodeError:last={'status':'partial last record'}
    families.append(dict(family=n,point_lower=read(p)['diagnostic']['lower'] if p.exists() else None,surface_complete=s.exists(),last=last))
print(json.dumps(dict(observed_at=datetime.now(timezone.utc).isoformat(),native=read(C/'LIVE_STATUS.json'),quota=read(C/'LATEST_QUOTA.json'),owned_computations=live,families=families),ensure_ascii=False,indent=2))
