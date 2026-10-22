"""Register this process and parent before running one C158 numerical script."""
import os,sys,json,ctypes,runpy,traceback
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[3]
OUT=ROOT/'results/c158'
def now():return datetime.now(timezone.utc).isoformat()
def identity(pid):
    from ctypes import wintypes as w
    k=ctypes.WinDLL('kernel32',use_last_error=True)
    k.OpenProcess.argtypes=[w.DWORD,w.BOOL,w.DWORD];k.OpenProcess.restype=w.HANDLE
    k.GetProcessTimes.argtypes=[w.HANDLE,ctypes.POINTER(w.FILETIME),ctypes.POINTER(w.FILETIME),ctypes.POINTER(w.FILETIME),ctypes.POINTER(w.FILETIME)]
    k.CloseHandle.argtypes=[w.HANDLE]
    h=k.OpenProcess(0x1000,False,pid)
    if not h:raise OSError(ctypes.get_last_error(),'OpenProcess identity')
    times=[w.FILETIME() for _ in range(4)]
    try:
        if not k.GetProcessTimes(h,*[ctypes.byref(t) for t in times]):raise OSError(ctypes.get_last_error())
        return dict(pid=pid,creation_time_100ns=(times[0].dwHighDateTime<<32)+times[0].dwLowDateTime)
    finally:k.CloseHandle(h)
def main():
    target=Path(sys.argv[1]).resolve()
    if not target.is_relative_to(OUT):raise RuntimeError('target outside C158')
    label=sys.argv[2];declared=sys.argv[3];args=sys.argv[4:]
    op=Path(declared).resolve()
    if not op.is_relative_to(OUT):raise RuntimeError('output outside C158')
    rec=dict(event='started',at=now(),activation='C158_20261021T081909Z',author='01a15d91-84b5-7412-9695-2251e97f48f3',
      process=identity(os.getpid()),parent=identity(os.getppid()),command=[sys.executable,*sys.argv],
      target=str(target.relative_to(ROOT)),output_directory=str(op.relative_to(ROOT)),declared_outputs=[str(op.relative_to(ROOT))+'/**'],log=f'results/c158/logs/{label}.log',
      model_children=0,numerical_workers=1,blas_threads=2)
    registry=OUT/'OWNED_COMPUTATIONS.json'
    def event(r):
        import msvcrt
        with (OUT/'OWNERSHIP_REGISTRY.lock').open('a+b') as lock:
            lock.seek(0,2)
            if lock.tell()==0:lock.write(b'0');lock.flush()
            lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_LOCK,1)
            try:
                d=json.loads(registry.read_text(encoding='utf8')) if registry.exists() else dict(schema='c158-owned-computations-v1',history=[])
                d['history'].append(r)
                tmp=registry.with_suffix('.tmp');tmp.write_text(json.dumps(d,indent=2)+'\n',encoding='utf8');tmp.replace(registry)
            finally:
                lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_UNLCK,1)
    event(rec)
    for key in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS']:
        os.environ[key]='2'
    os.environ['PYTHONDONTWRITEBYTECODE']='1';sys.dont_write_bytecode=True
    log=OUT/'logs'/f'{label}.log';log.parent.mkdir(exist_ok=True)
    if log.exists():raise RuntimeError('append-only log exists')
    print(json.dumps(rec),flush=True)
    sys.argv=[str(target),*args];sys.path.insert(0,str(target.parent))
    from contextlib import redirect_stdout,redirect_stderr
    exit_code=0
    with log.open('w',encoding='utf8',buffering=1) as f,redirect_stdout(f),redirect_stderr(f):
        try:runpy.run_path(str(target),run_name='__main__')
        except BaseException:
            exit_code=1;traceback.print_exc()
    event(dict(event='finished',at=now(),process=rec['process'],parent=rec['parent'],label=label,exit_code=exit_code,log=rec['log']))
    print(json.dumps(dict(label=label,exit_code=exit_code,log=rec['log'])),flush=True)
    sys.exit(exit_code)
if __name__=='__main__':main()
