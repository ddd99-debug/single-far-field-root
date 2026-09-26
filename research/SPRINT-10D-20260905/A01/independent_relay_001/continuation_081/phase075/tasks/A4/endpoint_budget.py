"""Exact rational geometry and complete-trial displacement bound; no numerical solver.
Reads frozen C080 fixtures and writes only beside this source.
"""
from pathlib import Path
from fractions import Fraction as Q
import json, math, hashlib

HERE=Path(__file__).resolve().parent
OLD=HERE.parents[2]/'phase_074'
fixture=OLD/'UPDATED_FINITE_RESPONSE.json.review_fixture.json'
row=json.loads(fixture.read_text())['rows'][1]
eps=Q(1,40)
rmin=Q(29,5)-eps
rmax=Q(39,5)+eps
grad=8+eps
hess=64+eps
M=rmax+2*grad+hess
pi_upper=Q(22,7)
reach_lower=4*rmin*rmin/(pi_upper*pi_upper*M)
def rec(x):
    return {'numerator':str(x.numerator),'denominator':str(x.denominator),'display':float(x)}
records={}
for side in ['plus','minus']:
    # Positive Hankel amplitude polynomial implies this full radial ratio bound.
    A=Q(1); B=Q(1); C=1+rmax
    for n,(re,im) in enumerate(row[side]['coeffs']):
        ab=abs(Q(re))+abs(Q(im))
        radial=(Q(6)/rmin)**(n+1)
        first=(1+Q(n+1)/rmin)*radial
        second=2*first/rmin+(1+Q(n*(n+1))/(rmin*rmin))*radial
        A+=ab*first
        B+=ab*second
        # |grad_S P_n(mu)| <= n from the Laplace integral representation.
        C+=ab*first*n
    D=C+8*B+A
    records[side]={'Vr':rec(A),'Vrr':rec(B),'grad_Vr':rec(C),'composed_gradient_lipschitz':rec(D)}
def unrec(r):return Q(int(r['numerator']),int(r['denominator']))
Asum=sum(unrec(records[s]['Vr']) for s in records)
Dsum=sum(unrec(records[s]['composed_gradient_lipschitz']) for s in records)
wall=json.loads((OLD/'UPDATED_WHOLE_TRACE_CERTIFICATE.json').read_text())
b=sum(Q(int(r['sup_value_upper']['hi_num']),2**r['sup_value_upper']['denominator_power_two']) for r in wall['records'])
b1=sum(Q(int(r['sup_dmu_upper']['hi_num']),2**r['sup_dmu_upper']['denominator_power_two']) for r in wall['records'])
E0=512*(8*b1/rmin+8*b)
L=512*(8*Dsum/rmin+8*Asum)
norm=json.loads((OLD/'FINITE_ALL_ANGLE_NORMS_CERTIFICATE.json').read_text())['step2_trial_norm']
trial_lower=Q(int(norm['lo_num']),2**norm['denominator_power_two'])
zero_radius=(trial_lower-E0)/L
test_radius=Q(1,1000000)
lower_at_test=trial_lower-E0-L*test_radius
plusmax=6+max(Q(v) for v in row['plus_control'])+eps
own_ball_dist=Q(127,20)-2+Q(7,5)
opposite_ball_dist=Q(127,20)+2-Q(7,5)
output={'scope':'Exact rational bounds for arbitrary smooth nonzonal radial departures from actual second Bernstein endpoint; complete nonlinear outgoing-response exclusion, not original uniqueness.',
 'input_sha256':hashlib.sha256(fixture.read_bytes()).hexdigest(),
 'geometry':{'C2_radius':rec(eps),'rmin':rec(rmin),'rmax':rec(rmax),'gradient_bound':rec(grad),'geodesic_hessian_bound':rec(hess),'X_second_derivative_bound':rec(M),'reach_lower':rec(reach_lower),'origin_star_numerator':rec(rmin*(rmin-2)-2*grad),'own_exclusive_clearance':rec(rmin-Q(23,4)),'opposite_exclusive_clearance':rec(Q(37,4)-rmax),'minus_private_ball_radius':rec(Q(7,5)),'minus_private_ball_own_margin':rec(rmin-own_ball_dist),'minus_private_ball_opposite_margin':rec(opposite_ball_dist-plusmax)},
 'derivative_majorants':records,'whole_wall_old_error_bound':rec(E0),'full_response_L':rec(L),'trial_norm_lower':rec(trial_lower),'necessary_C1_departure_for_zero':rec(zero_radius),'test_C1_radius':rec(test_radius),'full_actual_residual_lower_at_test':rec(lower_at_test),
 'checks':{'reach_gt_3_20':reach_lower>Q(3,20),'a0_gt_29_10_squared':rmin**4>Q(29,10)**2*(rmax*rmax+grad*grad),'area_lt_512pi_squared':(4*rmax)**2*(rmax*rmax+grad*grad)<512**2,'star_positive':rmin*(rmin-2)>2*grad,'union_contains_B5':rmin*rmin>29,'minus_private_ball_valid':rmin>own_ball_dist and opposite_ball_dist>plusmax,'L_lt_2000000':L<2000000,'at_1e_6_residual_gt_13':lower_at_test>13}}
(HERE/'ENDPOINT_BUDGET.json').write_text(json.dumps(output,indent=2))
print(json.dumps({'geometry':output['geometry'],'response_L':float(L),'E0':float(E0),'necessary_C1_departure':float(zero_radius),'residual_at_1e_6':float(lower_at_test),'checks':output['checks']},indent=2))
