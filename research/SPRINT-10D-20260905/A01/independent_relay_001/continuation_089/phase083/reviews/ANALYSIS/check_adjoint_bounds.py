"""Independent rational reconstruction of A3 physical errors and clean bounds."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import json,hashlib,shutil
O=Path(__file__).resolve().parent;A=O.parents[1]/'tasks'/'A3';D=O/'independent_a3'
for name in ['ADJOINT_CERTIFICATE.json','FINAL_BOUNDS.json','STATEMENT.md','PROOF.md']:
 shutil.copy2(A/name,D/('author_'+name))
c=json.loads((D/'author_ADJOINT_CERTIFICATE.json').read_text());final=json.loads((D/'author_FINAL_BOUNDS.json').read_text())
S=1<<256
def lo(v):return F(int(v['lo_num']),1<<v['denominator_power_two'])
def hi(v):return F(int(v['hi_num']),1<<v['denominator_power_two'])
def asum(q,n):return sum((F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n)),F(0))
pi_upper=16*asum(5,101)-4*asum(239,100)
def sqrt_up(v):
 n=v.numerator*S*S;d=v.denominator;m=isqrt(n//d)
 return F(m+(m*m*d<n),S)
area=sqrt_up(512*pi_upper);rows=[];B=F(0);B_low=F(0)
for r in c['records']:
 eq=area*(F(40,29)*hi(r['forward_trace_deriv_sup'])+7*hi(r['forward_trace_sup']))
 et=area*(F(40,29)*hi(r['adjoint_trace_deriv_sup'])+7*hi(r['adjoint_trace_sup']))
 qn=hi(r['primal_trial_normal_L2']);tn=hi(r['adjoint_trial_normal_L2'])
 product=eq*tn+et*qn+eq*et
 pairing=area*hi(r['forward_trace_sup'])*(tn+et)
 checks={'primal_error':eq<=hi(r['primal_normal_error_L2']),'adjoint_error':et<=hi(r['adjoint_normal_error_L2']),'product_error':product<=hi(r['density_product_error']),'pairing_error':pairing<=hi(r['actual_pairing_error'])}
 assert all(checks.values()),checks
 B+=hi(r['trial_density_L1'])+hi(r['density_product_error'])
 B_low+=lo(r['trial_density_L1'])-hi(r['density_product_error'])
 rows.append({'side':r['side'],'checks':checks,'product_error_display':float(product),'pairing_error_display':float(pairing)})
A_lower=lo(c['actual_pairing']);N=hi(c['w_norm']);assert 0<lo(c['w_norm'])<=N<F(1001,1000)
assert A_lower>190 and 0<B<150
assert A_lower==F(final['actual_pairing_lower']) and B==F(final['actual_density_L1_upper']) and max(F(0),B_low)==F(final['actual_density_L1_lower']) and N==F(final['actual_w_norm_upper'])
assert B==hi(c['density_L1_sum'])
for b in final['budget_lower_expressions']:
 assert F(b['strict_lower'])==F(1000,1001)*(190-150*F(b['H']))
hashes={k:hashlib.sha256((A/k).read_bytes()).hexdigest() for k in final['binding']}
assert hashes==final['binding']
assert all((D/k).read_bytes()==(A/k).read_bytes() for k in ['ADJOINT_PROBE.json','adjoint_certificate.py','interval_primitives.py'])
# Independently bind exact decimal tokens to the actual parsed certificate inputs.
x=json.loads((A/'ADJOINT_PROBE.json').read_text(),parse_float=F);y=json.loads((A/'ADJOINT_PROBE.json').read_text());count=0
def walk(a,b):
 global count
 if isinstance(a,F):count+=1;assert a==F(str(b))
 elif isinstance(a,list):
  for aa,bb in zip(a,b):walk(aa,bb)
 elif isinstance(a,dict):
  for k in a:walk(a[k],b[k])
walk(x,y);assert count==696
out={'scope':'Independent exact physical error recombination and clean constants, from author continuous-wall records; full independent wall rerun separately pending','normal_error_checks':rows,'pairing_lower':str(A_lower),'pairing_lower_display':float(A_lower),'density_upper':str(B),'density_upper_display':float(B),'w_norm_upper':str(N),'clean_constants':{'A':190,'B':150,'N':'1001/1000'},'strict_cancellation_budget':'19/15/k','half_budget_residual_lower':'115000/1001/k','all696_decimals_bind':True,'source_hashes':hashes,'full_rerun_source_identical':True,'proof_sha256':hashlib.sha256((A/'PROOF.md').read_bytes()).hexdigest(),'statement_sha256':hashlib.sha256((A/'STATEMENT.md').read_bytes()).hexdigest()}
(O/'ADJOINT_BOUNDS_REVIEW.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
