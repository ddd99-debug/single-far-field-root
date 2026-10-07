from pathlib import Path
from decimal import Decimal as D, getcontext
import math, cmath, json, time
getcontext().prec=85
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
N=110
def trig(x):
    s=x; c=D(1); u=x; v=D(1)
    for m in range(1,400):
        u *= -x*x/D((2*m)*(2*m+1)); v *= -x*x/D((2*m-1)*(2*m))
        s+=u; c+=v
        if abs(u)+abs(v)<D('1e-78'): break
    return s,c
def jy(x,n=N):
    x=D(str(x)); s,c=trig(x)
    y=[-c/x, -c/x**2-s/x]
    for l in range(1,n): y.append(D(2*l+1)/x*y[-1]-y[-2])
    j=[]; lead=D(1)
    for l in range(n+1):
        if l: lead*=x/D(2*l+1)
        u=lead; v=u
        for m in range(1,400):
            u*=-x*x/D(2*m*(2*l+2*m+1)); v+=u
            if abs(u)<D('1e-80')*max(abs(lead),D('1e-80')): break
        j.append(v)
    return [float(t) for t in j],[float(t) for t in y]
def coeff(a):
    j,y=jy(a)
    return [-(2*l+1)*1j**l*j[l]/complex(j[l],y[l]) for l in range(N+1)]
def polys(mu):
    P=[1.,mu]
    for l in range(1,N): P.append(((2*l+1)*mu*P[-1]-l*P[-2])/(l+1))
    return P
def vals(a,r,mu,c=None):
    c=coeff(a) if c is None else c; j,y=jy(r); P=polys(mu)
    us=sum(c[l]*complex(j[l],y[l])*P[l] for l in range(N+1))
    return cmath.exp(1j*r*mu)+us,us
t0=time.time(); out=[]
for a in [1,3,5,10,20]:
    cc=coeff(a); best=(0,None); minimum=(1e9,None)
    for f in [1.001,1.01,1.03,1.1,1.25,1.5,2,3]:
        r=a*f; j,y=jy(r); h=[complex(j[l],y[l]) for l in range(N+1)]
        for m in range(401):
            mu=-1+2*m/400; P=polys(mu)
            us=sum(cc[l]*h[l]*P[l] for l in range(N+1)); u=cmath.exp(1j*r*mu)+us
            if abs(us)>best[0]: best=(abs(us),[r,mu,u.real,u.imag])
            if abs(u)/(r-a)>0 and abs(u)/(r-a)<minimum[0]: minimum=(abs(u)/(r-a),[r,mu,u.real,u.imag])
    out.append({'a':a,'max_abs_us':best,'min_abs_u_div_gap':minimum})
result={'status':'exploratory floating output, not certificate','N':N,'decimal_radial_precision':85,'seconds':time.time()-t0,'results':out}
(p/'probe.json').write_bytes(json.dumps(result,indent=2).encode())
print(json.dumps(result,indent=2))
