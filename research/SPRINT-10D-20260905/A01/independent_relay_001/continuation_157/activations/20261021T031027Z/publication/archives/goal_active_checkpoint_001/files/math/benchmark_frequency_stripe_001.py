"""ONE serial stripe of frozen J5/Q8 evaluator; cost/diagnostic only initially."""
from pathlib import Path
import numpy as np,json,time,hashlib,os
import frequency_surface_evaluator_001 as ev
O=Path(__file__).resolve().parent
log=O/'FREQUENCY_STRIPE_BENCHMARK_001.jsonl'
assert not log.exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def emit(r):
    with log.open('a',encoding='utf8') as f:f.write(json.dumps(r)+'\n')
    print(json.dumps(r),flush=True)
src,coef=ev.load_input()
nodes=ev.sincos((2*np.arange(24)+1)*ev.PI/48)[1]
grid=((np.arange(32)+.5)*2/32-1)[:,None]+nodes[None,:]/32
vals=grid.ravel();us=np.repeat(grid[0],len(vals));vs=np.tile(vals,24)
t0=time.time();maximum=[0.,0.,0.]
emit(dict(event='START',status='BENCHMARK_NOT_YET_CERTIFIED',pid=os.getpid(),axis=0,sign=-1,stripe=0,
          evaluator_sha256=sha(O/'frequency_surface_evaluator_001.py'),
          input_sha256=sha(O/'FREQUENCY_FIELD_EXACT_INPUT_005.json'),nodes=len(us)))
for st in range(0,len(us),256):
    t=time.time();x,xu,xv=ev.face_chart(us[st:st+256],vs[st:st+256],0,-1)
    z=ev.evaluate_batch(x,xu,xv,src,coef)
    maximum=[max(a,b) for a,b in zip(maximum,z)]
    emit(dict(event='BATCH',start=st,count=len(x),maxima=z,seconds=time.time()-t))
emit(dict(event='STRIPE_COMPLETE',axis=0,sign=-1,stripe=0,maxima_l1=maximum,
          maxima_hex=[v.hex() for v in maximum],seconds=time.time()-t0,
          projected_192_stripes_seconds=192*(time.time()-t0),status='ARITHMETIC_AND_ANALYTIC_AUDIT_PENDING'))
