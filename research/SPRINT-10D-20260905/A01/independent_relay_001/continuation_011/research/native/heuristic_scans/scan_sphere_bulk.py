"""Exploratory float-only full field scan; not an interval certificate."""
import cmath, json, math
from pathlib import Path

def hs(x,N):
    vals=[-1j*cmath.exp(1j*x)/x,-cmath.exp(1j*x)*(1+1j/x)/x]
    for n in range(1,N): vals.append((2*n+1)*vals[-1]/x-vals[-2])
    return vals

def js(x,n):
    term=x**n/math.prod(range(1,2*n+2,2));terms=[term]
    for j in range(1,150):
        term *= -x*x/(2*j*(2*n+2*j+1))
        terms.append(term)
        if abs(term)<1e-25*max(abs(terms[0]),1e-300):break
    return math.fsum(terms)

def field(a,r,c,N=60):
    ha,hr=hs(a,N),hs(r,N)
    p=[1.,c];v=[0.,1.]
    for n in range(1,N):
        p.append(((2*n+1)*c*p[-1]-n*p[-2])/(n+1))
        v.append(((2*n+1)*(p[-2]+c*v[-1])-n*v[-2])/(n+1))
    u=cmath.exp(1j*r*c);uz=1j*u
    for n in range(N+1):
        b=(2*n+1)*1j**n*js(a,n)/ha[n]
        hprime = -hr[1] if n==0 else hr[n-1]-(n+1)*hr[n]/r
        u-=b*hr[n]*p[n]
        uz-=b*(c*hprime*p[n]+(1-c*c)/r*hr[n]*v[n])
    return u,uz,(u.conjugate()*uz).imag

out=[]
for a in [.25,.5,1.,2.,3.,5.,8.,10.]:
    vals=[]
    for j in range(1,41):
        r=a+j/5
        for i in range(81):
            c=-1+i/40
            u,uz,J=field(a,r,c)
            vals.append((J,r,c,u,uz))
    J,r,c,u,uz=min(vals,key=lambda x:x[0])
    rec={'radius':a,'Jz':J,'r':r,'c':c,'U':[u.real,u.imag],'Uz':[uz.real,uz.imag]}
    print(json.dumps(rec),flush=True);out.append(rec)
Path(__file__).with_suffix('.log.json').write_text(json.dumps(out,indent=2))
