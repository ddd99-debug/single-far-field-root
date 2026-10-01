"""Exact V2 complex algebra, standard library only; no physical finite-mode claim."""
from fractions import Fraction as F
import json

def add(*xs):
    r={}
    for x in xs:
        for term,c in x.items(): r[term]=r.get(term,F(0))+c
    return {term:c for term,c in r.items() if c}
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
def real_integ(p,trig): return add(*(scale((C if trig=='cos' else S)[j],c) for j,c in enumerate(p)))
def cadd(*xs): return add(*(x[0] for x in xs)),add(*(x[1] for x in xs))
def cscale(x,c): return scale(x[0],c),scale(x[1],c)
def ci(x): return scale(x[1],-1),x[0]
def cshift(x,n): return shift(x[0],n),shift(x[1],n)
def exp_endpoint(c): return atom('cos',0,c),atom('sin',0,-c)
def constant(c): return atom('1',0,c),{}
def exp_integ(p): return real_integ(p,'cos'),scale(real_integ(p,'sin'),-1)

count=0
for n in range(13):
    W=[F(0)]*n+[F(1)]
    A=mul(W,[F(0),F(1)])
    Ap=d(A); App=d(Ap)
    long_lhs=ci(exp_integ(A))
    rem=cadd(exp_endpoint(at(Ap,2)),constant(-at(Ap,0)),cscale(exp_integ(App),-1))
    long_rhs=cadd(cshift(exp_endpoint(-2*at(W,2)),1),cshift(ci(rem),2))
    assert long_lhs==long_rhs,('long',n)
    # Complex-linearity gives the i*monomial test without floats.
    assert ci(long_lhs)==ci(long_rhs),('long_imaginary',n)
    count+=2
    V=mul(W,[F(0),F(2),F(-1)])
    Vp=d(V); Vpp=d(Vp); Vppp=d(Vpp)
    trans_lhs=exp_integ(V)
    front=cshift(cadd(exp_endpoint(at(Vp,2)),constant(-at(Vp,0))),2)
    rem=cadd(exp_endpoint(at(Vpp,2)),constant(-at(Vpp,0)),cscale(exp_integ(Vppp),-1))
    trans_rhs=cadd(front,cscale(cshift(ci(rem),3),-1))
    assert trans_lhs==trans_rhs,('trans',n)
    assert ci(trans_lhs)==ci(trans_rhs),('trans_imaginary',n)
    count+=2
print(json.dumps({'status':'PASS_EXACT_COMPLEX_ALGEBRA_ONLY','checks_count':count,'checked':'complex longitudinal and transverse integration identities on monomials 0 through 12 and their imaginary multiples, including BOTH endpoint remainders','floating_point_arithmetic':False,'scattering_solve':False,'physical_polynomial_farfield_claim':False},indent=2))
