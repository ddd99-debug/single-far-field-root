import math, cmath, json
from pathlib import Path
p=Path(__file__).resolve().parent

def jseq(x,N):
    a=1.;out=[]
    for l in range(N+1):
        if l:a*=x/(2*l+1)
        s=term=1.
        for m in range(1,400):
            term*=-x*x/(2*m*(2*l+2*m+1)); s+=term
            if abs(term)<1e-18*max(1,abs(s)):break
        out.append(a*s)
    return out

def hseq(x,N):
    e=cmath.exp(1j*x);v=[-1j*e/x,-e*(x+1j)/(x*x)]
    for l in range(1,N):v.append((2*l+1)/x*v[-1]-v[-2])
    return v

def leg(mu,N):
    v=[1.,mu];w=[0.,1.]
    for l in range(1,N):
        v.append(((2*l+1)*mu*v[-1]-l*v[-2])/(l+1))
        w.append(((2*l+1)*(v[-2]+mu*w[-1])-l*w[-2])/(l+1))
    return v,w

def field(a,r,mu,N=80):
    ja=jseq(a,N);ha=hseq(a,N);hr=hseq(r,N+1);P,D=leg(mu,N)
    u=cmath.exp(1j*r*mu);ur=1j*mu*u;um=1j*r*u
    for l in range(N+1):
        c=-(2*l+1)*1j**l*ja[l]/ha[l]
        u+=c*hr[l]*P[l]
        ur+=c*(l/r*hr[l]-hr[l+1])*P[l]
        um+=c*hr[l]*D[l]
    uz=mu*ur+(1-mu*mu)/r*um
    jr=(u.conjugate()*ur).imag;jz=(u.conjugate()*uz).imag
    return {'a':a,'r':r,'mu':mu,'N':N,'U':[u.real,u.imag],'Uz':[uz.real,uz.imag],'Jz':jz,'Jr':jr}

if __name__=='__main__':
    data=[]
    N=65; angles=[(-1+2*q/100,*leg(-1+2*q/100,N)) for q in range(101)]
    for a in [.5,1.,2.,3.,5.,8.,10.,15.]:
        ja=jseq(a,N);ha=hseq(a,N);c=[-(2*l+1)*1j**l*ja[l]/ha[l] for l in range(N+1)]
        best={'Jz':1e100}
        for step in range(1,101):
            r=a+.03+step*.12;hr=hseq(r,N+1)
            radial=[c[l]*hr[l] for l in range(N+1)]
            deriv=[c[l]*(l/r*hr[l]-hr[l+1]) for l in range(N+1)]
            for mu,P,D in angles:
                u0=cmath.exp(1j*r*mu)
                u=u0+sum(v*q for v,q in zip(radial,P))
                ur=1j*mu*u0+sum(v*q for v,q in zip(deriv,P))
                um=1j*r*u0+sum(v*q for v,q in zip(radial,D))
                uz=mu*ur+(1-mu*mu)/r*um
                z=(u.conjugate()*uz).imag
                if z<best['Jz']:best={'a':a,'r':r,'mu':mu,'Jz':z}
        data.append(best);print(best,flush=True)
    best=min(data,key=lambda v:v['Jz'])
    checks=[field(best['a'],best['r'],best['mu'],N) for N in [40,60,80,100]]
    out={'status':'exploratory floating values, not certificates','grid_minima':data,'rechecks':checks}
    (p/'probe.json').write_bytes(json.dumps(out,indent=2).encode());print(json.dumps(checks,indent=2))
