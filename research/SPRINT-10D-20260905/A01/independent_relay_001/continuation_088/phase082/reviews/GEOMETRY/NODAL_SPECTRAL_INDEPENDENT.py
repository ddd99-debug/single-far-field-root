"""Independent rational E8/rank7 check; no scientific packages or model calls.

Different enclosure arithmetic and spherical-Hankel recurrence from the author.
All sign decisions use integer rational enclosures; floats are never used.
"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json

S = 10**30
def ceildiv(a, b):
    return -((-a)//b)
class Box:
    def __init__(self, lower, upper=None):
        self.lo = lower
        self.hi = lower if upper is None else upper
        assert self.lo <= self.hi
    @staticmethod
    def rational(q):
        q = F(q)
        return Box((q.numerator*S)//q.denominator,
                   ceildiv(q.numerator*S, q.denominator))
    def __add__(self, other):
        other = box(other)
        return Box(self.lo+other.lo, self.hi+other.hi)
    __radd__ = __add__
    def __neg__(self): return Box(-self.hi, -self.lo)
    def __sub__(self, other): return self + (-box(other))
    def __rsub__(self, other): return box(other) + (-self)
    def __mul__(self, other):
        other = box(other)
        values = [a*b for a in (self.lo,self.hi) for b in (other.lo,other.hi)]
        return Box(min(values)//S, ceildiv(max(values),S))
    __rmul__ = __mul__
    def reciprocal(self):
        assert self.lo*self.hi > 0
        values = [F(S*S,self.lo), F(S*S,self.hi)]
        low, high = min(values), max(values)
        return Box(low.numerator//low.denominator,ceildiv(high.numerator,high.denominator))
    def __truediv__(self, other): return self*box(other).reciprocal()
    def __rtruediv__(self, other): return box(other)*self.reciprocal()
    def sqrt(self):
        assert self.lo >= 0
        return Box(isqrt(self.lo*S), isqrt(self.hi*S)+1)
    def within(self,a,b): return a*S < self.lo <= self.hi < b*S
    def data(self):
        return {'lo':str(F(self.lo,S)), 'hi':str(F(self.hi,S))}
def box(q): return q if isinstance(q,Box) else Box.rational(q)

def atan_bounds(n,count):
    value=sum(F((-1)**r,(2*r+1)*n**(2*r+1)) for r in range(count))
    nxt=F((-1)**count,(2*count+1)*n**(2*count+1))
    bounds=sorted([value,value+nxt])
    return Box(Box.rational(bounds[0]).lo,Box.rational(bounds[1]).hi)

# The tangent identity and 0<4 atan(1/5)-atan(1/239)<pi/2
# establish the branch of Machin's formula; alternating remainders enclose it.
assert (F(120,119)-F(1,239))/(1+F(120,119)*F(1,239)) == 1
pi=16*atan_bounds(5,44)-4*atan_bounds(239,14)
gap=2*pi
product=(-15+(40*gap*gap-375).sqrt())/4
x=(-gap+(gap*gap+4*product).sqrt())/2
y=x+gap
assert x.within(0,1) and (y*y).hi < 56*S

def add_poly(p,q):
    return [(p[i] if i<len(p) else 0)+(q[i] if i<len(q) else 0)
            for i in range(max(len(p),len(q)))]
def scale_poly(p,c): return [c*a for a in p]
def mul_poly(p,q):
    out=[0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): out[i+j]+=a*b
    return out
def deriv_poly(p): return [i*p[i] for i in range(1,len(p))]
def integrate_poly(p): return sum(F(2*a,i+1) for i,a in enumerate(p) if i%2==0)
def evaluate_poly(p,z):
    out=box(0)
    for c in reversed(p): out=out*z+c
    return out

# h_l(z)=exp(iz)/z*(Qreal_l(1/z)+i Qimag_l(1/z)).
# Build Q via h_l=(2l-1)h_(l-1)/z-h_(l-2), independently of factorial coefficients.
qr=[[0],[-1]]
qi=[[-1],[0,-1]]
for ell in range(2,7):
    qr.append(add_poly(scale_poly([0]+qr[-1],2*ell-1),scale_poly(qr[-2],-1)))
    qi.append(add_poly(scale_poly([0]+qi[-1],2*ell-1),scale_poly(qi[-2],-1)))
assert qr[3]==[1,0,-15] and qi[3]==[0,6,0,-15]
qx=[(evaluate_poly(qr[l],1/x),evaluate_poly(qi[l],1/x)) for l in range(7)]
qy=[(evaluate_poly(qr[l],1/y),evaluate_poly(qi[l],1/y)) for l in range(7)]
det={}
expected={1:(-2,-1),2:(-7,-6),4:(412,413),5:(6727,6728),6:(83336,83337)}
for ell,(lo,hi) in expected.items():
    d=qx[ell][0]*qy[ell][1]-qx[ell][1]*qy[ell][0]
    assert d.within(lo,hi)
    det[str(ell)]={'strict_integer_bounds':[lo,hi],**d.data()}

# Resonance makes h3(y)/h3(x) real; evaluate it with the nonzero imaginary parts.
ratio=(x/y)*qy[3][1]/qx[3][1]
gamma=x*x/(y*y*ratio*ratio)
weights={}
even_controls={}
for ell in (2,4,6):
    polynomial=scale_poly(qr[ell],-(2*ell+1)*((-1)**(ell//2)))
    even_controls[str(ell)]=polynomial
    weights[ell]=gamma*evaluate_poly(polynomial,1/y)-evaluate_poly(polynomial,1/x)
assert even_controls == {'2':[0,-15], '4':[0,-90,0,945], '6':[0,-273,0,16380,0,-135135]}

legendre=[[1],[0,1]]
for ell in range(2,7):
    numerator=add_poly(scale_poly([0]+legendre[-1],2*ell-1),scale_poly(legendre[-2],-(ell-1)))
    legendre.append(scale_poly(numerator,F(1,ell)))
gaunt={}
values={}
expected_beta=[(165903,165904),(-129365,-129364),(55547,55548),(-9135,-9134)]
p=legendre[3]
for order in range(4):
    density=mul_poly(p,p)
    for _ in range(order): density=mul_poly(density,[1,0,-1])
    coefficients={ell:integrate_poly(mul_poly(density,legendre[ell]))/integrate_poly(density) for ell in (2,4,6)}
    val=sum((weights[ell]*coefficients[ell] for ell in coefficients),box(0))
    assert val.within(*expected_beta[order])
    gaunt[str(order)]={str(l):str(c) for l,c in coefficients.items()}
    values[str(order)]={'strict_integer_bounds':expected_beta[order], 'multiplicity':1 if order==0 else 2, **val.data()}
    p=deriv_poly(p)

out={'scope':'Independent exact finite spectral certificate; analytic completeness and radial cancellation are audited separately.',
     'arithmetic':'integer fixed-decimal outward intervals at scale 10^30; Fraction Machin remainders',
     'x':x.data(),'y':y.data(),'y_squared':(y*y).data(),
     'determinants':det,'controls_as_polynomials_in_reciprocal_radius':even_controls,
     'gaunt':gaunt,'degree3_block_eigenvalues':values,
     'all_assertions_passed':True}
out_path=Path(__file__).with_suffix('.json')
out_path.write_text(json.dumps(out,indent=2),encoding='utf-8')
print('Independent recurrence and exact interval assertions passed.')
print('Nonresonant degrees:', ', '.join(det))
print('Degree3 multiplicities: 1, 2, 2, 2; all four strict integer intervals confirmed.')
