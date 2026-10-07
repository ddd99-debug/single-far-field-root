import json,time
from pathlib import Path
import torus_scan_stdlib as ts
out=Path(__file__).parent
cases=[]
for R,a in [(3.,.8),(5.,1.2),(7.,1.5),(3.,1.5)]:
 for eps in [.15,.35,.5]:
  for inc in [0.,.7,1.4]:cases.append((R,a,eps,inc,32,12))
results=[]
for args in cases:
 t=time.time()
 try:r=ts.run(*args);r['seconds']=time.time()-t
 except Exception as e:r=dict(case=args,error=repr(e))
 results.append(r);print(json.dumps(r),flush=True)
 (out/'torus_refine.json').write_text(json.dumps(results,indent=2))
