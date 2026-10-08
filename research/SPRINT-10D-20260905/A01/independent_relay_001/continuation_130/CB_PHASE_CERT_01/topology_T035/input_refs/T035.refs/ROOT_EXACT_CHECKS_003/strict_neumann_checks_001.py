"""Small exact rational checks at fixed x=5/2,6; no floating arithmetic.
These check a proposed tail dependency, not the actual Theta certificate.
"""
from fractions import Fraction as Q
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
B=Path(__file__).resolve().parents[1]
PRECISION=200
def snap(v):
    scale=1<<PRECISION
    return (Q((v[0]*scale).numerator//(v[0]*scale).denominator,scale),Q(-((-v[1]*scale).numerator//(-v[1]*scale).denominator),scale))
def add(a,b):return snap((a[0]+b[0],a[1]+b[1]))
def neg(a):return (-a[1],-a[0])
def mulq(a,b):
    return snap((a[0]*b,a[1]*b) if b>=0 else (a[1]*b,a[0]*b))
def trig(x):
    sin=Q(0);cos=Q(0);term=Q(1)
    for n in range(160):
        if n%4==0:cos+=term
        if n%4==1:sin+=term
        if n%4==2:cos-=term
        if n%4==3:sin-=term
        term=term*x/(n+1)
    # Both are their degree159 Taylor polynomial; derivative bound<=1.
    return snap((sin-term,sin+term)),snap((cos-term,cos+term))
def magnitude(a):return max(abs(a[0]),abs(a[1]))
rows=[]
for x in [Q(5,2),Q(6)]:
    s,c=trig(x)
    y=[mulq(c,-1/x), add(mulq(c,-1/(x*x)),mulq(s,-1/x))]
    for l in range(1,41):y.append(add(mulq(y[-1],Q(2*l+1)/x),neg(y[-2])))
    neg40=y[40][1]<0;neg41=y[41][1]<0
    low=max(magnitude(v) for v in y[:40])
    lower=-y[40][1]
    ratio_ge_27_4=(-y[41][1])>=Q(27,4)*(-y[40][0])
    assert neg40 and neg41 and lower>=low and ratio_ge_27_4
    exponent=0
    while Q(1<<(exponent+1))<=lower:exponent+=1
    bound=Q(1<<exponent)
    # Conditional spheroidal F_n bound uses pi<=22/7,sqrt2<=3/2.
    C=4*Q(22,7)*Q(3,2)*Q(79,75)
    sum_Fn_sq_upper=C*C/(bound*bound)/(1-Q(4,27)**2)
    rows.append({'x':str(x),'degree_159_trig_Taylor_Lagrange_bound':True,'dyadic_outward_bits':PRECISION,'Y40_Y41_strictly_negative':True,'all_l_below_40_max_magnitude_at_most_abs_Y40_lower':True,'abs_Y41_over_abs_Y40_at_least_27_over_4':True,'abs_Y40_at_least_power_of_two':exponent,'geometric_ratio_upper_for_inverse_y_all_n_ge_40':'4/27','conditional_project_response_tail_sum_n_ge_40_Fn_squared_upper':str(sum_Fn_sq_upper),'condition':'Requires complete exact actual spheroidal outgoing-series identity and angular sign/ell1 bounds; not yet a physical certificate','Y40_interval':[str(v) for v in y[40]],'Y41_interval':[str(v) for v in y[41]]})
out=B/'math/STRICT_NEUMANN_CHECKS_001.json';assert not out.exists()
out.write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'arithmetic':'Python Fraction, exact rational and outward dyadic rounding, no floating arithmetic','fixed_arguments_only':True,'original_theta_sign':'NOT_COMPUTED','actual_outgoing_identity':'UNPAID_DEPENDENCY','rows':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'checks_passed':True,'argument_count':2,'abs_Y40_lower_power2':[r['abs_Y40_at_least_power_of_two'] for r in rows],'not_a_Theta_certificate':True}))
