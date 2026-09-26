"""Uncertified staircase finite-volume spectral diagnostic for exact beta2 E+.
No physical matching or spectral enclosure is claimed.
"""
import json, time
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from math import comb
from pathlib import Path

bp_s=['-0.03787222063511271','0.8769244502230195','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2']
bm_s=['-0.2','0.6123484839476737','-0.2','-0.2','-0.2','-0.2','-0.2','1.6397690588037537','1.8']
bp=np.array([float(x) for x in bp_s]); bm=np.array([float(x) for x in bm_s])
def inside(rho,z,center,b):
    rr=np.hypot(rho,z-center)
    mu=np.divide(z-center,rr,out=np.zeros_like(rr),where=rr!=0)
    t=(mu+1)/2
    rad=6+sum(b[j]*comb(8,j)*t**j*(1-t)**(8-j) for j in range(9))
    return rr<rad
out={'scope':'UNCERTIFIED floating-point finite-volume staircase diagnostic only','k':1,'beta_plus_exact_strings':bp_s,'beta_minus_exact_strings':bm_s,'rows':[]}
for h in [.2,.1,.05,.025]:
    nr=round(10/h); nz=round(20/h)
    rho=(np.arange(nr)+.5)*h
    z=-10+(np.arange(nz)+.5)*h
    R,Z=np.meshgrid(rho,z,indexing='ij')
    mask=inside(R,Z,2,bp)&~inside(R,Z,-2,bm)
    ii,jj=np.nonzero(mask); count=len(ii)
    index=-np.ones(mask.shape,dtype=int); index[ii,jj]=np.arange(count)
    rows=[]; cols=[]; vals=[]
    for n,(i,j) in enumerate(zip(ii,jj)):
        rows.append(n); cols.append(n); vals.append(4/h**2)
        for di,dj in [(1,0),(-1,0),(0,1),(0,-1)]:
            i2,j2=i+di,j+dj
            if 0<=i2<nr and 0<=j2<nz and mask[i2,j2]:
                v=-1/h**2 if not di else -(rho[i]+di*h/2)/(h**2*np.sqrt(rho[i]*rho[i2]))
                rows.append(n); cols.append(index[i2,j2]); vals.append(v)
    A=coo_matrix((vals,(rows,cols)),shape=(count,count)).tocsr()
    start=time.time(); lam,vec=eigsh(A,k=6,sigma=1,which='LM',tol=1e-11)
    order=np.argsort(lam); lam=lam[order]; vec=vec[:,order]
    residual=[float(np.linalg.norm(A@vec[:,q]-lam[q]*vec[:,q])) for q in range(6)]
    row={'h':h,'nodes':count,'axisymmetric_eigenvalue_estimates':lam.tolist(),'algebraic_residual_norms':residual,'elapsed_seconds':time.time()-start}
    out['rows'].append(row); print(json.dumps(row),flush=True)
Path(__file__).with_name('spectral_diagnostic_output.json').write_text(json.dumps(out,indent=2))
