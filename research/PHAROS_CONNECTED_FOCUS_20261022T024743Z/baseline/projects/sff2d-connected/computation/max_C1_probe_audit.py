"""Audit the SAME frozen C1 seed/endpoint, without another optimization.
Report unscaled finite corrections and exact rational geometry budgets.
All source/inverse values remain nonvalidated numerical evidence.
"""
import json
import pathlib
from fractions import Fraction
import numpy as np
from scipy.linalg import svd
import max_C1_full_source_probe as p

root=pathlib.Path(__file__).parent
data=json.loads((root/'max_C1_full_source_probe/result.json').read_text())
endpoint=np.array(data['endpoint'])
weights=np.array([1+m*m for m,z in p.KIN+p.KOUT],float)
records={}
for name,co in [('seed',p.seed()),('endpoint',endpoint)]:
    ev=p.evaluate(co,192,True)
    base=p.evaluate(p.seed(),192,False)
    e=p.pack(1j*base['bn']);e/=np.linalg.norm(e)
    f=p.project(p.pack(ev['phi']),e)
    jac=p.project(p.pack(ev['jac']),e)/weights[None,:]
    u,s,vh=svd(jac,full_matrices=False)
    keep=s>1e-7*s[0]
    dc=-(vh[keep].T@((u[:,keep].T@f)/s[keep]))/weights
    frac=[Fraction(str(float(x))) for x in co]
    si=sum(abs(x) for x in frac[1:p.NIN]);so=sum(abs(x) for x in frac[p.NIN+1:])
    amin=frac[0]-si;amax=frac[0]+si;bmin=frac[p.NIN]-so
    gap=bmin-amax-Fraction(1,2)
    records[name]=dict(full_l2=float(np.linalg.norm(p.pack(ev['phi']))),
        projected_l2=float(np.linalg.norm(f)),finite_lsq_unpaid_l2=float(np.linalg.norm(f-u[:,keep]@(u[:,keep].T@f))),
        finite_smax=float(s[0]),finite_smin=float(s[-1]),retained_rank=int(keep.sum()),
        unscaled_inner_l1=float(np.sum(np.abs(dc[:p.NIN]))),
        unscaled_outer_l1=float(np.sum(np.abs(dc[p.NIN:]))),
        inner_normal_sample_min=float(np.min(np.abs(ev['q']))),
        outer_normal_sample_min=float(np.min(np.abs(ev['bn']/ev['go']['speed']))),
        exact_decimal_geometry={k:str(v) for k,v in dict(inner_mean=frac[0],inner_abs_sum=si,
            outer_mean=frac[p.NIN],outer_abs_sum=so,inner_min=amin,inner_max=amax,outer_min=bmin,gap=gap).items()},
        exact_checks=dict(inner_min_gt_076=amin>Fraction(76,100),gap_gt_165=gap>Fraction(165,100)))
out=dict(status='FINITE_SOLVER_DISCOVERY_PLUS_EXACT_RATIONAL_GEOMETRY_ARITHMETIC',records=records,
         coefficients=[str(float(x)) for x in endpoint],keys=p.KIN+p.KOUT)
(root/'max_C1_probe_audit.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
