from pathlib import Path
import json, math, cmath, time
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
exec((p/'probe.py').read_text().split('t0=time.time(); out=[]')[0])
N=160
def allv(a,r,mu,cc):
    j,y=jy(r,N); h=[complex(j[l],y[l]) for l in range(N+1)]; P=polys(mu)
    E=cmath.exp(1j*r*mu); u=E; ur=1j*mu*E; um=1j*r*E
    for l in range(N+1):
        hp=-h[1] if l==0 else h[l-1]-(l+1)/r*h[l]
        pp=0 if l==0 else l*(P[l-1]-mu*P[l])/(1-mu*mu)
        u+=cc[l]*h[l]*P[l]; ur+=cc[l]*hp*P[l]; um+=cc[l]*h[l]*pp
    g=r-a
    return u/g, ur/g-u/(g*g),um/g
def co(a):
    j,y=jy(a,N)
    return [-(2*l+1)*1j**l*j[l]/complex(j[l],y[l]) for l in range(N+1)]
out=[];t0=time.time()
for a in [5,10,20,40]:
    cc=co(a); found=[]; fails=0
    for f in [1.02,1.1,1.3,1.7,2.5,4]:
        for mu0 in [.8,.9,.95,.98,.99,.995,.998]:
            r=a*f;mu=mu0
            for step in range(25):
                if not a*1.000001<r<200*a or not -.999999<mu<.999999: break
                u,ur,um=allv(a,r,mu,cc)
                if abs(u)<1e-12:
                    z=r*mu;rho=r*math.sqrt(1-mu*mu)
                    if all(abs(r-q['r'])+abs(mu-q['mu'])>1e-4 for q in found):
                        found.append({'r':r,'mu':mu,'rho':rho,'z':z,'residual':abs(u),'J':ur.real*um.imag-um.real*ur.imag})
                    break
                det=ur.real*um.imag-um.real*ur.imag
                if abs(det)<1e-20: break
                dr=(-u.real*um.imag+um.real*u.imag)/det
                dm=(-ur.real*u.imag+u.real*ur.imag)/det
                fac=min(1.,.4*(r-a)/(abs(dr)+1e-30),.4*(1-abs(mu))/(abs(dm)+1e-30))
                r+=fac*dr;mu+=fac*dm
    out.append({'a':a,'roots':found})
result={'status':'exploratory Newton only, not certificate','seconds':time.time()-t0,'N':N,'results':out}
(p/'roots.json').write_bytes(json.dumps(result,indent=2).encode());print(json.dumps(result,indent=2))
