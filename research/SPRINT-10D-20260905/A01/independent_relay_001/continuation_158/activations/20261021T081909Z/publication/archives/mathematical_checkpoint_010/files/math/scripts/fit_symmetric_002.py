"""Revised equal-area ring dictionary. Floating diagnostics, not certificates."""
from fit_symmetric_001 import boundary,orbit,matrix,diagnostic,points,ROOT
import numpy as np,json,time
O=ROOT/'results/c158/fit_002';O.mkdir(exist_ok=True)
def rings(n):
    out=[]
    for i in range(n):
        t=-1+(2*i+1)/n;h=np.sqrt(1-t*t)
        m=max(1,round(np.pi*n*h/8))
        p=(np.arange(m)+.5)/m*np.pi/4
        out.extend(np.stack([np.full(m,t),h*np.cos(p),h*np.sin(p)],axis=-1))
    return boundary(np.array(out))
def main():
    src=orbit(np.concatenate([.75*rings(42),.5*rings(8)]))
    x=points(65,33);check=points(81,39)
    for k in [12.5,16.5]:
        t0=time.perf_counter();A=matrix(x,src,k);rhs=-np.exp(1j*k*x[:,0])
        U,S,Vh=np.linalg.svd(A,full_matrices=False)
        for rc in [1e-8,1e-9,1e-10]:
            keep=S>S[0]*rc;c=Vh[keep,:].conj().T@((U[:,keep].conj().T@rhs)/S[keep])
            bd,tan=diagnostic(check,src,c,k)
            rec=dict(status='FLOATING_CANDIDATE_ONLY',kappa=k,groups=len(src),source_count=8*len(src),rank=int(sum(keep)),rcond=rc,
                coefficient_l1=float(sum(abs(c))),sampled_boundary_max=bd,sampled_tangent_max=tan,elapsed_seconds=time.perf_counter()-t0)
            print(json.dumps(rec),flush=True)
            np.savez(O/f'anchor_{k}_{rc}.npz',sources=src,coefficient=c)
            (O/f'anchor_{k}_{rc}.json').write_text(json.dumps(rec,indent=2)+'\n')
if __name__=='__main__':main()
