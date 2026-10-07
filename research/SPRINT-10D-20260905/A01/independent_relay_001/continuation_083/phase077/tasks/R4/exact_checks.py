"""Exact supporting algebra. No physical scattering computation is claimed."""
from fractions import Fraction as Q
import json

def dot(a,b):
    return sum((x*y for x,y in zip(a,b)), Q(0))

axes = [(Q(1),Q(0),Q(0)), (Q(0),Q(1),Q(0)), (Q(0),Q(0),Q(1))]
vectors = axes + [tuple(-x for x in v) for v in axes]
vectors += [(Q(3,5),Q(4,5),Q(0)), (Q(-3,5),Q(4,5),Q(0)),
            (Q(0),Q(5,13),Q(12,13)), (Q(4,5),Q(0),Q(-3,5))]
assert all(dot(v,v)==1 for v in vectors)
checked = 0
for n1 in vectors:
    for nA in vectors:
        if n1 == nA:
            continue
        v = tuple(a-b for a,b in zip(nA,n1))
        c = dot(nA,n1)
        assert dot(nA,v) == 1-c > 0
        assert dot(n1,v) == c-1 < 0
        n2 = tuple(-a for a in nA)
        assert dot(n2,v) == c-1 < 0
        checked += 1

# d^m exp(-1/x^2)/dx^m = exp(-1/x^2) P_m(1/x), x>0.
# Recurrence P_(m+1)(t)=2t^3 P_m(t)-t^2 P'_m(t).
poly = {0:1}
polynomials = [poly]
for m in range(12):
    nxt = {}
    for degree, coefficient in poly.items():
        nxt[degree+3] = nxt.get(degree+3,0)+2*coefficient
        if degree:
            nxt[degree+1] = nxt.get(degree+1,0)-degree*coefficient
    poly = {d:c for d,c in nxt.items() if c}
    polynomials.append(poly)
assert polynomials[1] == {3:2}
assert polynomials[2] == {6:4,4:-6}
assert all(max(p)==3*m for m,p in enumerate(polynomials))

out = {
    'status':'exact supporting identities passed',
    'normal_pair_checks':checked,
    'normal_cone_identity':'v=nA-n1; dot(nA,v)=1-c>0; dot(n1,v)=c-1<0',
    'opposite_n2_test':'if n2=-nA then dot(n2,v)=c-1<0, forbidden common material cone',
    'flat_derivative_recurrence_checked_through':12,
    'flat_derivative_polynomials':polynomials,
    'scope':'finite exact rational/polynomial checks only; full limit, PDE and geometric proofs are in PROOF.md',
    'physical_far_field_computation':'not performed',
}
print(json.dumps(out,indent=2))
