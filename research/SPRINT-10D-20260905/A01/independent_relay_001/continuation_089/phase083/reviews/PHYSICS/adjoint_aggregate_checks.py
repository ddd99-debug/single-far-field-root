"""Nonauthor exact adjoint norm, final error-product and constant checks."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import json,hashlib
OUT=Path(__file__).resolve().parent; A3=OUT.parent.parent/'tasks'/'A3'
names=['ADJOINT_PROBE.json','ADJOINT_CERTIFICATE.json','FINAL_BOUNDS.json']
probe,cert,final=[json.loads((A3/n).read_text(),parse_float=str) for n in names]
def point(record,side):return F(int(record[side+'_num']),1<<record['denominator_power_two'])
lo=lambda r:point(r,'lo');hi=lambda r:point(r,'hi')
atan=lambda x,n:sum(((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(n)),F(0))
pi_lo=16*atan(F(1,5),80)-4*atan(F(1,239),81)
pi_hi=16*atan(F(1,5),81)-4*atan(F(1,239),80)
assert 3<pi_lo<pi_hi<F(22,7)
def sqrt_hi(q):
    den=1<<320
    n=isqrt((q.numerator*den*den)//q.denominator)
    if F(n*n,den*den)<q:n+=1
    return F(n,den)
W2=sum(((F(a)**2+F(b)**2)/F(2*n+1) for n,(a,b) in enumerate(probe['w_coefficients'])),F(0))
assert len(probe['w_coefficients'])==25 and W2>0
assert lo(cert['w_norm'])**2<=4*pi_lo*W2
assert hi(cert['w_norm'])**2>=4*pi_hi*W2
area_root=sqrt_hi(512*pi_hi)
side_checks=[]
for r in cert['records']:
    e0,e1=hi(r['forward_trace_sup']),hi(r['forward_trace_deriv_sup'])
    a0,a1=hi(r['adjoint_trace_sup']),hi(r['adjoint_trace_deriv_sup'])
    eq,et=hi(r['primal_normal_error_L2']),hi(r['adjoint_normal_error_L2'])
    q,t=hi(r['primal_trial_normal_L2']),hi(r['adjoint_trial_normal_L2'])
    assert eq>=area_root*(F(40,29)*e1+7*e0)
    assert et>=area_root*(F(40,29)*a1+7*a0)
    assert hi(r['density_product_error'])>=eq*t+et*q+eq*et
    assert hi(r['actual_pairing_error'])>=area_root*e0*(t+et)
    side_checks.append({'side':r['side'],'normal_error_bridge':True,'all_three_product_terms':True,'pairing_error':True})
density_hi=sum((hi(r['trial_density_L1'])+hi(r['density_product_error']) for r in cert['records']),F(0))
density_lo=max(F(0),sum((lo(r['trial_density_L1'])-hi(r['density_product_error']) for r in cert['records']),F(0)))
assert density_hi==hi(cert['density_L1_sum'])==F(final['actual_density_L1_upper'])
assert density_lo==F(final['actual_density_L1_lower'])
assert lo(cert['actual_pairing'])==F(final['actual_pairing_lower'])>190
assert 0<hi(cert['w_norm'])==F(final['actual_w_norm_upper'])<F(1001,1000)
assert density_hi<150 and density_lo>0
for r in final['budget_lower_expressions']:
    assert F(r['strict_lower'])==F(1000,1001)*(190-150*F(r['H']))
assert F(final['normal_budget_exact_cancellation_strict_lower'])==F(190,150)
for name,hash_value in final['binding'].items():
    assert hashlib.sha256((A3/name).read_bytes()).hexdigest()==hash_value
result={'scope':'Independent exact final norm and physical error aggregation; whole-wall jet/tail certificate source separately audited by ANALYSIS.',
        'input_hashes':{n:hashlib.sha256((A3/n).read_bytes()).hexdigest() for n in names},
        'w_norm_independently_enclosed':True,'checks':side_checks,'one_sided_semantics_preserved':True,
        'simple_constants':{'A':190,'B':150,'N':'1001/1000'},'first_order_strict_cancellation_budget':'H>19/(15k)',
        'nonlinear_conclusion':False}
(OUT/'adjoint_aggregate_checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
