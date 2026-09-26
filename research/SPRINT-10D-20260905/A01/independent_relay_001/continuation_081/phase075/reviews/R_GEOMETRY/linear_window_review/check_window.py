"""Independent rational replay of one width certificate and bound consequence.

No author interval code is imported.  Physical wall/norm certificates are
bound inputs, whose error propagation is independently recomputed here.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
import json,hashlib,time

out=Path(__file__).resolve().parent
base=out/'inputs'
load=lambda name:json.loads((base/name).read_text(encoding='utf-8-sig'))
data=load('width.json');b3=load('beta3.json');physical=load('physical.json')
norm=load('norm.json');wall=load('wall.json')['records']
basewall=load('base_wall.json')['records'][2:]
response=load('response.json')
assert hashlib.sha256((base/'physical.json').read_bytes()).hexdigest()=='2df8e21c773fbfefd56fa22f10d663cf36b942a670ccde57ba99c902587e5bdf'
beta=list(map(Q,b3['exact_beta_plus']+b3['exact_beta_minus']))
direction=[Q(0)]*18;direction[0]=Q(7,10);direction[1]=Q(2,5);direction[17]=Q(-8,5)
assert beta==list(map(Q,response['current_beta_strings']))
assert direction==list(map(Q,response['eta_rational']))
assert list(map(Q,data['exact_beta_plus']+data['exact_beta_minus']))==[x+Q(3,10)*v for x,v in zip(beta,direction)]
assert all(Q(-1,5)<=x<=Q(9,5) for x in beta+[x+v for x,v in zip(beta,direction)])
assert all(x>=0 for x in direction[:9]) and all(x<=0 for x in direction[9:])

S=data['scale_denominator'];T=1<<140
assert S==1<<100
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):
    p=[x*y for x in a for y in b];return min(p),max(p)
def level(s,eta,c,co):
    q2=s*s+4-2*c*s*eta
    n=isqrt(q2.numerator*T*T//q2.denominator)
    q=(Q(n,T),Q(n+1,T))
    assert q[0]>0 and q[0]*q[0]<=q2<=q[1]*q[1]
    z=[(s*eta-c)/qj for qj in q]
    mu=(max(-1,min(z)),min(1,max(z)))
    u=((mu[0]+1)/2,(mu[1]+1)/2);v=(1-u[1],1-u[0]);p=[(x,x) for x in co]
    while len(p)>1:p=[add(mul(v,p[j]),mul(u,p[j+1])) for j in range(len(p)-1)]
    return q[0]-6-p[0][1],q[1]-6-p[0][0]
start=time.time();maximum=Q(-100);count=0
cases=[(2,list(map(Q,data['exact_beta_plus']))),(-2,list(map(Q,data['exact_beta_minus'])))]
assert [r[0] for r in data['rows']]==list(range(2001))
for row in data['rows']:
    assert len(row)==5
    eta=Q(row[0]-1000,1000)
    for j,(c,co) in enumerate(cases):
        lo,hi=Q(row[1+2*j],S),Q(row[2+2*j],S)
        assert lo<hi
        assert level(lo,eta,c,co)[1]<0
        assert level(hi,eta,c,co)[0]>0
        count+=2
    maximum=max(maximum,Q(row[2]-row[3],S))
bound=maximum+Q(440,2000)
assert bound==Q(data['positive_width_upper'])==Q(4638564679723,1717986918400)<3
assert Q(data['positive_axis_gap'])==Q(62,25)

def interval(r):
    scale=1<<r['denominator_power_two']
    return Q(int(r['lo_num']),scale),Q(int(r['hi_num']),scale)
def upper(r):return interval(r)[1]
E0=512*sum(Q(40,29)*upper(r['sup_dmu'])+8*upper(r['sup_value']) for r in basewall)
EA=8192*sum(upper(wall[s]['sup_value'])+max(map(abs,direction[9*s:9*(s+1)]))*(Q(45,29)*upper(basewall[s]['sup_dmu'])+7*upper(basewall[s]['sup_value'])) for s in range(2))
error=E0*upper(norm['derivative_trial_norm'])+(upper(norm['current_norm'])+E0)*EA
dn=interval(norm['derivative_trial_norm']);sn=interval(norm['selected_half_J_slope_trial'])
independent_derivative=(dn[0]-EA,dn[1]+EA)
independent_jprime=(2*(sn[0]-error),2*(sn[1]+error))
stored_d=interval(physical['actual']['derivative_norm']);stored_j=interval(physical['actual']['J_prime'])
assert stored_d[0]<=independent_derivative[0]<=independent_derivative[1]<=stored_d[1]
assert stored_j[0]<=independent_jprime[0]<=independent_jprime[1]<=stored_j[1]
assert stored_d[0]>Q(207,25) and stored_j[0]>-19
margin=Q(3,10)*Q(207,25)**2-19
assert margin==Q(9797,6250)>0
binding=json.loads((out/'INPUT_BINDING.json').read_text(encoding='utf-8-sig'))
assert all(hashlib.sha256((base/r['copy']).read_bytes()).hexdigest()==r['sha256'] for r in binding)
result={
 'scope':'Independent exact arithmetic review; existing wall/norm certificates are inputs, not recomputed full PDE data',
 'all_8004_endpoint_signs_passed':count==8004,'full_grid_exactly_once':True,
 'width_upper':str(bound),'width_upper_less_than3':True,
 'beta3_and_b_exactly_match_physical_response_source':True,
 'plus_coefficients_nonnegative_minus_nonpositive':True,
 'whole_segment_coefficient_box':True,'monotone_set_inclusions_apply':True,
 'positive_axis_gap_at_t0':'2','positive_axis_gap_at_t3over10':str(Q(62,25)),
 'stored_physical_derivative_contains_independent_propagation':True,
 'stored_physical_Jprime_contains_independent_propagation':True,
 'actual_derivative_lower_exact':str(stored_d[0]),
 'actual_Jprime_lower_exact':str(stored_j[0]),
 'actual_derivative_gt207over25':True,'actual_Jprime_gt_minus19':True,
 'linear_prediction_bracket_at_t3over10':str(margin),
 'all_t_ge3over10_linear_prediction_strictly_above_base':True,
 'nonlinear_curve_claim_for_t_gt3over10':'NONE',
 'all_input_bindings_match':True,'seconds_noncertificate':time.time()-start}
(out/'EXACT_CHECKS.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
