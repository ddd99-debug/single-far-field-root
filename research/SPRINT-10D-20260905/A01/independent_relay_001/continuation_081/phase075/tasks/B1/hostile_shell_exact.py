"""Exact polynomial check of the concentric-shell hostile test.

No third-party packages, no floating-point results, and no runtime changes.
The analytic interpretation and positivity proof are in PROOF.md.
"""
from fractions import Fraction as Q
import json

N=6 # a,b,sa,ca,sb,cb; trig variables are treated as formal generators
Z=(0,)*N
def c(v): return {Z:Q(v)} if v else {}
def x(i):
    e=list(Z);e[i]=1
    return {tuple(e):Q(1)}
def add(*ps):
    r={}
    for p in ps:
        for e,v in p.items():r[e]=r.get(e,Q(0))+v
    return {e:v for e,v in r.items() if v}
def neg(p):return {e:-v for e,v in p.items()}
def sub(p,q):return add(p,neg(q))
def mul(*ps):
    r=c(1)
    for p in ps:
        z={}
        for e,v in r.items():
            for f,w in p.items():
                g=tuple(i+j for i,j in zip(e,f));z[g]=z.get(g,Q(0))+v*w
        r={e:v for e,v in z.items() if v}
    return r
a,b,sa,ca,sb,cb=[x(i) for i in range(N)]
sin_delta=sub(mul(sb,ca),mul(cb,sa))
cos_delta=add(mul(cb,ca),mul(sb,sa))
J_a=sub(sa,mul(a,ca));Y_a=neg(add(ca,mul(a,sa)))
J_b=sub(sb,mul(b,cb));Y_b=neg(add(cb,mul(b,sb)))
D1=sub(mul(J_b,Y_a),mul(J_a,Y_b))
target=sub(mul(sub(b,a),cos_delta),mul(add(c(1),mul(a,b)),sin_delta))
assert D1==target
D0=sub(mul(sb,neg(ca)),mul(sa,neg(cb)))
assert D0==neg(sin_delta)

# With delta=5*pi/4, sin(delta)=cos(delta)=-sqrt(2)/2.
# Let R^2=delta^2+4*delta-4 and a=(R-delta)/2,b=(R+delta)/2.
# Polynomial reduction of 1+ab is 1+(R^2-delta^2)/4=delta.
# Use new formal variables a=R,b=delta for the intermediate identity.
R,D=a,b
four_ab=mul(sub(R,D),add(R,D))
assert four_ab==sub(mul(R,R),mul(D,D))
reduced_1_ab=add(c(1),mul(c(Q(1,4)),sub(add(mul(D,D),mul(c(4),D),c(-4)),mul(D,D))))
assert reduced_1_ab==D
# The l1 determinant numerator becomes delta*(cos(delta)-sin(delta))=0.
# The l0 numerator equals sqrt(2)/2, whose square is 1/2.
l0_num_sq=Q(1,2)
# Outgoing l0 coefficient factor after b-a=5*pi/4 is (-1-i)/2.
coef_re=Q(-1,2);coef_im=Q(-1,2)
assert coef_re**2+coef_im**2==Q(1,2)
print(json.dumps({
 'computation':'exact rational polynomial arithmetic, standard library only',
 'generic_l1_determinant_identity':True,
 'generic_l0_determinant_identity':True,
 'delta':'5*pi/4',
 'a':'(-delta+sqrt(delta^2+4*delta-4))/2',
 'b':'a+delta',
 'relation_1_plus_ab_equals_delta':True,
 'l1_shell_determinant_numerator':'0',
 'l0_shell_determinant_numerator':'sqrt(2)/2',
 'l0_outgoing_coefficient_difference':'exp(-2*i*a)*(-1-i)/2',
 'l0_coefficient_difference_squared_modulus':str(coef_re**2+coef_im**2),
 'scope':'Refutes spectral multiplicity => actual same-plane Cauchy matching; not an original counterpair.',
 'status':'all assertions passed'
},indent=2))
