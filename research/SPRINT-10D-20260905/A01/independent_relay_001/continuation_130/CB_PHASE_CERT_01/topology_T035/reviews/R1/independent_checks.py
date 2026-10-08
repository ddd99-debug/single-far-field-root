"""Reviewer reconstruction; does not import author arithmetic or replace the proof.
Fixed input only: exact polynomial action, residuals, output endpoints, constants.
"""
from pathlib import Path
from fractions import Fraction as F
from math import factorial, prod
from datetime import datetime, timezone
import json, hashlib
R=Path(__file__).resolve().parent
P=R.parents[1]/'review_packet002'
def weight(l): return F(2,2*l+1)
def mul_mu(u):
 v={}
 for l,a in u.items():
  v[l+1]=v.get(l+1,F(0))+a*F(l+1,2*l+1)
  if l: v[l-1]=v.get(l-1,F(0))+a*F(l,2*l+1)
 return v
records=[]
for n in range(18):
 path=P/'corpus/authors/A'/f'MODE_{n:02d}.json'
 d=json.loads(path.read_text())
 u={int(l):F(x) for l,x in d['rational_P_coefficients'].items()}
 m=F(d['center']); M=max(u)
 mu2=mul_mu(mul_mu(u))
 residual={l:4*mu2.get(l,F(0))+(l*(l+1)-m)*u.get(l,F(0)) for l in set(u)|set(mu2)}
 assert all(v==0 for l,v in residual.items() if l not in (n,M+2))
 norm=sum(weight(l)*v*v for l,v in u.items())
 rho2=sum(weight(l)*v*v for l,v in residual.items())/norm
 rho=F(d['full_residual_upper']); g=F(d['spectral_gap_lower'])
 assert norm==F(d['unnormalized_norm_squared'])
 assert rho2==F(d['full_residual_squared']) and rho*rho>=rho2
 sl,sh=map(F,d['normalization_sqrt_interval']); assert sl*sl<=norm<=sh*sh
 lo,hi=map(F,d['full_eigenvalue_interval'])
 assert (lo,hi)==(m-rho,m+rho)
 assert n*(n+1)<=lo<=hi<=n*(n+1)+4
 expected_g=min([F((n+2)*(n+3))-m]+([m-F((n-2)*(n-1)+4)] if n>=2 else []))
 assert g==expected_g and 4*rho<g
 assert F(d['endpoint_interval'][0])>0
 records.append({'n':n,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
  'remaining_residual_degrees':[l for l,v in residual.items() if v],
  'norm_and_residual_recomputed':True,'full_eigenvalue_interval_valid_from_full_residual_and_parity_gap':True,
  'residual_squared':str(rho2),'gap':str(g)})
denoms=[]
for n in range(18):
 d=json.loads((P/'corpus/lead/certificate002'/f'RADIAL_MODE_{n:02d}.json').read_text())
 for j,v in d['fields'].items():
  low,high=map(F,v['radial_denominator_squared'])
  assert 0<low<=high
  denoms.append({'n':n,'field':j,'lower':str(low),'positive':True})
d=json.loads((P/'corpus/lead/certificate002/RESULT.json').read_text())
lo,hi=map(F,d['Theta_total']); K=F(d['K4_upper'])
assert F(352)<lo<=hi<F(353) and K<F(4940)
assert d['both_interfaces']==[19,20] and d['ordinary_output_N']==20 and d['spheroidal_modes']==18
assert all(len(v)==23 for v in d['coefficients'].values())
assert F(352,2)-F(4940,24)*F(2,5)>=88
contam=F(512*36,(4*18-6)*(2*18-1)*(2*18-3)); assert contam==F(1024,4235)<F(1,4)
srel=F(1,66)+F(4,70); assert srel==F(167,2310)<F(1,8)
assert F(prod(range(1,16,2)),6**8)>=1 and F(prod(range(1,14,2)),6**6)>=1
assert F(8,3)+F(5,96)==F(87,32)<F(11,4) and F(11,4)**6<512
cost_base=sum((m+1)*factorial(m)*16**m for m in range(7))
eta=3*cost_base+42*factorial(7)*16**7
acc=53*cost_base+742*factorial(7)*16**7
assert eta==57078377648739 and acc==1008384671794389
result={'utc':datetime.now(timezone.utc).isoformat(),'angular':records,'radial_denominators':denoms,
 'full_output_bounds':{'Theta_lower':str(lo),'Theta_upper':str(hi),'K4_upper':str(K),'strict_target_endpoints':True},
 'high_n_constants':{'contamination':str(contam),'off_anchor_l1':str(srel),'all_n_extension':'Monotonicity and signed infinite-tail argument checked in analytic report, not numerical sampling.'},
 'geometry_constants':{'B_eta':eta,'B_acceleration':acc},'growth_coefficient_at_max_tau_squared':str(F(352,2)-F(4940,24)*F(2,5)),
 'scope':'Independent exact validation of fixed stored data plus analytic review; not a new numerical scan or replacement theorem.'}
(R/'INDEPENDENT_CHECKS.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'angular_modes':len(records),'positive_denominators':len(denoms),'strict_target_bounds':True,'geometry_constants':[eta,acc],'growth_coefficient_at_endpoint':result['growth_coefficient_at_max_tau_squared']}))
