import json, time, sys
import numpy as np
from scipy.linalg import solve
from pathlib import Path
out=Path(__file__).parent
def surf(R,a,eps,ph,th):
    ph,th=np.broadcast_arrays(ph,th)
    h=1+eps*(np.sin(ph)+0.37*np.sin(2*ph+th)+0.23*np.cos(3*ph-2*th))
    hp=eps*(np.cos(ph)+0.74*np.cos(2*ph+th)-0.69*np.sin(3*ph-2*th))
    ht=eps*(0.37*np.cos(2*ph+th)+0.46*np.sin(3*ph-2*th))
    rr=a*h; rp=a*hp; rt=a*ht
    c,s=np.cos(ph),np.sin(ph); C,S=np.cos(th),np.sin(th)
    rho=R+rr*C
    x=np.stack((rho*c,rho*s,rr*S),-1)
    xp=np.stack((rp*C*c-rho*s,rp*C*s+rho*c,rp*S),-1)
    xt=np.stack(((rt*C-rr*S)*c,(rt*C-rr*S)*s,rt*S+rr*C),-1)
    normal=np.cross(xp,xt); normal/=np.linalg.norm(normal,axis=-1)[...,None]
    return x.reshape(-1,3),normal.reshape(-1,3)
def G(x,y,normal=None):
    z=x[:,None,:]-y[None,:,:]; r=np.linalg.norm(z,axis=2)
    g=np.exp(1j*r)/(4*np.pi*r)
    if normal is None:return g
    return g*(1j-1/r)*np.einsum('ijk,ik->ij',z,normal)/r
def run(R,a,eps,inc,np_,nt):
    p=(2*np.pi*np.arange(np_)/np_)[:,None]; t=(2*np.pi*np.arange(nt)/nt)[None,:]
    x,n=surf(R,a,eps,p,t); y,_=surf(R,0.65*a,eps,p,t)
    d=np.array([np.sin(inc),0,np.cos(inc)])
    rhs=-np.exp(1j*x@d)
    mat=G(x,y)
    coeff=solve(mat,rhs,assume_a='gen',check_finite=False)
    p2=(2*np.pi*(np.arange(np_)+0.37)/np_)[:,None];t2=(2*np.pi*(np.arange(nt)+0.43)/nt)[None,:]
    xx,nn=surf(R,a,eps,p2,t2)
    residual=np.exp(1j*xx@d)+G(xx,y)@coeff
    ph=2*np.pi*np.arange(4*np_+1)/(4*np_)
    qs=[];stats=[]
    for th in [0,np.pi/2,np.pi,3*np.pi/2]:
        xq,nq=surf(R,a,eps,ph,th)
        q=1j*(nq@d)*np.exp(1j*xq@d)+G(xq,y,nq)@coeff
        winding=float(np.sum(np.angle(q[1:]/q[:-1]))/(2*np.pi))
        stats.append(dict(theta=float(th),winding=winding,min_abs=float(np.min(abs(q))),max_phase_step=float(np.max(abs(np.angle(q[1:]/q[:-1]))))))
        qs.append(q.tolist())
    return dict(R=R,a=a,eps=eps,inc=inc,nphi=np_,ntheta=nt,collocation_residual=float(np.max(abs(mat@coeff-rhs))),oversampled_residual=float(np.max(abs(residual))),coeffnorm=float(np.linalg.norm(coeff)),loops=stats)
cases=[]
for R,a in [(3.,.8),(5.,1.2),(7.,1.5),(3.,1.5)]:
 for eps in [.15,.35,.5]:
  for inc in [0.,.7,1.4]:
   cases.append((R,a,eps,inc,24,12))
results=[]
for i,args in enumerate(cases):
    t=time.time()
    try:r=run(*args);r['seconds']=time.time()-t
    except Exception as e:r={'case':args,'error':repr(e)}
    results.append(r)
    print(json.dumps(r),flush=True)
    (out/'torus_scan.json').write_text(json.dumps(results,indent=2))
