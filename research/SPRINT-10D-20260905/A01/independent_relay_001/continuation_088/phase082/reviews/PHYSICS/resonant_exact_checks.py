"""Independent exact algebra for the immutable resonant residual audit.

No author script, numerical Bessel library, or PDE solver is used.
All finite arithmetic is rational; all-degree and analytic claims are audited
separately in RESONANT_REVIEW.md.
"""
from fractions import Fraction as Q
from dataclasses import dataclass
from pathlib import Path
from math import factorial
import hashlib
import json

HERE = Path(__file__).resolve().parent
PHASE = HERE.parent.parent
AUTHOR = PHASE / 'tasks' / 'R1' / 'ACTUAL_RESONANT_RESIDUAL_PROOF.md'
EXPECTED = 'f0e2566e6adb85ee3f827774a7fc62957a477d0d56c782921f8f09e6e8f81452'
blob = AUTHOR.read_bytes()
assert hashlib.sha256(blob).hexdigest() == EXPECTED
frozen = HERE / 'RESONANT_FROZEN_INPUT'
frozen.mkdir(exist_ok=True)
target = frozen / AUTHOR.name
if target.exists():
    assert target.read_bytes() == blob
else:
    target.write_bytes(blob)

def add(a,b):
    out = dict(a)
    for n,c in b.items(): out[n] = out.get(n,Q(0))+c
    return {n:c for n,c in out.items() if c}
def scale(a,c,shift=0): return {n+shift:v*c for n,v in a.items() if v*c}
def mul(a,b):
    out={}
    for n,c in a.items():
        for m,d in b.items(): out[n+m]=out.get(n+m,Q(0))+c*d
    return {n:c for n,c in out.items() if c}
def integral(a): return sum((c*Q(2,n+1) for n,c in a.items() if n%2==0),Q(0))
P=[{0:Q(1)},{1:Q(1)}]
for l in range(1,28):
    P.append(add(scale(P[l],Q(2*l+1,l+1),1),scale(P[l-1],Q(-l,l+1))))
def gaunt(l,m,n): return integral(mul(mul(P[l],P[m]),P[n]))

samples=[]
for N in [6,7,10,15,20]:
    nonzero=[]
    for l in range(N+1):
        for lp in range(N+1,N+8):
            g=gaunt(l,lp,3)
            assert gaunt(l,lp,0)==0
            if g:
                nonzero.append((l,lp))
                if lp-l==1:
                    closed=Q(3*l*(l+1)*(l+2),(2*l-1)*(2*l+1)*(2*l+3)*(2*l+5))
                else:
                    assert lp-l==3
                    closed=Q(5*(l+1)*(l+2)*(l+3),(2*l+1)*(2*l+3)*(2*l+5)*(2*l+7))
                assert g==closed and g>0
    expected={(N,N+1),(N-2,N+1),(N-1,N+2),(N,N+3)}
    assert set(nonzero)==expected
    samples.append({'N':N,'nonzero_pairs':[{'l':l,'lp':lp,'integral':str(gaunt(l,lp,3))} for l,lp in nonzero]})

def df(l): return factorial(2*l)//(2**l*factorial(l))
worst=Q(0)
for l in range(4,101):
    for gap in [1,2,3]:
        lp=l+gap
        bound2=Q((2*l+1)*(2*lp+1)*df(l)**2,df(lp)**2)
        assert bound2<=Q(2*lp+1,2*l+1)<=4
        worst=max(worst,bound2)

@dataclass(frozen=True)
class C:
    re:Q=Q(0)
    im:Q=Q(0)
    def __add__(self,b):
        b=cc(b); return C(self.re+b.re,self.im+b.im)
    __radd__=__add__
    def __neg__(self): return C(-self.re,-self.im)
    def __sub__(self,b): return self+-cc(b)
    def __mul__(self,b):
        b=cc(b); return C(self.re*b.re-self.im*b.im,self.re*b.im+self.im*b.re)
    __rmul__=__mul__
    def conj(self): return C(self.re,-self.im)
    def __truediv__(self,b):
        b=cc(b); z=self*b.conj(); den=b.re*b.re+b.im*b.im
        return C(z.re/den,z.im/den)
def cc(z): return z if isinstance(z,C) else C(Q(z))
ii=C(Q(0),Q(1))

# The global retained identity is polynomial in independently chosen real j,y.
for j,y,jp,yp in [(Q(1,3),Q(-5,2),Q(7,4),Q(2,9)),(Q(-2,7),Q(5,11),Q(13,3),Q(-6,5))]:
    coeff=C(Q(4,9),Q(-7,5))
    total=coeff*j-ii*coeff.im*C(j,y)
    deriv=coeff*jp-ii*coeff.im*C(jp,yp)
    assert total==C(coeff.re*j+coeff.im*y)
    assert deriv==C(coeff.re*jp+coeff.im*yp)

# Impose the exact physical Wronskian, then check tail sign and denominator.
z,k,j,y,jp=Q(2),Q(3,7),Q(1,3),Q(-5,2),Q(7,4)
yp=(Q(1)/(z*z)+jp*y)/j
assert j*yp-jp*y==Q(1)/(z*z)
H,Hp=C(j,y),C(jp,yp)
alpha=C(Q(-2,5),Q(7,3))
tail=k*alpha*(cc(jp)-j*Hp/H)
assert tail==-ii*k*alpha/(z*z*H)
hostile=k*H.conj()*Hp
assert hostile.im==k/(z*z)!=0

# Direct polynomial composition U_t(r0+t h) through second order.
# U_t=U0+t v+t^2 w/2; U0(r0)=0, v0=-h q, w0=-2h vr-h^2 q2.
h,q,q2,vr=Q(2,3),Q(-5,7),Q(11,13),Q(-17,19)
v0=-h*q; w0=-2*h*vr-h*h*q2
composed=add(add({1:h*q,2:h*h*q2/2},{1:v0,2:h*vr}),{2:w0/2})
assert not composed
tau=Q(1,24)
power=Q(3,4)-tau
assert power==Q(17,24)
assert 3*power==Q(17,8)>2
assert 1+2*power==Q(29,12)>2

out={
    'bound_sha256':EXPECTED,
    'arithmetic':'Exact rational polynomial and Gaussian-rational arithmetic',
    'Gaunt_integrals_on_minus1_plus1':samples,
    'radial_crossing_projections_zero':True,
    'factorial_bound_checked_l4_through100_gaps1through3':True,
    'maximum_squared_factorial_factor_in_checked_range':str(worst),
    'retained_total_and_derivative_phase_identity':True,
    'tail_Wronskian_sign_and_Hankel_denominator':True,
    'real_wall_value_derivative_hostile_imaginary_part':str(hostile.im),
    'straight_graph_second_boundary_chain_rule':True,
    'remainder_exponents':{'delta_cubed':str(3*power),'eta_delta_squared':str(1+2*power)},
    'scope':'Finite exact algebra tests support the independent all-N proof audit. These are not a numerical PDE certificate, proof-service verification, or an original endpoint result.'
}
(HERE/'RESONANT_EXACT_OUTPUT.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
