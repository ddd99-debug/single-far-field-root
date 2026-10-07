"""Exact postprocessing of finite intervals and proved infinite-tail bounds.

No new solution is generated. All comparisons below are Fraction arithmetic.
The old finite certificate remains unchanged.
"""
from fractions import Fraction as Q
from math import factorial
import json
import sys
sys.set_int_max_str_digits(0)

BASE='G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_013/certificate_audit/rerun_01/'
r=json.load(open(BASE+'vortex_certificate_v1.json',encoding='utf-8'))
d=json.load(open(BASE+'multipoles_v1.json',encoding='utf-8'))
b=json.load(open(BASE+'phase_countertest/sphere_extension_bounds.json',encoding='utf-8'))


def atan_bounds(inv,n):
    s=sum((Q((-1)**j,(2*j+1)*inv**(2*j+1)) for j in range(n)),Q(0))
    nxt=Q((-1)**n,(2*n+1)*inv**(2*n+1))
    return min(s,s+nxt),max(s,s+nxt)


a0,a1=atan_bounds(5,60); b0,b1=atan_bounds(239,20)
plo,phi=16*a0-4*b1,16*a1-4*b0
pi_lower=Q('3.1415926535897932384626433832795028841971693993751058209')
pi_upper=Q('3.1415926535897932384626433832795028841971693993751058210')
assert pi_lower<plo<phi<pi_upper
# e=sum 1/j!: through j=5; tail ratio at most 1/7 after first j=6.
e_upper=sum((Q(1,factorial(j)) for j in range(6)),Q(0))+Q(1,factorial(6))*Q(7,6)
assert e_upper<Q(11,4)
assert Q(11,4)**3<21 and Q(11,4)**9<10000
expected={'C13_squared':Q(5,8),'C18over5_squared':Q(25),'G18over5_squared':Q(121)}
for rec in b['results']:
    q=rec['total_upper'];val=Q(int(q['numerator']),int(q['denominator']))
    assert val<expected[rec['name']]
assert Q(5,8)<Q(5,6)**2
assert Q(25)<Q(7)**2

eta=Q(r['boundary_eta'][1]);an=Q(r['preconditioner_norm']);bn=Q(r['jacobian_remainder_norm'])
delta=Q(d['box_radius']);fn=Q(r['preconditioned_center_error'])
field_error=84*eta
gradient_error=132*eta
kappa=bn+2*an*gradient_error
mapping_error=fn+bn*delta+an*field_error
A=[[Q(x) for x in row] for row in d['preconditioner']]
detA=A[0][0]*A[1][1]-A[0][1]*A[1][0]
assert detA>0 and kappa<Q(26,1000) and mapping_error<Q(26,10**8)<delta
assert field_error<Q(14,10**11) and gradient_error<Q(22,10**11)

def obj(x):return {'numerator':str(x.numerator),'denominator':str(x.denominator)}
report={'status':'EXACT_POSTPROCESSING_PASS','arithmetic':'fractions.Fraction; no floating threshold comparisons',
        'pi_enclosure_verified_by':'Machin formula and alternating-series rational enclosures',
        'exponential_bounds_verified':True,'helper_infinite_bounds_checked':True,
        'physical_field_error':obj(field_error),'physical_gradient_error':obj(gradient_error),
        'contraction_kappa':obj(kappa),'mapping_error':obj(mapping_error),
        'positive_preconditioner_determinant':obj(detA),
        'rational_thresholds':{'kappa':'< 0.026','mapping_error':'< 0.00000026 < 0.00001'},
        'claim_scope':'one exact physical two-sphere obstacle has a unique simple zero in the stated meridional box, a nodal ring, and local periodic current; neither original alternative resolved',
        'analytic_premises':'See PROOF.md for boundary interpolation, operator contraction, field/gradient error transfer, and Banach/Morse arguments.'}
with open(BASE+'complete_certificate_v2.json','x',encoding='utf-8') as f:json.dump(report,f,indent=2)
print(json.dumps({k:v for k,v in report.items() if not isinstance(v,dict)},indent=2))

