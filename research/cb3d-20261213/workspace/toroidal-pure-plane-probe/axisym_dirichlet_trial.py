"""Physical axial Dirichlet solver on toroidal meridians, with log product integration."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np
from ring_trace_trial import rms


def profile(theta, coefficients, bounds):
    m=(len(coefficients)-1)//2
    columns=[np.ones_like(theta)]
    first=[np.zeros_like(theta)]
    second=[np.zeros_like(theta)]
    for j in range(1,m+1):
        a,b=np.cos(j*theta),np.sin(j*theta)
        columns.extend((a,b));first.extend((-j*b,j*a));second.extend((-j*j*a,-j*j*b))
    f=np.column_stack(columns)
    val=np.tanh(f@coefficients)
    mid=(bounds[1]+bounds[0])/2
    span=(bounds[1]-bounds[0])/2
    deriv=span*(1-val*val)
    slope=np.column_stack(first)@coefficients
    return (mid+span*val,deriv*slope,deriv*(np.column_stack(second)@coefficients-2*val*slope*slope),
            deriv[:,None]*f)


def meridian(theta, coef, cfg):
    a,da,dda,da_param=profile(theta,coef,cfg.inner)
    u,v=np.cos(theta),np.sin(theta)
    rho,z=cfg.major+a*u,a*v
    dr,dz=da*u-a*v,da*v+a*u
    ddr,ddz=(dda-a)*u-2*da*v,(dda-a)*v+2*da*u
    length=np.sqrt(dr*dr+dz*dz)
    nr,nz=dz/length,-dr/length
    return rho,z,length,nr,nz,(ddr*nr+ddz*nz)/(2*length**2),a,da_param


def ellip_k_complement(complement):
    # K(m)=pi/(2 AGM(1,sqrt(1-m))); diagonal is replaced analytically.
    upper=np.ones_like(complement)
    lower=complement.copy()
    for _ in range(7):
        upper,lower=(upper+lower)/2,np.sqrt(upper*lower)
    return np.pi/(2*upper)


class AxialDirichlet:
    def __init__(self,cfg,count,angles,shift=0.,outer_count=None):
        self.cfg=cfg
        self.n=count
        self.theta=(np.arange(count)+shift)*2*np.pi/count
        no=count if outer_count is None else outer_count
        self.out=(np.arange(no)+shift+0.173)*2*np.pi/no
        self.phase=np.pi*(np.arange(angles)+.5)/angles
        self.versine=2*np.sin(self.phase/2)**2
        self.sin2=np.sin(self.phase/2)**2
        diff=self.theta[:,None]-self.theta
        self.logw=np.zeros_like(diff)
        for j in range(1,count//2):self.logw+=np.cos(j*diff)/j
        self.logw=(-4*np.pi/count)*(self.logw+np.cos((count//2)*diff)/count)
        wall_sine=4*np.sin(diff/2)**2
        np.fill_diagonal(wall_sine,1.0)
        self.logsin=np.log(wall_sine)

    def operators(self,geo):
        rho,z,ln,nr,nz,curv,*_=geo
        n,dx=self.n,2*np.pi/self.n
        hr=rho[:,None]-rho
        hz=z[:,None]-z
        delta2=hr**2+hz**2
        l=np.sqrt(delta2+4*rho[:,None]*rho)
        safe=np.sqrt(delta2)/l
        np.fill_diagonal(safe,1.0)
        kfun=ellip_k_complement(safe)
        sw=rho*ln
        coeff=-sw[None,:]/(2*np.pi*l)
        smooth=sw[None,:]*kfun/(np.pi*l)-coeff*self.logsin
        np.fill_diagonal(smooth,ln/(2*np.pi)*np.log(8*rho/ln))
        s0=coeff*self.logw+dx*smooth
        # E(m) computed by its bounded regular angular integral.
        delta_safe=delta2.copy()
        np.fill_diagonal(delta_safe,1.0)
        frac=(hr*nr[None,:]+hz*nz[None,:])/delta_safe
        np.fill_diagonal(frac,curv)
        b1=nr/(2*rho)
        frac+=b1[None,:]
        dist=np.sqrt(delta2[:,:,None]+2*rho[:,None,None]*rho[None,:,None]*self.versine)
        efun=(np.pi/2)*(dist/l[:,:,None]).mean(axis=2)
        d0=dx*sw[None,:]/(np.pi*l)*frac*efun - b1[None,:]*s0
        f=np.expm1(1j*dist)
        sdynamic=dx*(sw[None,:]/2)*(f/dist).mean(axis=2)
        dotn=(hr[:,:,None]-rho[:,None,None]*self.versine)*nr[None,:,None]+hz[:,:,None]*nz[None,:,None]
        ddynamic=dx*(sw[None,:]/2)*((f-1j*dist*(1+f))*dotn/(dist**3)).mean(axis=2)
        return s0+sdynamic,d0+ddynamic

    def outside(self,geo,outer):
        cfg=self.cfg
        rho,z,ln,nr,nz,*_=geo
        co,si=np.cos(self.out),np.sin(self.out)
        rx,zx=cfg.major+outer*co,outer*si
        hr,hz=rx[:,None]-rho,zx[:,None]-z
        arg=hr[:,:,None]**2+hz[:,:,None]**2+2*rx[:,None,None]*rho[None,:,None]*self.versine
        dist=np.sqrt(arg)
        exponential=np.exp(1j*dist)
        a=exponential*(1-1j*dist)/(arg*dist)
        dotn=(hr[:,:,None]-rx[:,None,None]*self.versine)*nr[None,:,None]+hz[:,:,None]*nz[None,:,None]
        dotr=(hr[:,:,None]+rho[None,:,None]*self.versine)*co[:,None,None]+hz[:,:,None]*si[:,None,None]
        measure=np.pi/self.n*rho*ln
        so=measure[None,:]*(exponential/dist).mean(axis=2)
        do=measure[None,:]*(dotn*a).mean(axis=2)
        neg_sr=measure[None,:]*(dotr*a).mean(axis=2)
        return so,do,neg_sr,np.exp(1j*zx)

    def incident(self,rho,z):
        plane=np.exp(1j*z)
        return plane,np.zeros_like(plane),1j*plane

    def field(self,params,derivative=False):
        m=len(params)//2
        g=meridian(self.theta,params[:m],self.cfg)
        rho,z,ln,nr,nz,_,a,da=g
        ai_on_o,_,_,da_o=profile(self.out,params[:m],self.cfg.inner)
        if hasattr(self.cfg,"gap_bounds"):
            width,_,_,width_jac=profile(self.out,params[m:],self.cfg.gap_bounds)
            outer=ai_on_o+width
            outer_inner_jac=da_o
            outer_own_jac=width_jac
        else:
            frac,_,_,df=profile(self.out,params[m:],self.cfg.fraction)
            avail=self.cfg.major-self.cfg.clearance-ai_on_o-self.cfg.gap
            outer=ai_on_o+self.cfg.gap+frac*avail
            outer_inner_jac=(1-frac[:,None])*da_o
            outer_own_jac=avail[:,None]*df
        sout,dout,minus_sr,_=self.outside(g,outer)
        po,pro,pzo=self.incident(self.cfg.major+outer*np.cos(self.out),outer*np.sin(self.out))
        swall,dwall=self.operators(g)
        cfg=self.cfg
        plane,pri,pzi=self.incident(rho,z)
        mass=rho*ln
        lhs=0.5*np.eye(self.n)+dwall-1j*cfg.eta*swall
        lhs_q=0.5*np.eye(self.n)+dwall.T*(mass[None,:]/mass[:,None])-1j*cfg.eta*swall
        q=np.linalg.solve(lhs_q,nr*pri+nz*pzi-1j*cfg.eta*plane)
        phi=np.linalg.solve(lhs,-plane)
        exterior=dout-1j*cfg.eta*sout
        u=po+exterior@phi
        u_single=po-sout@q
        inner_rep=plane-swall@q
        diag={"single_double_outer_disagreement":rms(u-u_single),"single_inner_equation":rms(inner_rep),
              "density_rms":rms(q),"inner_min_radius":float(min(a)),"inner_max_radius":float(max(a)),
              "outer_min_gap":float(min(outer-ai_on_o)), "outer_max_gap":float(max(outer-ai_on_o))}
        if not derivative:return u,diag
        material_shift=-q[:,None]*(a/ln)[:,None]*da
        us=exterior@np.linalg.solve(lhs,material_shift)
        uo=np.cos(self.out)*pro+np.sin(self.out)*pzo+minus_sr@q
        jac=np.column_stack([us+uo[:,None]*outer_inner_jac, uo[:,None]*outer_own_jac])
        return u,jac,diag


def run(cfg):
    rng=np.random.default_rng(cfg.seed)
    m=2*cfg.degree+1
    weights=np.tile([1.0]+[1+(j/2.)**2 for j in range(1,cfg.degree+1) for _ in range(2)],2)
    p=rng.normal(size=2*m)*cfg.variation/weights
    if cfg.resume:
        d=json.loads(Path(cfg.resume).read_text(encoding="utf8"))
        old=np.array(d["parameters"]).reshape(2,-1)
        k=min(m,old.shape[1]);p=np.zeros((2,m));p[:,:k]=old[:,:k];p=p.ravel()
    field=AxialDirichlet(cfg,cfg.points,cfg.quadrature)
    if cfg.deriv_check:
        u,j,_=field.field(p,True)
        v=rng.normal(size=len(p));v/=np.linalg.norm(v)
        h=0.0001
        aa=field.field(p+h*v)[0];bb=field.field(p-h*v)[0]
        d=(aa-bb)/(2*h)
        print("relative shape derivative error",rms(d-j@v)/rms(d),flush=True)
    damp=cfg.damping
    hist=[]
    for i in range(cfg.steps):
        u,j,diag=field.field(p,True)
        f=rms(u); n=len(u)
        jr=np.vstack([j.real,j.imag])/np.sqrt(n)
        gram=jr.T@jr
        rhs=jr.T@np.r_[u.real,u.imag]/np.sqrt(n)
        ok=False
        for _ in range(6):
            dp=np.linalg.solve(gram+np.diag((damp*weights)**2),-rhs)
            dp*=min(1,cfg.maxstep/max(1.e-14,float(np.max(abs(dp)))))
            fu=rms(field.field(p+dp)[0])
            if fu<f-1e-12:
                p+=dp;damp=max(cfg.min_damping,damp*.73);ok=True;break
            damp*=2.4
        hist.append([i,f,diag["single_double_outer_disagreement"],damp,ok])
        if i%8==0 or not ok:print("CFIE",cfg.seed,i,f,diag["single_double_outer_disagreement"],flush=True)
        if not ok:break
    checks=[]
    for count,quad,shift in [(cfg.points,cfg.quadrature,0),(cfg.points+32,cfg.quadrature+32,.293),(2*cfg.points,2*cfg.quadrature,.449)]:
        check=AxialDirichlet(cfg,count,quad,shift,outer_count=2*count+3)
        u,diag=check.field(p)
        checks.append({"meridian_points":count,"azimuthal_quadrature":quad,"outer_rms":rms(u),
                       "outer_max":float(max(abs(u))),**diag})
    Path(cfg.out).write_text(json.dumps({"status":"floating point exploration, full problem open","arguments":vars(cfg),
            "parameters":p.tolist(),"trajectory":hist,"refinements":checks},indent=2)+"\n",encoding="utf8")
    print(cfg.out,checks[-1],flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k,v in dict(points=48,quadrature=64,steps=48,degree=4,seed=7).items():p.add_argument("--"+k,type=int,default=v)
    for k,v in dict(major=8.1,clearance=.36,gap=.65,variation=.55,damping=.055,min_damping=.001,
                    maxstep=.3,eta=1.).items():p.add_argument("--"+k.replace("_","-"),type=float,default=v)
    p.add_argument("--inner",nargs=2,type=float,default=[1.8,4.9])
    p.add_argument("--fraction",nargs=2,type=float,default=[.19,.91])
    p.add_argument("--out",required=True)
    p.add_argument("--resume")
    p.add_argument("--deriv-check",action="store_true")
    cfg=p.parse_args()
    if cfg.points%2 or not(0<cfg.inner[0]<cfg.inner[1]<cfg.major-cfg.clearance-cfg.gap and 0<cfg.fraction[0]<cfg.fraction[1]<1 and cfg.eta>0):p.error("invalid grid, coupling, or nesting bounds")
    run(cfg)
