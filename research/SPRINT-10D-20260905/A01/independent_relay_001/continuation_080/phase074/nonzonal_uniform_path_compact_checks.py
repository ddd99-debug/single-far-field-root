import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).resolve().parent
r=json.loads((p/'NONZONAL_UNIFORM_PATH_BOUND.json').read_text(encoding='utf-8'))
def lt(a,b):
 b=F(b);return int(a['hi_num'])*b.denominator<b.numerator*(1<<a['denominator_power_two'])
def gt(a,b):
 b=F(b);return int(a['lo_num'])*b.denominator>b.numerator*(1<<a['denominator_power_two'])
u=[6,3,1,1,1,1]
checks={'coefficient_norms_below_6_3_1_1_1_1':all(lt(x['full_farfield_coefficient_norm'],b) for x,b in zip(r['coefficient_norms'],u)),'uniform_trial_change_lt_116':lt(r['uniform_trial_change_upper'],'1.16'),'uniform_physical_error_lt_0701':lt(r['uniform_physical_error_upper'],'0.701'),'actual_uniform_lower_gt14':gt(r['uniform_actual_norm_lower_expression'],14)}
s=sum(F(b,5**q) for q,b in enumerate(u,1))+F(1,10**20)
checks['coarse_symbolic_lower_gt14']=F('16.198')-s-F('0.701')>14
rec={'scope':'Exact comparison for uniform actual nonrigid path lower bound; no general-family exclusion','checks':checks,'all_checks':all(checks.values())}
(p/'NONZONAL_UNIFORM_PATH_COMPACT_CHECKS.json').write_text(json.dumps(rec,indent=2),encoding='utf-8');print(json.dumps(rec,indent=2))
if not rec['all_checks']:raise SystemExit(2)
