"""Read creation time for an explicitly supplied PID; no process mutations."""
import ctypes
k=ctypes.WinDLL('kernel32',use_last_error=True)
k.OpenProcess.argtypes=[ctypes.c_uint32,ctypes.c_bool,ctypes.c_uint32];k.OpenProcess.restype=ctypes.c_void_p
k.CloseHandle.argtypes=[ctypes.c_void_p]
k.GetProcessTimes.argtypes=[ctypes.c_void_p,*([ctypes.POINTER(ctypes.c_uint64)]*4)]
def process_time(pid):
    h=k.OpenProcess(0x1000,False,pid)
    if not h:return None
    try:
        a,b,c,d=[ctypes.c_uint64() for _ in range(4)]
        return a.value if k.GetProcessTimes(h,ctypes.byref(a),ctypes.byref(b),ctypes.byref(c),ctypes.byref(d)) else None
    finally:k.CloseHandle(h)
