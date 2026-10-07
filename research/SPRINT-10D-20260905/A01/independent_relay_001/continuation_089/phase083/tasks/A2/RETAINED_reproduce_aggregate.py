"""Refined continuous q/G metric + complete angular intervals, exact rationals."""
import json
from fractions import Fraction
from pathlib import Path
out=Path(__file__).resolve().parent
def bd(v):
 d=1<<v['denominator_power_two'];return Fraction(int(v['lo_num']),d),Fraction(int(v['hi_num']),d)
def rec(q):return {'numerator':str(q.numerator),'denominator':str(q.denominator),'display':float(q)}
norms=json.loads((out/'RETAINED_ALL_ANGLE_NORMS.json').read_text())['records'];rows=[]
for rr in norms:
 case=rr['case'];tr=json.loads((out/f'RETAINED_TRACE_{case:02d}.json').read_text());err=Fraction(0);sides=[]
 for sr in tr['records']:
  q=bd(sr['whole_wall_L2_upper'])[1];G=bd(sr['whole_wall_gradient_L2_upper'])[1]
  # sqrt(4pi A)*8 <8*sqrt(2048)*pi <8448/7 when A<512pi.
  ee=Fraction(8448,7)*(G+q);err+=ee
  sides.append({'side':sr['side'],'q_upper':rec(q),'G_upper':rec(G),'q_normal_error_upper':rec(8*G+7*q),'radial_derivative_error_L2_upper':rec(9*G+7*q),'f_error_upper':rec(ee)})
 lo,hi=bd(rr['trial_f_norm'])
 rows.append({'case':case,'physical_f_lower':rec(lo-err),'physical_f_upper':rec(hi+err),'sum_f_error_upper':rec(err),'side_bounds':sides})
def f(r,k):return Fraction(int(r[k]['numerator']),int(r[k]['denominator']))
decreases=[f(a,'physical_f_lower')-f(b,'physical_f_upper') for a,b in zip(rows,rows[1:])]
decrease=min(decreases)
obj={'scope':'Same exact physical escape geometries; refined L96 full continuous original-plane bound, all physical f norms /k','records':rows,'strict_actual_decrease':decrease>0,'absolute_decrease_lower':rec(decrease),'successive_decreases':[rec(q) for q in decreases]}
(out/'RETAINED_PHYSICAL_NORMS.json').write_text(json.dumps(obj,indent=2))
print(json.dumps(obj,indent=2))
if decrease<=0:raise SystemExit(2)
