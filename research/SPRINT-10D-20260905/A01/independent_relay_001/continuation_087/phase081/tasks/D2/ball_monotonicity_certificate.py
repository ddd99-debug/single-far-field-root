"""Exact rational certificate for the unit-plane forward quadratic.

Python standard library only. No finite truncation is claimed as full data:
the omitted spherical Bessel tail is bounded analytically below.
"""
from fractions import Fraction as Q
from math import factorial
import json

class I:
    def __init__(self, lo, hi=None):
        self.lo=Q(lo); self.hi=Q(lo if hi is None else hi)
        assert self.lo <= self.hi
    def __add__(self, other):
        other=other if isinstance(other,I) else I(other)
        return I(self.lo+other.lo,self.hi+other.hi)
    __radd__=__add__
    def __neg__(self): return I(-self.hi,-self.lo)
    def __sub__(self,other): return self+-other if isinstance(other,I) else self+I(-other)
    def __mul__(self,other):
        other=other if isinstance(other,I) else I(other)
        vals=[self.lo*other.lo,self.lo*other.hi,self.hi*other.lo,self.hi*other.hi]
        return I(min(vals),max(vals))
    __rmul__=__mul__
    def __truediv__(self,other):
        other=other if isinstance(other,I) else I(other)
        assert not(other.lo<=0<=other.hi)
        return self*I(1/other.hi,1/other.lo)
    def square(self):
        if self.lo<=0<=self.hi:return I(0,max(self.lo*self.lo,self.hi*self.hi))
        return I(min(self.lo*self.lo,self.hi*self.hi),max(self.lo*self.lo,self.hi*self.hi))

def sin_cos(a,N=70):
    # Alternating Taylor series remainder: all terms after N decrease.
    a=Q(a)
    out=[]
    for shift in (1,0):
        val=sum(((-1)**n*a**(2*n+shift)/factorial(2*n+shift) for n in range(N+1)),Q(0))
        nxt=(-1)**(N+1)*a**(2*N+2+shift)/factorial(2*N+2+shift)
        assert a*a < (2*N+3)*(2*N+4)
        out.append(I(min(val,val+nxt),max(val,val+nxt)))
    return out

def odd_df(n):
    v=1
    for j in range(1,n+1,2):v*=j
    return v

def decimal_enclosure(x,places=16):
    scale=10**places
    lo=(x.lo*scale).__floor__()
    hi=(x.hi*scale).__ceil__()
    return {'lo_numerator':lo,'hi_numerator':hi,'denominator':scale}

def test(a,b,L=20):
    a=Q(a);b=Q(b)
    sn,cs=sin_cos(a)
    js=[sn/a,sn/(a*a)-cs/a]
    ys=[-cs/a,-cs/(a*a)-sn/a]
    for ell in range(1,L):
        js.append(js[-1]*Q(2*ell+1)/a-js[-2])
        ys.append(ys[-1]*Q(2*ell+1)/a-ys[-2])
    partial=I(0)
    for ell,(j,y) in enumerate(zip(js,ys)):
        partial += Q(2*ell+1)*(j*y)/(j.square()+y.square())
    n=L+1
    # |(2l+1) j_l y_l/(j_l^2+y_l^2)| <=
    # a^(2l+1)/((2l-1)!!)^2 * exp(a^2/[2(2l+3)]).
    # exp(x)<=1/(1-x), and successive algebraic terms have ratio
    # a^2/(2l+1)^2 <= a^2/(2n+1)^2 for l>=n.
    x=a*a/Q(2*(2*n+3));ratio=a*a/Q((2*n+1)**2)
    assert x<1 and ratio<1
    tail=a**(2*n+1)/Q(odd_df(2*n-1)**2)/(1-x)/(1-ratio)
    full=partial+I(-tail,tail)
    bracket=full+b*b
    return {'a':str(a),'b':str(b),'L':L,'sin_cos_terms':71,
            'full_series':decimal_enclosure(full),
            'tail_upper':str(tail),
            'Q_times_k_over_4pi':decimal_enclosure(bracket),
            'positive':bracket.lo>0}

def modes(a,b,L=12):
    a=Q(a);b=Q(b)
    sa,ca=sin_cos(a);sb,cb=sin_cos(b)
    ja=[sa/a,sa/(a*a)-ca/a];ya=[-ca/a,-ca/(a*a)-sa/a]
    jb=[sb/b,sb/(b*b)-cb/b]
    for ell in range(1,L):
        ja.append(ja[-1]*Q(2*ell+1)/a-ja[-2])
        ya.append(ya[-1]*Q(2*ell+1)/a-ya[-2])
        jb.append(jb[-1]*Q(2*ell+1)/b-jb[-2])
    out=[]
    for ell in range(L+1):
        value=ja[ell]*ya[ell]/(ja[ell].square()+ya[ell].square())+b*b*jb[ell].square()
        out.append({'ell':ell,'T_eigenvalue_times_k_over_16pi2':decimal_enclosure(value,20),
                    'strict_sign':1 if value.lo>0 else -1 if value.hi<0 else 0})
    return out

if __name__=='__main__':
    print(json.dumps({'status':'EXACT_RATIONAL_WITH_ANALYTIC_INFINITE_TAIL',
        'normalization':'u_s=e^(ikr) f_source/(4pi r)+O(r^-2)',
        'quantity':'Q=(4pi/k)*(S(a)+b^2); D=B_(a/k), B=B_(b/k)',
        'cases':[test(a,Q(4*a,5)) for a in (1,2,3,4,5,6)],
        'selected_ball_modes':modes(3,Q(12,5))},indent=2))
