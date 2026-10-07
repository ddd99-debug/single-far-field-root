import numpy as np, math, cmath, json, time
from pathlib import Path
ROOT=Path(__file__).parent

def coeff(x,L=None):
    if L is None: L=max(32,int(x+7*x**(1/3)+35))
    h=np.empty(L+1,dtype=complex); hp=np.empty(L+1,dtype=complex)
    h[0]=-1j*cmath.exp(1j*x)/x
    h[1]=-cmath.exp(1j*x)*(1+1j/x)/x
    for l in range(1,L): h[l+1]=(2*l+1)/x*h[l]-h[l-1]
    hp[0]=-h[1]
    for l in range(1,L+1): hp[l]=h[l-1]-(l+1)/x*h[l]
    l=np.arange(L+1); c=(2*l+1)*(1j**l)/h
    return c,-c*hp/h

def evaluate(x,mu,L=None):
    c,cx=coeff(x,L)
    p0=1.; p1=mu; d0=0.; d1=1.
    f=c[0]+c[1]*p1; fx=cx[0]+cx[1]*p1; fm=c[1]
    for l in range(1,len(c)-1):
        p2=((2*l+1)*mu*p1-l*p0)/(l+1)
        d2=((2*l+1)*(p1+mu*d1)-l*d0)/(l+1)
        f+=c[l+1]*p2;fx+=cx[l+1]*p2;fm+=c[l+1]*d2
        p0,p1=p1,p2;d0,d1=d1,d2
    return f,fx,fm

def newton(x,mu):
    for it in range(35):
        if not 0.1<x<300 or not -0.999999<mu<0.999999:return None
        f,fx,fm=evaluate(x,mu)
        jac=np.array([[fx.real,fm.real],[fx.imag,fm.imag]])
        try:step=np.linalg.solve(jac,np.array([f.real,f.imag]))
        except np.linalg.LinAlgError:return None
        if np.max(np.abs(step))<1e-9 and abs(f)>1e-9*x*x:return None
        if np.max(np.abs(step))<1e-9:return (float(x),float(mu),float(abs(f)),float(np.linalg.det(jac)),it)
        scale=max(1,abs(step[0])/min(x/2,5),abs(step[1])/0.2)
        step/=scale
        x-=step[0];mu-=step[1]
    return None

if __name__=='__main__':
    roots=[];t=time.time()
    for x0 in np.linspace(.5,100,160):
      for m0 in np.linspace(-.98,.98,31):
        r=newton(x0,m0)
        if r and all(abs(r[0]-s[0])+abs(r[1]-s[1])>1e-5 for s in roots):
            roots.append(r); print('ROOT',r,flush=True)
      if int(x0)%10==0: print('progress',x0,len(roots),time.time()-t,flush=True)
    (ROOT/'roots_diagnostic.json').write_text(json.dumps(roots,indent=2))
    print('DONE',len(roots),time.time()-t)
