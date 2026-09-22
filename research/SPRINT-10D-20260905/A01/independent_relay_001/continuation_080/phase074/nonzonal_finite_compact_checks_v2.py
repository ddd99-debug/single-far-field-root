import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).resolve().parent
def gt(r,a):
 a=F(a);return int(r['lo_num'])*a.denominator>a.numerator*(1<<r['denominator_power_two'])
def lt(r,a):
 a=F(a);return int(r['hi_num'])*a.denominator<a.numerator*(1<<r['denominator_power_two'])
d=json.loads((p/'SPHERE_REAL_DUAL_AND_CURVATURE_CERTIFICATE.json').read_text(encoding='utf-8'))
h=json.loads((p/'NONZONAL_SHAPE_HESSIAN_CERTIFICATE.json').read_text(encoding='utf-8'))
a=json.loads((p/'NONZONAL_FINITE_FOLLOWTHROUGH.json').read_text(encoding='utf-8'))['rows']
checks={
'base_norm_gt_16_198':gt(d['D2_full'],F('16.198')**2),
'first_truncated_derivative_norm_between5and6':gt(h['first_positive_term'],50) and lt(h['first_positive_term'],72),
'step01_actual_between16_19and16_195':gt(a[0]['actual_norm_enclosure'],'16.19') and lt(a[0]['actual_norm_enclosure'],'16.195'),
'step015_actual_between16_18and16_19':gt(a[1]['actual_norm_enclosure'],'16.18') and lt(a[1]['actual_norm_enclosure'],'16.19'),
'step02_actual_between15and17':gt(a[2]['actual_norm_enclosure'],15) and lt(a[2]['actual_norm_enclosure'],17),
'error01_lt_1e_5':lt(a[0]['total_physical_error_bound'],'0.00001'),
'error015_lt_003':lt(a[1]['total_physical_error_bound'],'0.003'),
'computed_majorant02_between_07and_0701':gt(a[2]['total_physical_error_bound'],'0.7') and lt(a[2]['total_physical_error_bound'],'0.701'),
'bound02_does_not_certify_next_contraction':not lt(a[2]['actual_norm_enclosure'],'16.19')}
# Complete regular-plane tail at all real radii<=6.3, angular derivative included.
import math
n=33;R=F(63,10);first=(2*n+1)*3*R**n/math.prod(range(1,2*n+2,2));rat=R/(2*n+1)
gfirst=first*(F(n*(n+1),2)+F(7,5)*(F(10*n,57)+R/(2*n+3)))
gratio=rat*F((n+2)**2,n*n)
checks['full_regular_plane_value_tail_lt1e15']=first/(1-rat)<F(1,10**15)
checks['full_regular_plane_composed_gradient_tail_lt1e15']=gfirst/(1-gratio)<F(1,10**15)
R=F(27,4);first=(2*n+1)*3*R**n/math.prod(range(1,2*n+2,2));rat=R/(2*n+1)
gfirst=first*(F(n*(n+1),2)+F(7,2)*(F(4*n,21)+R/(2*n+3)))
gratio=rat*F((n+2)**2,n*n)
checks['complex_disk_regular_plane_tail_lt1']=first/(1-rat)<1
checks['complex_disk_regular_plane_gradient_tail_lt1']=gfirst/(1-gratio)<1
r={'scope':'Exact rational comparisons of full physical response enclosure and full-tail bounds; explicit error majorant is NOT actual error lower bound','checks':checks,'all_checks':all(checks.values())}
(p/'NONZONAL_FINITE_COMPACT_CHECKS_V2.json').write_text(json.dumps(r,indent=2),encoding='utf-8');print(json.dumps(r,indent=2))
if not r['all_checks']:raise SystemExit(2)
