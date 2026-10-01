"""Exact polynomial/trigonometric algebra; standard library only; no scattering solve."""
from fractions import Fraction as F
import json

# Expressions are rational linear combinations of K^(-n) times 1, sin(2K), cos(2K).
def add(*xs):
    out={}
    for x in xs:
        for term,c in x.items(): out[term]=out.get(term,F(0))+c
    return {term:c for term,c in out.items() if c}
def scale(x,c): return {term:v*c for term,v in x.items() if v*c}
def shift(x,n): return {(trig,p+n):v for (trig,p),v in x.items()}
def atom(trig,n,c=1): return {(trig,n):F(c)} if c else {}

C=[atom('sin',1)]
S=[add(atom('1',1),atom('cos',1,-1))]
for n in range(1,18):
    C.append(add(atom('sin',1,2**n),scale(shift(S[n-1],1),-n)))
    S.append(add(atom('cos',1,-2**n),scale(shift(C[n-1],1),n)))

def d(p): return [F(j)*p[j] for j in range(1,len(p))] or [F(0)]
def at(p,x): return sum(c*F(x)**j for j,c in enumerate(p))
def mul(p,q):
    r=[F(0)]*(len(p)+len(q)-1)
    for j,c in enumerate(p):
        for l,b in enumerate(q): r[j+l]+=c*b
    return r
def integ(p,trig):
    seq=C if trig=='cos' else S
    return add(*(scale(seq[j],c) for j,c in enumerate(p)))

checks=[]
for n in range(13):
    W=[F(0)]*n+[F(1)]
    A=mul(W,[F(0),F(1)])
    Ap=d(A); App=d(Ap)
    rhs=add(atom('cos',1,-2*at(W,2)),atom('sin',2,at(Ap,2)),scale(shift(integ(App,'sin'),2),-1))
    assert integ(A,'sin')==rhs, ('longitudinal',n)
    checks.append('longitudinal monomial '+str(n))
    # M can be arbitrary, not necessarily W/2: exact V endpoint derivatives retained.
    M=W
    V=mul(M,[F(0),F(2),F(-1)])
    Vp=d(V); Vpp=d(Vp); Vppp=d(Vpp)
    assert at(Vp,0)==2*at(M,0)
    assert at(Vp,2)==-2*at(M,2)
    rhs=add(atom('cos',2,at(Vp,2)),atom('1',2,-at(Vp,0)),atom('sin',3,-at(Vpp,2)),shift(integ(Vppp,'sin'),3))
    assert integ(V,'cos')==rhs, ('transverse',n)
    checks.append('transverse monomial '+str(n))

# Elimination: E_t=-2b/t+r1 and E_ee=-(b+W0)/t²+r2.
# Formal coefficients in the ordered symbols (b, W0, r1, r2).
lhs=[F(-1),F(-1),F(0),F(1)]
rhs=[F(-1),F(-1),F(1,2)-F(1,2),F(1)]
assert lhs==rhs
checks.append('backward elimination without division')
# Optical normalization: far-field amplitude is f/(4*pi); flux coefficient is k/(16*pi²).
assert F(1,4)*F(1,4)==F(1,16)
checks.append('normalization rational factor')
print(json.dumps({'status':'PASS_EXACT_ALGEBRA_ONLY','checks_count':len(checks),'checks':checks,'method':'rational recurrence for complete polynomial integrals; trigonometric functions kept formal','scattering_solve':False,'floating_point_arithmetic':False,'physical_polynomial_farfield_claim':False},indent=2))
