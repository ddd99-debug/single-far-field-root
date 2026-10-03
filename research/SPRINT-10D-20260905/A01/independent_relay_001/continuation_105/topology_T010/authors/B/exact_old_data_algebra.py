"""Small rational algebra on old directed endpoint data; no Bessel/linear solve."""
from fractions import Fraction as F
from pathlib import Path
import json

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[4]
CERT = ROOT / 'inputs/c105/C095_v003/reproducibility/reproduction_001/CERT.json'
old = json.loads(CERT.read_text(encoding='utf-8'))

def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[1],-a[0])
def sub(a,b): return add(a,neg(b))
def mul(a,b):
    p=[x*y for x in a for y in b]
    return min(p),max(p)
def scale(a,b): return mul(a,(b,b))
def det(a,b): return sub(mul(a[0],b[1]),mul(a[1],b[0]))
def frac(x): return str(x.numerator)+'/'+str(x.denominator)
def out(a): return [frac(x) for x in a]

ends=old['endpoint_certificates'][1:]
mats=[[[tuple(F(x) for x in a) for a in row] for row in e['compatibility_matrix']] for e in ends]
cols=[[[mat[r][j] for r in range(2)] for j in range(2)] for mat in mats]
delta=[[sub(cols[1][j][r],cols[0][j][r]) for r in range(2)] for j in range(2)]
secants=[[scale(delta[j][r],F(100)) for r in range(2)] for j in range(2)]
chord_derivs=[scale(add(det(delta[0],cols[e][1]),det(cols[e][0],delta[1])),F(100)) for e in range(2)]
rho=F(1,10**18); qp=F(21,200); ar=F(21,800)
s=sum((qp**(2*k) for k in range(4)),F(0)); den=1-F(1001,1000)*rho
first_tail=F(32)*(s+4*ar*qp**3+F(18,100)*4*s)/den
second_tail=F(256)*s/den
den_log=10*(1+ar*qp**3)/den
gap=F(94546); width=F(1,100); curvature_threshold=2*gap/width**2
naive_lower=4*F(46400)**2
payload={
 'scope':'Exact rational endpoint algebra and tail constants only. NO root/derivative certificate.',
 'source':'inputs/c105/C095_v003/reproducibility/reproduction_001/CERT.json',
 'C21_secant_strictly_above_46400':secants[0][1][0]>46400,
 'chord_derivative_endpoint_intervals': [out(x) for x in chord_derivs],
 'chord_derivatives_below_minus_7000000':all(x[1]<-7000000 for x in chord_derivs),
 'det_delta_interval':out(det(delta[0],delta[1])),
 'first_tail_coefficient':frac(first_tail),
 'first_tail_coefficient_below_64':first_tail<64,
 'second_tail_coefficient':frac(second_tail),
 'second_tail_coefficient_below_300':second_tail<300,
 'den_log_coefficient':frac(den_log),
 'den_log_coefficient_below_11':den_log<11,
 'old_global_inverse_upper_below_8':F(5623,1000)/(1-F(288140,1000000))<8,
 'sufficient_det_curvature_threshold':frac(curvature_threshold),
 'naive_max_entry_curvature_majorant_forced_above':frac(naive_lower),
 'naive_majorant_cannot_meet_threshold':naive_lower>curvature_threshold,
 'seed_complex_defect_upper':frac(F(289,1000)*F(208,100)),
 'seed_complex_inverse_upper_below_15':F(5623,1000)/(1-F(289,1000)*F(208,100))<15,
 'new_scattering_solves':0,'old_certificate_replays':0,'parameter_scans':0,
}
BASE.joinpath('EXACT_OLD_DATA_ALGEBRA.json').write_text(json.dumps(payload,indent=2)+'\n',encoding='utf-8')
print(json.dumps(payload,indent=2))
