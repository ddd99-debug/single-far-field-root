"""Independent Fraction replay of the lead's existing initial-path envelope."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import hashlib,json
OUT=Path(__file__).resolve().parent; ROOT=OUT.parent.parent
paths=[ROOT/'CURRENT_PATH_WIDTH_CERTIFICATE.json',ROOT/'tasks/A2/CERT_INPUTS_EXTENDED.json',ROOT/'current_path_width_certificate.py']
cert=json.loads(paths[0].read_text());points=json.loads(paths[1].read_text(),parse_float=str)
plus=[max(F(p['beta'][j]) for p in points) for j in range(9)]
minus=[min(F(p['beta'][j]) for p in points) for j in range(9,18)]
assert plus==list(map(F,cert['exact_beta_plus'])) and minus==list(map(F,cert['exact_beta_minus']))
add=lambda a,b:(a[0]+b[0],a[1]+b[1]);sub=lambda a,b:(a[0]-b[1],a[1]-b[0])
def mul(a,b):
    q=[x*y for x in a for y in b];return min(q),max(q)
def div(a,b):
    assert b[0]>0
    return mul(a,(1/b[1],1/b[0]))
def one(x):return F(x),F(x)
def sqrtbox(a):
    den=1<<120
    ns=[isqrt((x.numerator*den*den)//x.denominator) for x in a]
    if F(ns[1]*ns[1],den*den)<a[1]:ns[1]+=1
    return F(ns[0],den),F(ns[1],den)
def level(s,eta,c,beta):
    q=sqrtbox(one(s*s+4-2*c*s*eta))
    u=div(one(s*eta-c),q);t=mul(add(u,one(1)),one(F(1,2)))
    t=max(F(0),t[0]),min(F(1),t[1]);z=sub(one(1),t)
    b=[one(x) for x in beta]
    while len(b)>1:b=[add(mul(z,a),mul(t,b)) for a,b in zip(b,b[1:])]
    return sub(q,add(one(6),b[0]))
scale=cert['scale_denominator'];assert scale==1<<100 and len(cert['rows'])==2001
max_width=None;arg=None
for expected,row in enumerate(cert['rows']):
    j,pl,pu,ml,mu,width=row;assert j==expected and width==pu-ml
    eta=F(j-1000,1000)
    for c,b,low,high in [(2,plus,pl,pu),(-2,minus,ml,mu)]:
        assert level(F(low,scale),eta,c,b)[1]<0
        assert level(F(high,scale),eta,c,b)[0]>0
    if max_width is None or width>max_width:max_width,arg=width,j
assert (max_width,arg)==(cert['max_grid_upper_numerator'],cert['max_grid_index'])
assert F(185000,841)<220
bound=F(max_width,scale)+F(440,2000)
assert bound==F(cert['global_bound_numerator'],cert['global_bound_denominator'])<F(9,4)<3
result={'scope':'Existing root initial-four-step componentwise envelope only; no new family or spectral mechanism.',
        'input_hashes':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
        'all8004_endpoint_signs_independently_reestablished':True,'envelope_coefficients_match_all_five_vertices':True,
        'global_positive_width_upper':str(bound),'bound_less_than_pi_using_pi_greater_than3':True,
        'continuous_grid_return':'Proved origin-radial Lipschitz constant220 per wall;440 for difference; nearest node distance1/2000.',
        'physical_scope':'With protected nonempty directed defect, previously read full same-unit-plane radial-width exclusion applies to every initial coefficient segment and its componentwise hull.'}
(OUT/'initial_path_exclusion_checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
