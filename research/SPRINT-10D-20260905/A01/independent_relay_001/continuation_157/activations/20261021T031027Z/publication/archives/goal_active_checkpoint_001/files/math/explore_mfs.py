"""Floating diagnostics only. Exact quartic boundary; outgoing interior sources.
Run with the user-designated bundled Python. No certificate is produced here.
"""
import numpy as np
import json, time, os, sys
from pathlib import Path

OUT=Path(__file__).resolve().parent
def fibonacci(n, offset=0.5):
    j=np.arange(n)+offset
    z=1-2*j/n
    a=j*(np.pi*(3-np.sqrt(5)))
    return np.column_stack((np.sqrt(1-z*z)*np.cos(a),np.sqrt(1-z*z)*np.sin(a),z))
def boundary(t):
    a=np.sum(t**4,axis=1)
    r=np.sqrt(2/(1+np.sqrt(1+4*a)))
    return r[:,None]*t
def kernel(x,z,k,grad=False):
    diff=x[:,None,:]-z[None,:,:]
    r=np.linalg.norm(diff,axis=2)
    val=np.exp(1j*k*r)/(4*np.pi*r)
    if grad: return val, val[:,:,None]*(1j*k-1/r)[:,:,None]*diff/r[:,:,None]
    return val
def evaluate(x,z,c,k):
    p=np.exp(1j*k*x[:,0]); vals=[]; grads=[]
    for lo in range(0,len(x),256):
        xx=x[lo:lo+256]; v,dv=kernel(xx,z,k,True)
        pp=np.exp(1j*k*xx[:,0]); gg=np.einsum('ijk,j->ik',dv,c)
        gg[:,0]+=1j*k*pp
        vals.append(pp+v@c); grads.append(gg)
    return np.concatenate(vals),np.concatenate(grads)
def run(n,alpha):
    start=time.time(); rho=153/200; k=129/8; kap=rho*k
    z=alpha*boundary(fibonacci(n))
    y=boundary(fibonacci(2*n+17,0.37))
    mat=kernel(y,z,kap); rhs=-np.exp(1j*kap*y[:,0])
    c,res,rank,sing=np.linalg.lstsq(mat,rhs,rcond=1e-13)
    test=boundary(fibonacci(8000,0.19)); g,gg=evaluate(test,z,c,kap)
    normal=4*test**3+2*test; normal/=np.linalg.norm(normal,axis=1)[:,None]
    tang=gg-normal*np.sum(normal*gg,axis=1)[:,None]
    rs=np.sqrt((np.sqrt(5)-1)/2)
    obs=rs*np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]])
    h,_=evaluate(obs/rho,z,c,kap)
    rec=dict(status='FLOATING_DIAGNOSTIC_ONLY',n=n,alpha=alpha,rho=rho,k=k,kappa=kap,
             rank=int(rank),singular_min=float(sing[-1]),singular_max=float(sing[0]),
             coefficient_l1=float(np.sum(abs(c))),coefficient_max=float(max(abs(c))),
             collocation_max=float(max(abs(mat@c-rhs))),sample_value_max=float(max(abs(g))),
             sample_tangent_max=float(max(np.linalg.norm(tang,axis=1))),
             observation_points=obs.tolist(),observation_values=[[v.real,v.imag] for v in h],
             observation_abs=abs(h).tolist(),seconds=time.time()-start,
             pid=os.getpid(),python=sys.executable,numpy=np.__version__)
    stem=f'exploration_n{n}_a{alpha:.2f}'
    np.savez(OUT/(stem+'.npz'),sources=z,coefficients=c,rho=rho,k=k,kappa=kap)
    (OUT/(stem+'.json')).write_text(json.dumps(rec,indent=2),encoding='utf8')
    print(json.dumps(rec),flush=True)
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 400
    alpha=float(sys.argv[2]) if len(sys.argv)>2 else .65
    run(n,alpha)
