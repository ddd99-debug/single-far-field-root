"""Direct free two-wall screening with a fixed p. Every amplitude is outgoing.
The calibrated variant is a comparison for the code, never physical evidence.
An independent grid and inner-only refit are required. No finite test certifies equality.
"""
import sys, os
from pathlib import Path
home=Path(__file__).resolve().parent
sys.path.insert(0,str(home/"local-computational-libraries"))
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[k]="1"
import numpy as np
import json, time
from scipy.special import spherical_yn as yn, spherical_jn as jn
from scipy.optimize import least_squares, brentq
from numpy.polynomial.chebyshev import chebvander
from numpy.polynomial.legendre import legvander

def H(l,r):
    return jn(l,r)+1j*yn(l,r)

def radii(order,period):
    def gap(x):
        r=x+period*np.pi
        return (H(order,r)*H(order,x).conjugate()).imag
    xx=np.geomspace(.08,55.,240)
    a=[brentq(gap,x,y) for x,y in zip(xx,xx[1:]) if gap(x)*gap(y)<0]
    return [(x,x+period*np.pi) for x in a if .4<x<19.]

def summary(z):
    return [float(np.sqrt(np.mean(abs(u)**2))) for u in np.array_split(z,2)]+[float(np.abs(z).max())]

class Match:
    def __init__(self,pair,n_modes,deg,n_grid,seed_l,admixture,offset=.5):
        self.center=np.array([pair[0],pair[1]-pair[0]])
        self.span=self.center*np.array([.64,.915])
        self.L=np.arange(n_modes)
        self.t=np.cos(np.pi*(np.arange(n_grid)+offset)/n_grid)
        self.T=chebvander(self.t,deg)
        self.P=legvander(self.t,n_modes-1)
        self.mu=np.tile(self.t,2)
        self.table=np.tile(self.P,(2,1))
        self.reg=np.tile(3e-5*(1+np.arange(deg+1)**2),2)
        self.l=seed_l
        self.eps=admixture
        self.baseH=H(self.L,pair[0])
    def assemble(self,x):
        h=np.tanh(self.T@x.reshape(2,-1).T)
        u=self.center+self.span*h
        a,g=u.T
        r=np.r_[a,a+g]
        d=((1-h*h)*self.span).T[:,:,None]*self.T
        Dr=np.block([[d[0],np.zeros_like(d[0])],[d[0],d[1]]])
        R=r[:,None]
        W=H(self.L,R)
        V=W*self.table/self.baseH
        D=(W*(self.L/R)-H(self.L+1,R))*self.table/self.baseH
        p=np.exp(1j*r*self.mu)
        dp=1j*self.mu*p
        if self.eps!=1:
            # Smooth two-degree incoming wave on a known shell doublet.
            z=(jn(0,r)+1j*jn(self.l,r)*self.table[:,self.l])
            dz=jn(0,r,True)+1j*jn(self.l,r,True)*self.table[:,self.l]
            p=self.eps*p+(1-self.eps)*z
            dp=self.eps*dp+(1-self.eps)*dz
        return V,D,p,dp,Dr,u
    def fit(self,x):
        V,D,p,dp,Dr,u=self.assemble(x)
        scale=np.linalg.norm(V,axis=0)
        q,s,vh=np.linalg.svd(V/scale,full_matrices=False)
        inv=vh.conj().T/s
        beta=-(inv@(q.conj().T@p))
        alpha=beta/scale
        res=V@alpha+p
        # Exact derivative of the complex LS residual for real wall changes.
        F=Dr*(D@alpha+dp)[:,None]
        adj=((D/scale).conj().T*res)@Dr
        J=F-q@(q.conj().T@F+inv.conj().T@adj)
        return res,J,alpha,u,s[0]/s[-1]
    def run(self,x,steps):
        reg=self.reg*np.sqrt(len(self.t))
        def f(z):
            y,J,_,_,_=self.fit(z)
            self.J=np.vstack([J.real,J.imag,np.diag(reg)])
            return np.r_[y.real,y.imag,reg*z]
        z=least_squares(f,x,jac=lambda _:self.J,method='trf',max_nfev=steps,ftol=1e-11,gtol=1e-11,xtol=1e-11)
        return z.x,z.nfev,float(z.optimality)

def assess(obj,x,pair,deg,ell,eps):
    res,J,c,u,cond=obj.fit(x)
    nm=len(c)
    check=Match(pair,nm,deg,len(obj.t)*4+3,ell,eps,.17165)
    V,_,p,_,_,uv=check.assemble(x)
    held=summary(V@c+p)
    # Solve whole inner-wall fit separately, with extra angular orders and
    # different nodes. A large gap signals a joint residual with no support
    # from the actual inner scattering problem.
    cp=Match(pair,nm+7,deg,len(obj.t)*2+7,ell,eps,.6072)
    ci=Match(pair,nm+7,deg,len(obj.t)*5+1,ell,eps,.368)
    V0,_,p0,*_=cp.assemble(x)
    Vk,_,pk,*_=ci.assemble(x)
    M=V0[:len(cp.t)]
    n=np.linalg.norm(M,axis=0)
    b=np.linalg.lstsq(M/n,-p0[:len(cp.t)],rcond=1e-12)[0]/n
    return dict(train=summary(res),check=held,inner_only=summary(Vk@b+pk),
                condition=float(cond),min_r_gap=uv.min(axis=0).tolist(),
                max_r_gap=uv.max(axis=0).tolist(),x=x.tolist())

def experiment(folder):
    folder.mkdir(exist_ok=True)
    rng=np.random.default_rng(16497)
    for ell in (3,5,7,8,10,12,15,17):
        choices=radii(ell,2)
        if not choices: continue
        pair=choices[-1]
        if pair[0]>18: continue
        deg=9
        n=int(np.ceil(pair[1]))+15
        for trial in range(3):
            x=np.zeros(2*deg+2)
            if trial==2:
                x.reshape(2,-1)[:,:5]=rng.normal(scale=.23,size=(2,5))
            rows=[]
            path=([0,.01,.10,.33,.67,1.] if trial==0 else [1.])
            for eps in path:
                inst=Match(pair,n,deg,n*2+1,ell,eps)
                if eps==0:
                    rngvec=rng.normal(size=x.shape)
                    exact=inst.fit(x)[1]@rngvec
                    sec=(inst.fit(x+1e-6*rngvec)[0]-inst.fit(x-1e-6*rngvec)[0])/2e-6
                    assert np.linalg.norm(exact-sec)<2e-5*np.linalg.norm(exact)
                    assert max(summary(inst.fit(x)[0]))<1e-8
                x,steps,opt=inst.run(x,60)
                info=assess(inst,x,pair,deg,ell,eps)
                rows.append(dict(seed=ell,pair=pair,trial=trial,wall_degree=deg,n=n,unit_plane_weight=eps,steps=steps,grad=opt,**info))
                if eps==1:
                    print(ell,trial,'pair',np.round(pair,3),'joint',np.round(info['check'],4),'inner',np.round(info['inner_only'],4),'cond',format(info['condition'],'.2e'),flush=True)
            (folder/('ell%d_trial%d.json'%(ell,trial))).write_text(json.dumps(rows,indent=2),encoding='utf8')
if __name__=='__main__':
    experiment(home/'free-axial-screen-16')
