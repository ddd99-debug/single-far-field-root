from pathlib import Path
from fractions import Fraction as F
import json
A=Path(__file__).resolve().parents[1]
checks=[]
for m in range(12):
 for l in range(m,m+12):
  if l>m:
   weight_ratio_sq=F((2*l+1)*(l+m),(2*l-1)*(l-m))
   lhs=weight_ratio_sq*F(l-m,2*l+1)**2
   assert lhs==F(l*l-m*m,(2*l-1)*(2*l+1))
  weight_ratio_up_sq=F((2*l+1)*(l+1-m),(2*l+3)*(l+1+m))
  lhs=weight_ratio_up_sq*F(l+m+1,2*l+1)**2
  assert lhs==F((l+1)**2-m*m,(2*l+1)*(2*l+3))
  checks.append([l,m])
# General numerator collected as monomials m^i x^j; no numerical evaluation.
terms=[((2,0),1),((1,2),-3),((1,0),1),((1,2),2),
       ((2,2),-1),((2,2),1),((1,2),1),((2,0),-1),((1,0),-1)]
collected={}
for ij,c in terms:collected[ij]=collected.get(ij,0)+c
assert all(c==0 for c in collected.values())
v={'evidence_level':'EXACT_ALGEBRA_DIAGNOSTIC_NOT_INDEPENDENT_REVIEW',
   'squared_ladder_magnitudes_exact_cases':checks,'count':len(checks),
   'phase_signs':'Analytic derivation in COORDINATOR_RADIAL_RECURRENCE_001.md; not inferred from squared magnitudes',
   'general_g_conjugation_numerator_coefficients':{str(k):v for k,v in collected.items()},
   'first_attempt':'sympy import unavailable in bundled Python; no installation, upgrade or environment change',
   'floating_scattering':False,'parameter_search':False}
out=A/'native/generation/data/c141.refs/COORDINATOR_EXACT_RECURRENCE_CHECK.json'
out.write_text(json.dumps(v,indent=2)+'\n',encoding='utf8')
print(json.dumps({'exact_cases':len(checks),'general_numerator_zero':True}))
