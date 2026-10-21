"""Exact rational signs and area inequalities for a nonlocal C4 family.
This script certifies only the explicitly displayed scalar inequalities.
It does not certify the mixed eigenproblem, physical source or complete rank.
"""
from pathlib import Path
from fractions import Fraction as F
import json,datetime
def partial(n,x,last):
 t=(x/2)**n
 import math
 t/=math.factorial(n);s=t
 for j in range(1,last+1):t*=-(x*x/4)/F(j*(n+j));s+=t
 return s
j0lower=partial(0,F(12,5),5)
j1lo=partial(1,F(351,50),21)
area=F(351,50)*F(41,25)/2-F(41,25)**2/8
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'EXACT_RATIONAL_SCALAR_CHECK_ONLY','J0_12_over_5_lower_sum_5':str(j0lower),'J0_lower_positive':j0lower>0,'J1_351_over_50_lower_sum_21':str(j1lo),'J1_lower_positive':j1lo>0,'area_over_pi_upper':str(area),'disk_zero_square_lower':str(F(144,25)),'limiting_lobe_eigenvalue_lower':str(F(144,25)/area),'strict_lobe_lower_exceeds_one':F(144,25)>area,'radial_min_lower_at_tmax':str(F(7)-F(41,25)),'radial_min_exceeds_j11_upper_4':F(7)-F(41,25)>4,'no_physical_source_or_kernel_certificate':True}
assert out['J0_lower_positive'] and out['J1_lower_positive'] and out['strict_lobe_lower_exceeds_one'] and out['radial_min_exceeds_j11_upper_4']
p=Path(__file__).with_name('COORDINATOR_NONLOCAL_LOCK_SCREEN_008.json')
with p.open('x',encoding='utf-8') as f:json.dump(out,f,indent=2);f.write('\n')
print(json.dumps(out))
