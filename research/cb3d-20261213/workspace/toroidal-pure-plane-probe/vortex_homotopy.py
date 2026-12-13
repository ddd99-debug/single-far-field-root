"""Follow a meridional vortex eigenmode to a coefficient-one axial incident plane."""
from __future__ import annotations

import argparse
import ctypes
import json
import os
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np
from axisym_dirichlet_trial import AxialDirichlet, rms


def next_bessel_node(a,order):
    lib=ctypes.CDLL("ucrtbase")
    jn,yn=lib._jn,lib._yn
    for f in (jn,yn):
        f.restype=ctypes.c_double
        f.argtypes=[ctypes.c_int,ctypes.c_double]
    ja,ya=jn(order,a),yn(order,a)
    def val(r):return jn(order,r)*ya-yn(order,r)*ja
    lo=a+1e-5
    for k in range(1,400):
        hi=a+k*0.06
        if val(hi)*val(lo)<0:break
        lo=hi
    else:raise ValueError("no annular zero in search interval")
    for _ in range(60):
        mid=(hi+lo)/2
        if val(mid)*val(lo)>0:lo=mid
        else:hi=mid
    return (hi+lo)/2


class LocalHelmholtzLoad:
    def __init__(self,cfg):
        self.cfg=cfg
        alpha=2*np.pi*(np.arange(cfg.spectrum)+0.293)/cfg.spectrum
        self.lam=np.cos(alpha)
        self.tau=np.sin(alpha)
        self.weight=(cfg.amplitude*np.sqrt(np.pi*cfg.radius)*np.exp(1j*(cfg.order*alpha+cfg.chi))
                     /(1j**cfg.order * cfg.spectrum))
        self.coeffs=np.zeros((cfg.series+1,len(alpha)),dtype=complex)
        self.coeffs[0]=1
        self.coeffs[1]=1j*self.lam
        for n in range(cfg.series-1):
            cm=self.coeffs[n-1] if n else 0
            self.coeffs[n+2]=(-(n+1)**2*self.coeffs[n+1]/cfg.major
                              -self.lam**2*(self.coeffs[n]+cm/cfg.major))/((n+2)*(n+1))

    def field(self,rho,z,mix):
        pp=np.exp(1j*z)
        if mix==1:return pp,np.zeros_like(pp),1j*pp
        x=(rho-self.cfg.major)[:,None]
        t=np.zeros((len(rho),len(self.lam)),dtype=complex)
        tx=np.zeros_like(t)
        for c in self.coeffs[::-1]:
            tx=tx*x+t
            t=t*x+c
        expz=np.exp(1j*z[:,None]*self.tau)*self.weight
        h=np.sum(expz*t,axis=1)
        hx=np.sum(expz*tx,axis=1)
        hz=np.sum(expz*(1j*self.tau)*t,axis=1)
        return (1-mix)*h+mix*pp,(1-mix)*hx,(1-mix)*hz+mix*1j*pp


class ContinuationField(AxialDirichlet):
    def __init__(self,cfg,n,quad,load,shift=0.,outer_count=None):
        super().__init__(cfg,n,quad,shift,outer_count)
        self.load=load
        self.mix=0.
    def incident(self,rho,z):
        return self.load.field(rho,z,self.mix)


def raw_at(val,limits):
    return np.arctanh((2*val-sum(limits))/(limits[1]-limits[0]))


def solve(model,p,cfg):
    damp=cfg.damping
    weights=np.tile([1.]+[1+(j/3.)**2 for j in range(1,cfg.degree+1) for _ in range(2)],2)
    history=[]
    for i in range(cfg.steps):
        u,j,diag=model.field(p,True)
        val=rms(u); realj=np.vstack([j.real,j.imag])/np.sqrt(len(u))
        h=realj.T@realj
        g=realj.T@np.r_[u.real,u.imag]/np.sqrt(len(u))
        ok=False
        for _ in range(7):
            dp=np.linalg.solve(h+np.diag((damp*weights)**2),-g)
            dp*=min(1.,cfg.maxstep/max(1.e-14,float(np.max(abs(dp)))))
            trial=rms(model.field(p+dp)[0])
            if trial<val-1.e-12:
                p+=dp;damp=max(0.00035,damp*.72);ok=True;break
            damp*=2.5
        history.append([i,val,diag["single_double_outer_disagreement"],damp,ok])
        if not ok or val<1.e-8:break
    return p,history


def main(cfg):
    cfg.b=next_bessel_node(cfg.radius,cfg.order)
    width=cfg.b-cfg.radius
    cfg.inner=[cfg.radius*cfg.amin,cfg.radius*cfg.amax]
    cfg.gap_bounds=[width*cfg.gmin,width*cfg.gmax]
    assert cfg.inner[1]+cfg.gap_bounds[1]<cfg.major
    m=2*cfg.degree+1
    p=np.zeros(2*m)
    p[0]=raw_at(cfg.radius,cfg.inner)
    p[m]=raw_at(width,cfg.gap_bounds)
    if cfg.resume:
        old=np.array(json.loads(Path(cfg.resume).read_text(encoding="utf8"))["stages"][cfg.resume_stage]["parameters"]).reshape(2,-1)
        common=min(m,old.shape[1]);curr=p.reshape(2,-1);curr[:,:common]=old[:,:common]
    load=LocalHelmholtzLoad(cfg)
    model=ContinuationField(cfg,cfg.points,cfg.quadrature,load)
    independent=ContinuationField(cfg,cfg.points+32,cfg.quadrature+44,load,.437,2*cfg.points+13)
    stages=[]
    for mix in cfg.mixes:
        model.mix=independent.mix=mix
        before=rms(model.field(p)[0])
        p,hist=solve(model,p,cfg)
        u,diag=model.field(p)
        check,diag2=independent.field(p)
        row={"mix":mix,"parameters":p.tolist(),"initial_rms":before,"training_rms":rms(u),
             "heldout_rms":rms(check),"heldout_max":float(np.max(abs(check))),"training_checks":diag,
             "refined_checks":diag2,"steps":hist}
        stages.append(row)
        Path(cfg.out).write_text(json.dumps({"status":"floating point exploration only",
            "intermediate_load":"local regular cylindrical Helmholtz solution; only mix=1 is the original unit plane",
            "arguments":vars(cfg),"stages":stages},indent=2)+"\n",encoding="utf8")
        print("mode",cfg.order,"a",cfg.radius,"mix",mix,"before",round(before,7),
              "refined",round(rms(check),7),"max",round(float(max(abs(check))),6),
              "check",round(diag2["single_double_outer_disagreement"],6),flush=True)


if __name__=="__main__":
    g=argparse.ArgumentParser()
    for k,v in dict(points=48,quadrature=100,spectrum=48,series=90,steps=26,degree=6,order=1,resume_stage=-1).items():
        g.add_argument("--"+k.replace("_","-"),type=int,default=v)
    for k,v in dict(major=36.,radius=4.5,chi=0.,amplitude=1.0,amin=.40,amax=1.8,gmin=.32,gmax=2.55,
                    damping=.028,maxstep=.24,eta=1.).items():
        g.add_argument("--"+k,type=float,default=v)
    g.add_argument("--mixes",type=float,nargs="+",default=[0,.04,.10,.20,.38,.63,.83,1])
    g.add_argument("--out",required=True)
    g.add_argument("--resume")
    args=g.parse_args()
    main(args)
