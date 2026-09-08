"""Exact certificate for two full-series physical shape derivatives.

Only Python integer/Fraction arithmetic is used. The displayed finite intervals
are checked enclosures; the omitted infinite tail is bounded separately below.
This is mathematical certificate code, not a floating-point scattering solver.
"""
from fractions import Fraction as F
from math import factorial
import json

S = 10**60

def ceildiv(a, b):
    return -((-a)//b)

class I:
    def __init__(self, lo, hi=None, raw=False):
        if raw:
            self.lo, self.hi = lo, hi
        else:
            lo = F(lo)
            hi = lo if hi is None else F(hi)
            self.lo = (lo.numerator*S)//lo.denominator
            self.hi = ceildiv(hi.numerator*S, hi.denominator)
        assert self.lo <= self.hi
    def __add__(self, other):
        other = other if isinstance(other, I) else I(other)
        return I(self.lo+other.lo, self.hi+other.hi, raw=True)
    __radd__ = __add__
    def __neg__(self):
        return I(-self.hi, -self.lo, raw=True)
    def __sub__(self, other):
        return self + (-other if isinstance(other, I) else -I(other))
    def __mul__(self, other):
        other = other if isinstance(other, I) else I(other)
        products = [a*b for a in (self.lo,self.hi)
                    for b in (other.lo,other.hi)]
        return I(min(products)//S, ceildiv(max(products),S),raw=True)
    __rmul__ = __mul__
    def inv(self):
        assert self.lo*self.hi > 0
        return I((S*S)//self.hi, ceildiv(S*S,self.lo),raw=True)
    def __truediv__(self, other):
        return self*(other if isinstance(other,I) else I(other)).inv()
    def contained(self,lo,hi):
        return F(self.lo,S) >= F(lo) and F(self.hi,S) <= F(hi)

class C:
    def __init__(self, re=0, im=0):
        self.re = re if isinstance(re,I) else I(re)
        self.im = im if isinstance(im,I) else I(im)
    def __add__(self, other):
        other = other if isinstance(other,C) else C(other)
        return C(self.re+other.re,self.im+other.im)
    __radd__ = __add__
    def __neg__(self):
        return C(-self.re,-self.im)
    def __sub__(self, other):
        return self + (-other if isinstance(other,C) else -C(other))
    def __mul__(self, other):
        other = other if isinstance(other,C) else C(other)
        return C(self.re*other.re-self.im*other.im,
                 self.re*other.im+self.im*other.re)
    __rmul__ = __mul__
    def conj(self):
        return C(self.re,-self.im)
    def inv(self):
        n=self.re*self.re+self.im*self.im
        assert n.lo>0
        return C(self.re/n,-self.im/n)
    def __truediv__(self, other):
        return self*(other if isinstance(other,C) else C(other)).inv()

def phase(n):
    return [C(1),C(0,1),C(-1),C(0,-1)][n%4]

def trig_at_one(offset):
    # Alternating Taylor sum through the positive term numbered 40.
    upper=sum((F((-1)**m,factorial(2*m+offset)) for m in range(41)),F(0))
    lower=upper-F(1,factorial(82+offset))
    return I(lower,upper)

sn,cs=trig_at_one(1),trig_at_one(0)
assert sn.contained(F(84,100),F(85,100))
assert cs.contained(F(54,100),F(55,100))

N=6
L=N+6
H=[C(sn,-cs),C(sn-cs,-cs-sn)]
for ell in range(1,L):
    H.append((2*ell+1)*H[-1]-H[-2])

# Coefficients in the unnormalized Legendre basis P_l. No square roots enter.
f=[C(0,1)*(2*ell+1)*C(H[ell].re)/H[ell] for ell in range(N+2)]
g=[(-phase(ell+1))*(2*ell+1)/H[ell] for ell in range(L+1)]

def mu_times(a):
    b=[C() for _ in a]
    for ell in range(len(a)):
        if ell>0:
            b[ell]=b[ell]+F(ell,2*ell-1)*a[ell-1]
        if ell+1<len(a):
            b[ell]=b[ell]+F(ell+1,2*ell+3)*a[ell+1]
    return b

mf=mu_times(f)
B=[x-y for x,y in zip(f,mf)]
hg=g[:]
for _ in range(6):
    mg=mu_times(hg)
    hg=[F(1,2)*(x-y) for x,y in zip(hg,mg)]

def finite_derivative(trace):
    out=I(0)
    for ell in range(N+1):
        v=-phase(-(ell+1))*trace[ell]/H[ell]
        out=out+F(2,2*ell+1)*(B[ell].conj()*v).re
    return out

bump=finite_derivative(hg)
dilation=finite_derivative(g)
positive_bump=bump+F(1,1000)*dilation
assert bump.contained(F(-23652,10**6),F(-23650,10**6))
assert dilation.contained(F(832787,10**6),F(832790,10**6))
assert positive_bump.contained(F(-22820,10**6),F(-22815,10**6))

def Q(ell):
    return 1 if ell==0 else 2**(ell-1)*factorial(ell-1)
def odd_df(n):
    result=1
    for a in range(1,n+1,2):result*=a
    return result

# For l>=7, an upper bound for the magnitude of the l-th derivative term is
# E_l = 78 Hmax (2l+13)/( (2l-1)!! Q_(l-1) Q_l Q_(l-6) ).
# The proof establishes E_(l+1)/E_l < 1/4 uniformly for all l>=7.
E7=F(78*27,odd_df(13)*Q(6)*Q(7)*Q(1))
tail=F(4,3)*E7
assert tail < F(1,10**8)
assert F(1001,1000)*tail < F(1,10**8)

result={
    'arithmetic':'outward integer intervals, scale 10^60; exact rational Taylor endpoints',
    'last_far_field_degree':N,
    'last_normal_trace_degree':L,
    'finite_bump_derivative':['-23652/1000000','-23650/1000000'],
    'finite_dilation_derivative':['832787/1000000','832790/1000000'],
    'finite_strictly_positive_bump_derivative':['-22820/1000000','-22815/1000000'],
    'tail_bound_for_bump_and_dilation':str(tail),
    'tail_bound_for_positive_bump':str(F(1001,1000)*tail),
    'each_tail_less_than':'1/100000000',
    'conclusion':'The full derivative for ((1-mu)/2)^6+1/1000 lies strictly between -23/1000 and -22/1000; the full dilation derivative lies strictly between 832/1000 and 834/1000.'
}
print(json.dumps(result,indent=2))
