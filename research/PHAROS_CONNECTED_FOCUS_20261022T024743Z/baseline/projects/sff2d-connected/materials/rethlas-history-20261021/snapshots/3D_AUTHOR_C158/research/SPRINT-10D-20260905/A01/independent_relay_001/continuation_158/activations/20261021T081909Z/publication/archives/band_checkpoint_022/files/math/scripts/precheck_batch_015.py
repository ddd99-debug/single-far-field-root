"""Execute six new rational audits/constants, then benchmark one new patch."""
from pathlib import Path
import runpy,sys,json,time,hashlib
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]));O=ROOT/'results/c158/certificate_013'
sys.path.insert(0,str(O))
for k in range(11,17):
    print(json.dumps(dict(event='PRECHECK',family=k)),flush=True)
    if not (O/f'IEEE_{k}.json').exists():runpy.run_path(str(O/f'audit_{k}.py').removeprefix(chr(92)*2+'?'+chr(92)),run_name='__main__')
    runpy.run_path(str(ROOT/f'results/c158/scripts/analytic_013_{k}.py').removeprefix(chr(92)*2+'?'+chr(92)),run_name='__main__')
    runpy.run_path(str(O/f'point_audit_{k}.py').removeprefix(chr(92)*2+'?'+chr(92)),run_name='__main__')
import numpy as np
import ev_16 as ev
from certify_surface_002 import sincos,PI,face_chart
src,coef=ev.load_input();n=40;nodes=sincos((2*np.arange(n)+1)*PI/(2*n))[1]
grid=((np.arange(16)+.5)*2/16-1)[:,None]+nodes[None,:]/16
uu=np.repeat(grid[8],n);vv=np.tile(grid[8],n);m=[0.,0.,0.];start=time.perf_counter()
for b in range(0,n*n,128):
    x,xu,xv=face_chart(uu[b:b+128],vv[b:b+128],0,1)
    bb=ev.evaluate_batch(x,xu,xv,src,coef);m=[max(a,b) for a,b in zip(m,bb)]
rec=dict(status='BENCHMARK_NOT_REUSED_AS_FULL_COVERAGE',family=16,seconds=time.perf_counter()-start,patch=[0,1,8,8],maxima_hex=[a.hex() for a in m],evaluator_sha256=hashlib.sha256((O/'ev_16.py').read_bytes()).hexdigest())
(O/'BENCHMARK_015.json').write_text(json.dumps(rec,indent=2)+'\n');print(json.dumps(rec),flush=True)
