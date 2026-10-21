"""Exact rational geometry bounds, not a discrete source/error certificate."""
from fractions import Fraction as F
from pathlib import Path
import json,hashlib,datetime
R=Path(__file__).resolve().parent
blo,bhi=F('7.01558'),F('7.01559')
tlo,thi=F('1.602939303'),F('1.604939303')
delta=F('4.6');delta_star=F('4.85');radius=F('8.621')
rows=[]
for j in range(2000):
 clo,chi=F(j-1000,1000),F(j-999,1000)
 products=[a*c for a in (tlo,thi) for c in (clo,chi)]
 rlo,rhi=blo-max(products),bhi-min(products)
 cmin2=F(0) if clo<=0<=chi else min(clo*clo,chi*chi)
 v2hi=16*thi*thi*(1-cmin2)
 # r^4/(r^2+v^2) increases with r^2 and decreases with v^2.
 d2lo=rlo**4/(rlo*rlo+v2hi)
 # r^2 v^2/(r^2+v^2) increases in either nonnegative variable.
 ds2hi=rhi*rhi*v2hi/(rhi*rhi+v2hi)
 assert d2lo>delta*delta and ds2hi<delta_star*delta_star and rhi<radius
 rows.append((d2lo,ds2hi))
# Paper A' is TWICE our .5I+K'-iV. Exact Theorem 4.3, n=2,k=eta=1.
S=(radius/delta+4*delta_star**2/delta**2)*(2*radius/delta+delta_star**2/delta**2)+(1+2*radius)**2/(2*delta**2)
assert S<F('6.5')**2 # 2 B = 1+2sqrt(S)<14.
J=[[F('-.0043806'),F('.0148852')],[F('.0052681'),F('-.0896631')]]
det=J[0][0]*J[1][1]-J[0][1]*J[1][0]
invrows=[(abs(J[1][1])+abs(J[0][1]))/abs(det),(abs(J[1][0])+abs(J[0][0]))/abs(det)]
# The source-existence degree condition permits eps<3e-6 on original rectangle.
assert invrows[0]*F('0.000003')<F('.001') and invrows[1]*F('0.000003')<F('.0001')
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'EXACT_RATIONAL_GEOMETRY_AND_CONSTANTS_ONLY; external full-operator theorem remains cited dependency; no source residual or event certified','b_interval':[str(blo),str(bhi)],'t_interval':[str(tlo),str(thi)],'c_partition_cells':2000,'proved_delta_minus_gt':str(delta),'proved_delta_star_lt':str(delta_star),'proved_R0_lt':str(radius),'min_delta_minus_squared_lower':str(min(x[0] for x in rows)),'max_delta_star_squared_upper':str(max(x[1] for x in rows)),'paper_B_square_part_upper':str(S),'our_full_L2_inverse_upper_strict':14,'J_inverse_row_sums':[str(x) for x in invrows],'degree_uniform_remainder_sufficient_strict':'3e-6','author_status':'COORDINATOR_NOT_INDEPENDENTLY_REVIEWED'}
p=R/'COORDINATOR_CONTINUUM_INVERSE_009.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8');print(json.dumps(out))
