"""Independent exact final physical J/C/source/point/H2 aggregation, no author imports."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import json,hashlib
OUT=Path(__file__).resolve().parent; TASKS=OUT.parent.parent/'tasks'; A1=TASKS/'A1'; A2=TASKS/'A2';seen={}
def read(p):
    seen[str(p.relative_to(TASKS))]=hashlib.sha256(p.read_bytes()).hexdigest()
    return json.loads(p.read_text(encoding='utf-8'),parse_float=str)
src=read(A1/'MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json')
phys=read(A1/'MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json'); trial=read(A1/'MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json')
angles=read(A1/'MINIMAL_WIDTH4_ANGULAR_BOUNDS.json'); ends=read(A1/'MINIMAL_WIDTH4_ENDPOINT_NORMS.json')
t0=read(A2/'TRACE_REFINED_P512_00.json');t1=read(A2/'TRACE_LARGER_P512_01.json')
def bd(x,s):return F(int(x[s+'_num']),1<<x['denominator_power_two'])
lo=lambda x:bd(x,'lo');hi=lambda x:bd(x,'hi')
atan=lambda x,n:sum(((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(n)),F(0))
pi_hi=16*atan(F(1,5),171)-4*atan(F(1,239),170)
def sqrt_hi(x):
    den=1<<768;n=isqrt((x.numerator*den*den)//x.denominator)
    if F(n*n,den*den)<x:n+=1
    return F(n,den)
sqrtA=sqrt_hi(512*pi_hi); factor=16*sqrt_hi(2048)*pi_hi
checked=[]
for a,b,s,p in zip(t0['records'],t1['records'],src['records'],phys['side_errors']):
    assert a['side']==b['side']==s['side']==p['side']
    q0=hi(a['whole_wall_L2_upper']);g0=hi(a['whole_wall_gradient_L2_upper']);q1=hi(b['whole_wall_L2_upper'])
    d0=hi(s['source_defect_sup_upper']);eta=hi(s['eta_linf_upper'])
    T=sqrtA*d0+eta*(9*g0+7*q0)
    assert hi(p['current_far_error_upper'])>=factor*q0
    assert hi(p['new_far_error_upper'])>=factor*q1
    assert hi(p['jacobian_far_error_upper'])>=factor*T
    assert hi(p['jacobian_point_error_upper'])>=16*sqrtA*T
    checked.append({'side':a['side'],'actual_current_q_source_transfer':True,'independent_point_transfer':True})
sumerr=lambda key:sum((hi(r[key]) for r in phys['side_errors']),F(0))
E0=sumerr('current_far_error_upper');E1=sumerr('new_far_error_upper');EJ=sumerr('jacobian_far_error_upper');EP=sumerr('jacobian_point_error_upper')
def enlarged(out,base,error):
    assert lo(out)<=lo(base)-error and hi(out)>=hi(base)+error
enlarged(phys['R_current'],trial['Rnorm'],E0)
enlarged(phys['R_updated'],ends['records'][1]['trial_f_norm'],E1)
enlarged(phys['Jnorm'],trial['Jnorm'],EJ);enlarged(phys['Cnorm'],trial['Cnorm'],EJ/2)
enlarged(phys['linear_residual_norm'],trial['linear_residual_norm'],E0+EJ)
enlarged(phys['finite_nonlinear_remainder_norm'],trial['nonlinear_remainder_norm'],E0+E1+EJ)
enlarged(phys['slope_Re_RJ'],trial['slope_Re_RJ'],E0*hi(trial['Jnorm'])+EJ*hi(trial['Rnorm'])+E0*EJ)
enlarged(phys['C_R_pairing'],trial['C_R_pairing'],E0*hi(trial['Cnorm'])+EJ*hi(trial['Rnorm'])/2+E0*EJ/2)
assert hi(phys['R_updated'])<lo(phys['R_current']) and phys['strict_actual_decrease']
assert hi(phys['slope_Re_RJ'])<0 and phys['strict_first_order_descent']
assert hi(phys['actual_ratio_upper'])>=hi(phys['R_updated'])/lo(phys['R_current'])
assert hi(phys['actual_ratio_upper'])<F(992722,1000000)
assert hi(phys['total_J_point_error'])>=EP and hi(phys['total_C_point_error'])>=EP/2
for name,E in [('J',EP),('C',EP/2)]:
    for part in ['real','imag']:enlarged(phys[f'{name}_forward_{part}'],trial[f'{name}_forward_{part}'],E)
for a in angles['records']:
    e=EJ if a['quantity']=='J' else EJ/2
    assert hi(a['H2_error_upper'])>=F(5862,16)*e
    enlarged(a['actual_H2_norm'],a['trial_H2_norm'],hi(a['H2_error_upper']))
    for t in a['tails']:
        L=t['global_angular_cutoff']
        assert hi(t['actual_tail_upper'])>=hi(t['trial_translation_tail_upper'])+hi(a['H2_error_upper'])/F(1+(L+1)*(L+2))
for name,digest in phys['input_hashes'].items():assert hashlib.sha256((TASKS/Path(name)).read_bytes()).hexdigest()==digest
opt=read(A1/'MINIMAL_WIDTH4_OPTICAL_CONSISTENCY.json')
lhs,rhs=opt['actual_L_M_C_enclosure'],opt['actual_ck_over2_slope_enclosure']
assert hi(lhs)<0 and hi(rhs)<0 and max(lo(lhs),lo(rhs))<=min(hi(lhs),hi(rhs))
summary={key:[float(lo(phys[key])),float(hi(phys[key]))] for key in ['R_current','R_updated','Jnorm','Cnorm','linear_residual_norm','finite_nonlinear_remainder_norm','slope_Re_RJ']}
result={'scope':'Independent final exact source-to-physical arithmetic; continuous source-wall and angular integrations separately audited by ANALYSIS.',
        'input_hashes':seen,'side_checks':checked,'interval_aggregations_pass':True,'point_errors_do_not_use_L2_embedding':True,
        'H2_bounds_use_same_boundary_source_estimate':True,'all_published_tail_aggregations_pass':True,'optical_intervals_consistent_and_negative':True,
        'display_only':summary,'uniform_nonlinear_remainder_established':False}
(OUT/'width4_physical_aggregate_checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
