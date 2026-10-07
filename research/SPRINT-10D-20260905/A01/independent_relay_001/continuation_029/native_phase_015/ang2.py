from pathlib import Path
import json, math, cmath, time
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
exec((p/'probe.py').read_text().split('t0=time.time(); out=[]')[0])
getcontext().prec=190
out=[];t0=time.time()
for a in [1,3,5,10,20,40]:
    cc=coeff(a); best=(1e300,None)
    for f in [1.001,1.01,1.03,1.1,1.25,1.5,2,3,5]:
        r=a*f;j,y=jy(r);h=[complex(j[l],y[l]) for l in range(N+1)]
        for m in range(1,400):
            mu=-1+2*m/400;P=polys(mu);E=cmath.exp(1j*r*mu);u=E;um=1j*r*E
            for l in range(N+1):
                pp=0 if l==0 else l*(P[l-1]-mu*P[l])/(1-mu*mu)
                u+=cc[l]*h[l]*P[l];um+=cc[l]*h[l]*pp
            J=(u.conjugate()*um).imag/(r-a)**2
            if J<best[0]:best=(J,[r,mu,u.real,u.imag,um.real,um.imag])
    out.append({'a':a,'min_J_mu_div_gap_squared':best})
res={'status':'exploratory, full tail and rounding not certified','N':N,'seconds':time.time()-t0,'results':out}
(p/'ang2.json').write_bytes(json.dumps(res,indent=2).encode());print(json.dumps(res,indent=2))
