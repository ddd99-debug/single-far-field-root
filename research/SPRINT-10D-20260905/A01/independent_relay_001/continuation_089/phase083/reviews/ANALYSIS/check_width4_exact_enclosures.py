from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import json,hashlib,shutil
O=Path(__file__).resolve().parent
if not str(O).startswith('\\\\?\\'):O=Path('\\\\?\\'+str(O))
A1=O.parents[1]/'tasks'/'A1';A2=O.parents[1]/'tasks'/'A2';D=O/'independent_width4'
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def iv(d):return F(int(d['lo_num']),2**d['denominator_power_two']),F(int(d['hi_num']),2**d['denominator_power_two'])
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):
 z=[x*y for x in a for y in b];return min(z),max(z)
def scale(a,b):return mul(a,(F(b),F(b)))
def root(a):
 S=1<<1024
 return F(isqrt(a[0].numerator*S*S//a[0].denominator),S),F(isqrt(a[1].numerator*S*S//a[1].denominator)+1,S)
def check(d,x):
 a=iv(d);assert a[0]<=x[0]<=x[1]<=a[1]
def pt(x):return F(x),F(x)
def atan(q,n):
 s=sum((F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n)),F(0));t=F((-1)**n,(2*n+1)*q**(2*n+1));return min(s,s+t),max(s,s+t)
pi=add(scale(atan(5,512),16),scale(atan(239,192),-4));sqrtA=root(scale(pi,512));sqrt4pi=root(scale(pi,4))
p=load(A1/'MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json');n=load(D/'MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json');ep=load(D/'MINIMAL_WIDTH4_ENDPOINT_NORMS.json');ds=load(A1/'MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json');t0=load(A2/'TRACE_REFINED_P512_00.json');t1=load(A2/'TRACE_LARGER_P512_01.json')
for row,s,a,b in zip(p['side_errors'],ds['records'],t0['records'],t1['records']):
 assert row['side']==s['side']==a['side']==b['side']
 d0=iv(s['source_defect_sup_upper'])[1];eta=iv(s['eta_linf_upper'])[1];q0=iv(a['whole_wall_L2_upper'])[1];g0=iv(a['whole_wall_gradient_L2_upper'])[1];q1=iv(b['whole_wall_L2_upper'])[1]
 src=add(scale(sqrtA,d0),pt(eta*(9*g0+7*q0)))
 common=scale(mul(sqrt4pi,sqrtA),16)
 check(row['current_far_error_upper'],scale(common,q0));check(row['new_far_error_upper'],scale(common,q1));check(row['jacobian_far_error_upper'],mul(common,src));check(row['jacobian_point_error_upper'],scale(mul(sqrtA,src),16))
E0=sum((iv(r['current_far_error_upper'])[1] for r in p['side_errors']),F(0));E1=sum((iv(r['new_far_error_upper'])[1] for r in p['side_errors']),F(0));EJ=sum((iv(r['jacobian_far_error_upper'])[1] for r in p['side_errors']),F(0));EP=sum((iv(r['jacobian_point_error_upper'])[1] for r in p['side_errors']),F(0))
def enlarge(d,e):
 a=iv(d);return a[0]-e,a[1]+e
for dest,src,e in [('R_current','Rnorm',E0),('Jnorm','Jnorm',EJ),('Cnorm','Cnorm',EJ/2),('linear_residual_norm','linear_residual_norm',E0+EJ),('finite_nonlinear_remainder_norm','nonlinear_remainder_norm',E0+E1+EJ)]:check(p[dest],enlarge(n[src],e))
check(p['R_updated'],enlarge(ep['records'][1]['trial_f_norm'],E1))
nr=iv(n['Rnorm']);nj=iv(n['Jnorm']);nc=iv(n['Cnorm'])
check(p['slope_Re_RJ'],enlarge(n['slope_Re_RJ'],E0*nj[1]+EJ*nr[1]+E0*EJ))
check(p['C_R_pairing'],enlarge(n['C_R_pairing'],E0*nc[1]+EJ*nr[1]/2+E0*EJ/2))
for q in ['J','C']:
 e=EP if q=='J' else EP/2
 for c in ['real','imag']:check(p[q+'_forward_'+c],enlarge(n[q+'_forward_'+c],e))
strict={'R_current':('181.5387','181.5388'),'R_updated':('180.2172','180.2175'),'Jnorm':('19.1636','19.1750'),'Cnorm':('10.8662','10.8720'),'linear_residual_norm':('181.1006','181.1121'),'slope_Re_RJ':('-263.17','-261.10'),'finite_nonlinear_remainder_norm':('2.5314','2.5431')}
for key,(a,b) in strict.items():x=iv(p[key]);assert F(a)<x[0]<=x[1]<F(b),key
ratio=iv(p['R_updated'])[1]/iv(p['R_current'])[0];assert ratio<F('.992722')
for name in ['MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json','MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json','MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json','MINIMAL_WIDTH4_ENDPOINT_NORMS.json']:
 shutil.copy2(A1/name,D/('author_'+name))
out={'scope':'Independent exact Fraction recombination of whole-PDE width4 source and physical intervals; no author interval class used','all_side_source_and_farfield_error_intervals_valid':True,'all_norm_point_slope_and_remainder_enclosures_valid':True,'strict_combined_statement_B_rational_boxes_valid':strict,'strict_ratio_upper':'0.992722','computed_ratio_bound':str(ratio),'J_error_upper':str(EJ),'point_error_upper':str(EP),'input_hashes':{x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in [A1/'MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json',A1/'MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json',D/'MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json',D/'MINIMAL_WIDTH4_ENDPOINT_NORMS.json']}}
(O/'WIDTH4_EXACT_ENCLOSURES_REVIEW.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
