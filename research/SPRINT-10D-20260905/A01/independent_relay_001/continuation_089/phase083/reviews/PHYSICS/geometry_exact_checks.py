"""Independent exact-rational audit of A2 frozen displayed geometric margins.
No external imports or author code execution; no PDE certification.
"""
from fractions import Fraction as F
import json
from pathlib import Path

out = Path(__file__).resolve().parent
rmin, rmax, grad = F('5.79'), F('7.81'), F('8.01')
beta_plus = list(map(F, ['-0.03787222063511271','0.8769244502230195','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2']))
beta_minus = list(map(F, ['-0.2','0.6123484839476737','-0.2','-0.2','-0.2','-0.2','-0.2','1.6397690588037537','1.8']))
checks = {
 'normal_numerator_lower':rmin*(rmin-2)-2*grad,
 'own_exclusive_ball_clearance':rmin-F('5.75'),
 'opposite_exclusive_ball_clearance':F('9.25')-rmax,
 'opposite_exclusive_center_distance':F('9.5')-rmax,
 'origin_core_radius':rmin-2,
 'support_radius':rmax+2,
 'union_B5p4_squared_slack':rmin*rmin-(F('5.4')**2+4),
 'zonal_great_circle_X_second_upper':F(64)+2*F(8)+F('7.8'),
 'zonal_reach_lower_using_pi_upper_22_over7':F('5.8')**2/(22*F(22,7)**2),
}
result = {'kind':'exact rational arithmetic audit only; no physical response enclosure',
 'margins':{k:str(v) for k,v in checks.items()},
 'beta_box_checks':{},
 'positive_checks':all(v>0 for v in checks.values()),
 'zonal_reach_strictly_above_3_over20':checks['zonal_reach_lower_using_pi_upper_22_over7']>F(3,20)}
for label,beta in [('plus',beta_plus),('minus',beta_minus)]:
 result['beta_box_checks'][label]={'all_in_box':all(F(-1,5)<=b<=F(9,5) for b in beta),'lower_active_indices':[i for i,b in enumerate(beta) if b==F(-1,5)],'upper_active_indices':[i for i,b in enumerate(beta) if b==F(9,5)]}
(out/'geometry_exact_checks.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
