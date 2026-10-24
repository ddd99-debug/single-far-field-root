import ctypes
def process_time(pid):
 k=ctypes.WinDLL('kernel32',use_last_error=True);k.OpenProcess.restype=ctypes.c_void_p;k.CloseHandle.argtypes=[ctypes.c_void_p];h=k.OpenProcess(0x1000,False,pid)
 if not h:return None
 try:
  a,b,c,d=[ctypes.c_uint64() for _ in range(4)]
  k.GetProcessTimes.argtypes=[ctypes.c_void_p]+[ctypes.c_void_p]*4
  return a.value if k.GetProcessTimes(h,*[ctypes.byref(x) for x in (a,b,c,d)]) else None
 finally:k.CloseHandle(h)
