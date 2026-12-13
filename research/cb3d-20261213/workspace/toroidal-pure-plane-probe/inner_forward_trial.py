"""Axisymmetric direct scattering approximation on each trial's actual inner wall."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from ring_trace_trial import fourier, radials, paired, rms
import numpy as np


class AxialShapeSearch:
    def __init__(self, config, count, source_count, order, shift, outer_count=None):
        self.cfg = config
        self.n = count
        self.m = 2 * config.degree + 1
        self.nsrc = source_count
        self.theta = (np.arange(count)+shift)*2*np.pi/count
        if outer_count is None:
            outer_count = count
        self.out_theta = (np.arange(outer_count)+shift+0.211)*2*np.pi/outer_count
        self.source_theta = (np.arange(source_count)+0.157)*2*np.pi/source_count
        self.fi = fourier(self.theta, config.degree)
        self.fo = fourier(self.out_theta, config.degree)
        self.fs = fourier(self.source_theta, config.degree)
        phi = (np.arange(order)+0.5)*np.pi/order
        self.versine = 2*np.sin(phi/2)**2

    def kernel(self, theta, radius, sources, derivatives):
        major = self.cfg.major
        rho, z = major+np.cos(theta)*radius, np.sin(theta)*radius
        sine, cosine = np.sin(self.source_theta), np.cos(self.source_theta)
        sr, sz = major+cosine*sources, sine*sources
        hr = rho[:,None] - sr
        hz = z[:,None] - sz
        dot = self.versine
        r = np.sqrt((hr*hr+hz*hz)[:,:,None]+2*rho[:,None,None]*sr[None,:,None]*dot)
        kn = np.exp(1j*r)/r
        matrix = kn.mean(axis=2)
        inc = np.exp(1j*z)
        if not derivatives:
            return matrix, inc, None, None
        factor = kn * (1j*r-1) / r**2
        obs = np.mean(factor * ((hr[:,:,None]+sr[None,:,None]*dot)*np.cos(theta)[:,None,None]
                                +hz[:,:,None]*np.sin(theta)[:,None,None]),axis=2)
        src = np.mean(factor * ((-hr[:,:,None]+rho[:,None,None]*dot)*cosine[None,:,None]
                                -hz[:,:,None]*sine[None,:,None]),axis=2)
        return matrix, inc, obs, src

    def geometry(self, params):
        cfg, m = self.cfg, self.m
        inner, di = radials(params[:m],self.fi,cfg.inner)
        source_base, ds = radials(params[:m],self.fs,cfg.inner)
        inner_outer, doi = radials(params[:m],self.fo,cfg.inner)
        frac, df = radials(params[m:],self.fo,cfg.fraction)
        # The second meridian is an everywhere strictly positive separation
        # from the first. The radial gap may vary smoothly all around the torus.
        available = cfg.major-cfg.clearance-inner_outer-cfg.gap
        outer = inner_outer+cfg.gap+frac*available
        return inner,outer,source_base*cfg.source_fraction,di,ds*cfg.source_fraction,(1-frac[:,None])*doi,available[:,None]*df

    def field(self,params,derivatives=False):
        ai,ao,rs,di,ds,doi,do = self.geometry(params)
        ki,pi,oi,si = self.kernel(self.theta,ai,rs,derivatives)
        ko,po,oo,so = self.kernel(self.out_theta,ao,rs,derivatives)
        u,s,v = np.linalg.svd(ki,full_matrices=False)
        ix = s > s[0]*self.cfg.cutoff
        pinv = (v[ix,:].conj().T / s[ix]) @ u[:,ix].conj().T
        coef = pinv @ -pi
        vi = pi+ki@coef
        vo = po+ko@coef
        if not derivatives:
            return vi,vo,coef,s
        linear_i = (1j*np.sin(self.theta)*pi+oi@coef)[:,None]*di+(si*coef[None,:])@ds
        dr_out = 1j*np.sin(self.out_theta)*po+oo@coef
        # First derivative of the overdetermined least-squares fit, including
        # the adjoint-residual term when all retained singular values are used.
        cprime = -pinv@linear_i
        sid_adj = (si.conj().T@vi)[:,None]*ds
        oid_adj = oi.conj().T@(vi[:,None]*di)
        cprime -= pinv@(pinv.conj().T@(sid_adj+oid_adj))
        ji = ki@cprime+linear_i
        jo_i = (dr_out[:,None]*doi + (so*coef[None,:])@ds) + ko@cprime
        jo_o = dr_out[:,None]*do
        iweight = self.cfg.inner_weight
        r = np.concatenate([iweight*vi/np.sqrt(len(vi)),vo/np.sqrt(len(vo))])
        jac = np.block([[iweight*ji/np.sqrt(len(vi)),np.zeros_like(ji)],
                        [jo_i/np.sqrt(len(vo)),jo_o/np.sqrt(len(vo))]])
        return r, jac, coef, s


def main(cfg):
    rng = np.random.default_rng(cfg.seed)
    m = 2*cfg.degree+1
    bas = np.ones(m)
    for j in range(1,cfg.degree+1):
        bas[2*j-1:2*j+1]=1/(1+j*j/2)
    params=np.ravel(rng.normal(size=(2,m))*cfg.variation*bas)
    if cfg.resume:
        inp=json.loads(Path(cfg.resume).read_text(encoding="utf8"))
        last=np.array(inp["parameters"]).reshape(2,-1)
        k=min(m,last.shape[1])
        params=np.zeros((2,m))
        params[:,:k]=last[:,:k]
        params=params.ravel()
    model=AxialShapeSearch(cfg,cfg.points,cfg.sources,cfg.quadrature,0)
    damp=cfg.damping
    hist=[]
    penalty=np.tile(1./bas,2)
    for it in range(cfg.steps):
        r,j,c,s=model.field(params,True)
        norm=float(np.linalg.norm(r))
        realj=np.vstack([j.real,j.imag])
        h=realj.T@realj
        g=realj.T@np.concatenate([r.real,r.imag])
        ok=False
        for _ in range(6):
            dp=np.linalg.solve(h+np.diag((damp*penalty)**2),-g)
            dp*=min(1,cfg.maxstep/max(1e-14,float(np.max(abs(dp)))))
            vi,vo,_,_=model.field(params+dp)
            trial=np.hypot(cfg.inner_weight*rms(vi),rms(vo))
            if trial<norm-1.e-12:
                params+=dp
                damp=max(0.002,damp*0.76)
                ok=True
                break
            damp*=2.5
        hist.append([it,norm,float(np.linalg.norm(c)),float(s[-1]/s[0]),damp,ok])
        if it%5==0 or not ok:
            print("forward",cfg.seed,it,round(norm,7),round(np.linalg.norm(c),3),flush=True)
        if not ok:break
    vi,vo,c,s=model.field(params)
    independent=AxialShapeSearch(cfg,2*cfg.points+1,cfg.sources+14,2*cfg.quadrature+1,0.477)
    ri,ro,c2,s2=independent.field(params)
    # Test each set of coefficients independently on an interleaved grid.
    def validation(fitted,count,source_count,coeff):
        other=AxialShapeSearch(cfg,count,source_count,2*cfg.quadrature+3,0.573)
        ai,ao,rs,*_=other.geometry(params)
        ki,pi,_,_=other.kernel(other.theta,ai,rs,False)
        ko,po,_,_=other.kernel(other.out_theta,ao,rs,False)
        return [rms(pi+ki@coeff),rms(po+ko@coeff),float(np.max(abs(pi+ki@coeff))),float(np.max(abs(po+ko@coeff)))]
    vals=validation(model,2*cfg.points+9,cfg.sources,c)
    vals2=validation(independent,3*cfg.points+9,cfg.sources+14,c2)
    result={"status":"exploratory numerical forward fits, no exact root",
            "arguments":vars(cfg),"parameters":params.tolist(),"trajectory":hist,
            "outer_rms_training":rms(vo),"inner_rms_training":rms(vi),
            "inner_outer_rms_and_max_heldout":vals,
            "refined_inner_outer_rms_and_max_heldout":vals2,
            "source_strengths_real_imag":paired(c),"refined_strengths_real_imag":paired(c2),
            "singular_values":s.tolist(),"refined_singular_values":s2.tolist()}
    Path(cfg.out).write_text(json.dumps(result,indent=2)+"\n",encoding="utf8")
    print(cfg.out,vals,vals2,flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for key,value in dict(points=51,sources=34,quadrature=100,steps=40,degree=4,seed=7).items():
        p.add_argument("--"+key,type=int,default=value)
    for key,value in dict(major=8.1,source_fraction=0.69,clearance=0.36,gap=0.46,
                          variation=0.58,damping=0.045,maxstep=0.25,cutoff=2e-11,inner_weight=2.1).items():
        p.add_argument("--"+key.replace("_","-"),type=float,default=value)
    p.add_argument("--inner",nargs=2,type=float,default=[1.8,4.9])
    p.add_argument("--fraction",nargs=2,type=float,default=[0.19,0.91])
    p.add_argument("--out",required=True)
    p.add_argument("--resume")
    cfg=p.parse_args()
    if not (0<cfg.source_fraction<1 and 0<cfg.inner[0]<cfg.inner[1]<cfg.major-cfg.clearance-cfg.gap
            and 0<cfg.fraction[0]<cfg.fraction[1]<1):p.error("invalid strictly nested geometry")
    main(cfg)
