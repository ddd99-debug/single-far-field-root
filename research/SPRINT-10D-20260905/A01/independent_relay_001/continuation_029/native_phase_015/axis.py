from pathlib import Path
import json, cmath, time
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
exec((p/'probe.py').read_text().split('t0=time.time(); out=[]')[0])
getcontext().prec=190
out=[]
for a in [0.2,1,3,5,10,20]:
    cc=coeff(a);rows=[]
    for f in [.2,.4,.7,.9,.99,1.01,1.1,1.5,2,5]:
        r=a*f;u,us=vals(a,r,1.,cc);v=u*cmath.exp(-1j*r)/(r-a)
        rows.append({'r':r,'forward_normalized_div_gap':[v.real,v.imag]})
    out.append({'a':a,'rows':rows})
(p/'axis.json').write_bytes(json.dumps({'status':'exploratory only','results':out},indent=2).encode());print(json.dumps(out,indent=2))
