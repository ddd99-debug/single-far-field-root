"""Exact-rational forward error audit for certify_surface_002.py.

Each Ball carries a range for an intended exact real expression and a
uniform bound for the absolute error of its binary64 evaluation.
Only IEEE basic operations and correctly rounded sqrt are assumed.
No empirical floating error measurement is used as a bound.
"""
from fractions import Fraction as F
from pathlib import Path
import json, math, hashlib

OUT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parent))
u=F(1,2**53)
ETA=F(1,2**1074)  # absolute allowance for every rounded basic operation
def sqrt_bounds(x):
    assert x>=0
    den=2**100
    m=math.isqrt(x.numerator*den*den//x.denominator)
    return F(m,den),F(m+1,den)
def sqrthi(x):return sqrt_bounds(x)[1]
def sqrtlo(x):return sqrt_bounds(x)[0]

class B:
    def __init__(self,l,h=None,e=0):
        self.l=F(l);self.h=F(l if h is None else h)
        ee=F(e);den=2**100
        self.e=F(-((-ee.numerator*den)//ee.denominator),den)
        assert self.l<=self.h and self.e>=0
    def mag(self):return max(abs(self.l),abs(self.h))
    def clip(self,l,h):
        self.l=max(self.l,F(l));self.h=min(self.h,F(h));assert self.l<=self.h
        return self
    def __add__(self,o):
        o=asb(o); l=self.l+o.l;h=self.h+o.h;e=self.e+o.e
        return B(l,h,e+u*(max(abs(l),abs(h))+e)+ETA)
    __radd__=__add__
    def __neg__(self):return B(-self.h,-self.l,self.e)
    def __sub__(self,o):return self+-asb(o)
    def __rsub__(self,o):return asb(o)+-self
    def __mul__(self,o):
        o=asb(o);vv=[self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h]
        e=self.mag()*o.e+o.mag()*self.e+self.e*o.e
        l,h=min(vv),max(vv)
        return B(l,h,e+u*(max(abs(l),abs(h))+e)+ETA)
    __rmul__=__mul__
    def __truediv__(self,o):
        o=asb(o);assert o.l>o.e
        vv=[self.l/o.l,self.l/o.h,self.h/o.l,self.h/o.h]
        l,h=min(vv),max(vv)
        e=(self.e+self.mag()*o.e/o.l)/(o.l-o.e)
        return B(l,h,e+u*(max(abs(l),abs(h))+e)+ETA)
    def __rtruediv__(self,o):return asb(o)/self
    def sqrt(self):
        assert self.l>self.e
        l,h=sqrtlo(self.l),sqrthi(self.h)
        e=self.e/(l+sqrtlo(self.l-self.e))
        return B(l,h,e+u*(h+e)+ETA)

def asb(x):return x if isinstance(x,B) else B(x)
def report(x):return dict(lo=str(x.l),hi=str(x.h),error=str(x.e),error_diagnostic=float(x.e))

# Old executable entry point deliberately omitted in C158 helper copy.
