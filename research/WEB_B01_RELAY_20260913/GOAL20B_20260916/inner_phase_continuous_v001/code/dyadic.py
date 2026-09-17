"""Directed dyadic intervals, adapted from the retained round06 primitive.
1024 bits retained for rigorous complex inner-node evaluation.
Arithmetic rules are inherited from round10; exact-integer fast paths are regression checked.
No old main is called.
No inherited research main is executed.
"""
from __future__ import annotations
from fractions import Fraction as F
from math import isqrt
BITS=1024
S=1<<BITS

def ceildiv(a,b):return -((-a)//b)
class R:
    __slots__=('lo','hi')
    def __init__(self,x=0,hi=None,raw=False):
        if raw:self.lo,self.hi=int(x),int(hi);return
        if isinstance(x,R):self.lo,self.hi=x.lo,x.hi;return
        if isinstance(x,int) and hi is None:self.lo=self.hi=x*S;return
        a=F(x);b=a if hi is None else F(hi)
        self.lo=(a.numerator*S)//a.denominator;self.hi=ceildiv(b.numerator*S,b.denominator)
        if self.lo>self.hi:raise ValueError('reversed interval')
    def __add__(self,o):
        if isinstance(o,C):return NotImplemented
        o=o if isinstance(o,R) else R(o);return R(self.lo+o.lo,self.hi+o.hi,raw=True)
    __radd__=__add__
    def __neg__(self):return R(-self.hi,-self.lo,raw=True)
    def __sub__(self,o):
        if isinstance(o,C):return C(self)-o
        return self+-R(o)
    def __rsub__(self,o):return R(o)+-self
    def __mul__(self,o):
        if isinstance(o,C):return NotImplemented
        if isinstance(o,int):
            return R(self.lo*o,self.hi*o,raw=True) if o>=0 else R(self.hi*o,self.lo*o,raw=True)
        o=o if isinstance(o,R) else R(o);q=(self.lo*o.lo,self.lo*o.hi,self.hi*o.lo,self.hi*o.hi)
        return R(min(q)//S,ceildiv(max(q),S),raw=True)
    __rmul__=__mul__
    def inv(self):
        if self.lo<=0<=self.hi:raise ZeroDivisionError('interval includes zero')
        return R((S*S)//self.hi,ceildiv(S*S,self.lo),raw=True)
    def __truediv__(self,o):
        if isinstance(o,C):return C(self)/o
        if isinstance(o,int):
            if not o:raise ZeroDivisionError()
            if o>0:return R(self.lo//o,ceildiv(self.hi,o),raw=True)
            return -self/(-o)
        return self*R(o).inv()
    def __rtruediv__(self,o):return R(o)*self.inv()
    def __pow__(self,n):
        if n<0:return self.inv()**(-n)
        a=R(1);b=self
        while n:
            if n&1:a=a*b
            n//=2
            if n:b=b*b
        return a
    def sq(self):
        low=0 if self.lo<=0<=self.hi else min(self.lo*self.lo,self.hi*self.hi)
        high=max(self.lo*self.lo,self.hi*self.hi)
        return R(low//S,ceildiv(high,S),raw=True)
    def sqrt(self):
        if self.lo<0:raise ValueError('sqrt negative')
        l=isqrt(self.lo*S);h=isqrt(self.hi*S)
        if h*h<self.hi*S:h+=1
        return R(l,h,raw=True)
    def absint(self):return max(abs(self.lo),abs(self.hi))
    def upperabs(self):return F(self.absint(),S)
    def upper(self):return F(self.hi,S)
    def lower(self):return F(self.lo,S)
    def widen(self,e):
        k=R(e).hi;return R(self.lo-k,self.hi+k,raw=True)
    def dump(self):return {'lo_integer':str(self.lo),'hi_integer':str(self.hi),'binary_scale':BITS}
class C:
    __slots__=('r','i')
    def __init__(self,r=0,i=0):
        if isinstance(r,C):self.r,self.i=r.r,r.i
        else:self.r,self.i=(r if isinstance(r,R) else R(r)),(i if isinstance(i,R) else R(i))
    def __add__(self,o):
        if not isinstance(o,C):return C(self.r+o,self.i)
        return C(self.r+o.r,self.i+o.i)
    __radd__=__add__
    def __neg__(self):return C(-self.r,-self.i)
    def __sub__(self,o):return self+-C(o)
    def __rsub__(self,o):return C(o)+-self
    def __mul__(self,o):
        if not isinstance(o,C):return C(self.r*o,self.i*o)
        return C(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
    __rmul__=__mul__
    def conj(self):return C(self.r,-self.i)
    def __truediv__(self,o):
        if not isinstance(o,C):return C(self.r/o,self.i/o)
        den=o.r.sq()+o.i.sq();num=self*o.conj();return C(num.r/den,num.i/den)
    def __rtruediv__(self,o):return C(o)/self
    def __pow__(self,n):
        if n<0:return (C(1)/self)**(-n)
        a=C(1);b=self
        while n:
            if n&1:a=a*b
            n//=2
            if n:b=b*b
        return a
    def upperabs(self):
        k=isqrt(self.r.absint()**2+self.i.absint()**2)
        if k*k<self.r.absint()**2+self.i.absint()**2:k+=1
        return F(k,S)
    def lowerabs(self):
        def d(x):return 0 if x.lo<=0<=x.hi else min(abs(x.lo),abs(x.hi))
        return F(isqrt(d(self.r)**2+d(self.i)**2),S)
    def widen(self,e):return C(self.r.widen(e),self.i.widen(e))
    def dump(self):return {'real':self.r.dump(),'imag':self.i.dump()}
I=C(0,1)
def expc(z):
    z=C(z);a=z.upperabs();k=0
    while a>F(1,2):a/=2;k+=1
    z=z/(1<<k);t=C(1);v=C(1)
    for n in range(1,161):t=t*z/n;v=v+t
    # Full exponential tail: after order160, successive absolute ratio <=a/162.
    import math
    e=a**161/F(math.factorial(161))/(1-a/162)
    v=v.widen(e)
    for _ in range(k):v=v*v
    return v

def from_record(o):
    if 'binary_scale' in o:return R(F(int(o['lo_integer']),1<<o['binary_scale']),F(int(o['hi_integer']),1<<o['binary_scale']))
    return R(F(int(o['numerator']),int(o['denominator'])))
def rat(o):return F(int(o['numerator']),int(o['denominator']))
