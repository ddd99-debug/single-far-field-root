"""Floating candidate construction only. No sampled residual is a certificate."""
from pathlib import Path
import numpy as np,json,math,time,hashlib
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
O=ROOT/'results/c158/fit_001';O.mkdir(exist_ok=True)
def boundary(theta):
    a=np.sum(theta**4,axis=-1)
    return theta*np.sqrt(2/(1+np.sqrt(1+4*a)))[...,None]
def points(nt,np_):
    t=np.polynomial.legendre.leggauss(nt)[0]
    phi=(np.arange(np_)+.5)/np_*(np.pi/4)
    t,p=np.meshgrid(t,phi,indexing='ij');t=t.ravel();p=p.ravel()
    h=np.sqrt(1-t*t)
    return boundary(np.stack([t,h*np.cos(p),h*np.sin(p)],axis=-1))
def orbit(base):
    out=[]
    for swap in [False,True]:
        for a in [-1,1]:
            for b in [-1,1]:
                z=base.copy()
                if swap:z=z[:,[0,2,1]]
                z[:,1]*=a;z[:,2]*=b;out.append(z)
    return np.stack(out,axis=1)
def matrix(x,sources,k):
    # Eight exact sign/swap images, each gets 1/8 of the group coefficient.
    rr=np.linalg.norm(x[:,None,None,:]-sources[None,:,:,:],axis=-1)
    return np.sum(np.exp(1j*k*rr)/(32*np.pi*rr),axis=2)
def diagnostic(x,sources,coef,k):
    m=0.;t=0.
    for start in range(0,len(x),128):
        xx=x[start:start+128];d=xx[:,None,None,:]-sources[None,:,:,:]
        r=np.linalg.norm(d,axis=-1)
        kern=np.exp(1j*k*r)/(32*np.pi*r)
        u=np.exp(1j*k*xx[:,0])+np.sum(kern*coef[None,:,None],axis=(1,2))
        grad=np.sum((kern*(1j*k-1/r)/r*coef[None,:,None])[...,None]*d,axis=(1,2))
        grad[:,0]+=1j*k*np.exp(1j*k*xx[:,0])
        n=4*xx**3+2*xx;n/=np.linalg.norm(n,axis=1)[:,None]
        grad-=np.sum(grad*n,axis=1)[:,None]*n
        m=max(m,float(np.max(abs(u))));t=max(t,float(np.max(np.linalg.norm(grad,axis=1))))
    return m,t
def main():
    src=orbit(np.concatenate([.75*points(28,10),.5*points(8,4)]))
    x=points(48,24);check=points(67,31)
    meta=dict(status='FLOATING_CANDIDATE_ONLY',sources=len(src)*8,groups=len(src),collocation=len(x),check_points=len(check),
      exact_symmetry='sign changes in coordinates2,3 and their swap',coefficient_one_incidence=True)
    (O/'SETUP.json').write_text(json.dumps(meta,indent=2)+'\n')
    for k in [12.5,14.5,16.5]:
        t0=time.perf_counter();A=matrix(x,src,k);rhs=-np.exp(1j*k*x[:,0])
        c,res,rank,sv=np.linalg.lstsq(A,rhs,rcond=1e-11)
        bd,tan=diagnostic(check,src,c,k)
        rho=np.linspace(.7524,5/6,31)
        rs=np.sqrt((np.sqrt(5)-1)/2)
        obs=np.concatenate([np.stack([np.zeros_like(rho),rs/rho,np.zeros_like(rho)],axis=1),
                            np.stack([-rs/rho,np.zeros_like(rho),np.zeros_like(rho)],axis=1)])
        val=np.exp(1j*k*obs[:,0])+matrix(obs,src,k)@c
        rec=dict(kappa=k,rank=int(rank),smallest_kept_singular=float(sv[rank-1]),
          coefficient_l1=float(np.sum(abs(c))),sampled_boundary_max=bd,sampled_tangent_max=tan,
          old_point_real_min=float(val[:31].real.min()),old_point_modulus_min=float(abs(val[:31]).min()),
          minus_incident_axis_modulus_min=float(abs(val[31:]).min()),elapsed_seconds=time.perf_counter()-t0)
        print(json.dumps(rec),flush=True)
        np.savez(O/f'anchor_{k}.npz',sources=src,coefficient=c,observation_rho=rho,observations=val)
        (O/f'anchor_{k}.json').write_text(json.dumps(rec,indent=2)+'\n')
if __name__=='__main__':main()
