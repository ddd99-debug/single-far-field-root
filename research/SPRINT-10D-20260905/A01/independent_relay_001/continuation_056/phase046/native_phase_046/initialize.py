from pathlib import Path
from decimal import Decimal as D,getcontext
import json,time,sys
import base_lib as bl
p=Path(__file__).resolve().parent
getcontext().prec=160
N=int(sys.argv[1]) if len(sys.argv)>1 else 120
seed=json.loads((p/'seed.json').read_bytes())
u=D(seed['u']);cs=D(seed['cos_chi']);sn=D(seed['sin_chi'])
t0=time.time();eq=bl.Eq(N);hs,C=eq.run(u)
h=[cs*x+sn*y for x,y in zip(*hs)]
out={'scope':'FINITE INITIALIZATION FOR NEW NONLINEAR TEST, not a physical solution or all-mode certificate','N':N,'precision':getcontext().prec,'u':str(u),'cos_chi':str(cs),'sin_chi':str(sn),'a':str(bl.a),'b':str(bl.b),'compatibility':[str(cs*r[0]+sn*r[1]) for r in C],'h':[str(x) for x in h],'max_abs_h':str(max(map(abs,h))),'peak_degree':max(range(len(h)),key=lambda j:abs(h[j])),'seconds':time.time()-t0}
(p/f'INIT{N}.json').write_bytes(json.dumps(out,indent=2).encode('utf-8'))
print(json.dumps({k:v for k,v in out.items() if k!='h'},indent=2))
