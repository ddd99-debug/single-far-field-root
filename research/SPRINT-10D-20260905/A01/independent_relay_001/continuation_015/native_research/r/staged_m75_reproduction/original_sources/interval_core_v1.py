"""Decimal interval primitives, standard library only, for a scoped certificate.

Every arithmetic endpoint is rounded outward. Transcendentals use either
correctly-rounded Decimal sqrt expanded by one ulp, or Taylor bounds.
This is proof source to audit, not an external interval package assertion.
"""
from decimal import Decimal, Context, ROUND_FLOOR, ROUND_CEILING
import math

LO=Context(prec=55,rounding=ROUND_FLOOR)
HI=Context(prec=55,rounding=ROUND_CEILING)


class I:
    def __init__(self,a=0,b=None):
        if isinstance(a,I):
            self.a,self.b=a.a,a.b; return
        self.a=Decimal(str(a)); self.b=Decimal(str(a if b is None else b))
        assert self.a<=self.b
    def __add__(self,y):
        y=I(y); return I(LO.add(self.a,y.a),HI.add(self.b,y.b))
    __radd__=__add__
    def __neg__(self): return I(self.b.copy_negate(),self.a.copy_negate())
    def __sub__(self,y): return self+-I(y)
    def __rsub__(self,y): return I(y)+-self
    def __mul__(self,y):
        y=I(y); ps=[(x,z) for x in (self.a,self.b) for z in (y.a,y.b)]
        return I(min(LO.multiply(x,z) for x,z in ps),max(HI.multiply(x,z) for x,z in ps))
    __rmul__=__mul__
    def __truediv__(self,y):
        y=I(y); assert not y.a<=0<=y.b
        return self*I(LO.divide(Decimal(1),y.b),HI.divide(Decimal(1),y.a))
    def __rtruediv__(self,y): return I(y)/self
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        z=I(1)
        for _ in range(n):z=z*self
        return z
    def mag(self):return max(self.a.copy_abs(),self.b.copy_abs())
    def sq(self):
        hi=HI.multiply(self.mag(),self.mag())
        lo=Decimal(0) if self.a<=0<=self.b else min(LO.multiply(self.a,self.a),LO.multiply(self.b,self.b))
        return I(lo,hi)
    def sqrt(self):
        assert self.a>=0
        aa=LO.sqrt(self.a);bb=HI.sqrt(self.b)
        return I(max(Decimal(0),LO.next_minus(aa)),HI.next_plus(bb))
    def aslist(self):return [str(self.a),str(self.b)]


def sincos(x):
    x=I(x)
    # Midpoint rounded arbitrarily; enclosure radius computed outward.
    mid=LO.divide(LO.add(x.a,x.b),Decimal(2))
    rad=max(HI.subtract(mid,x.a).copy_abs(),HI.subtract(x.b,mid).copy_abs())
    v=I(mid);v2=v*v
    ss=I(0);cc=I(0);ts=v;tc=I(1)
    for j in range(120):
        ss=ss+ts;cc=cc+tc
        ts=-ts*v2/((2*j+2)*(2*j+3))
        tc=-tc*v2/((2*j+1)*(2*j+2))
    # Taylor orders 239 and 238, real-axis derivatives bounded by one.
    ms=I(v.mag())**240/math.factorial(240)
    mc=I(v.mag())**239/math.factorial(239)
    es=HI.add(ms.b,rad);ec=HI.add(mc.b,rad)
    return ss+I(es.copy_negate(),es),cc+I(ec.copy_negate(),ec)


class C:
    def __init__(self,re=0,im=0):
        if isinstance(re,C):self.re,self.im=re.re,re.im
        else:self.re,self.im=I(re),I(im)
    def __add__(self,z):z=C(z);return C(self.re+z.re,self.im+z.im)
    __radd__=__add__
    def __neg__(self):return C(-self.re,-self.im)
    def __sub__(self,z):return self+-C(z)
    def __rsub__(self,z):return C(z)+-self
    def __mul__(self,z):
        z=C(z);return C(self.re*z.re-self.im*z.im,self.re*z.im+self.im*z.re)
    __rmul__=__mul__
    def __truediv__(self,z):
        z=C(z);den=z.re.sq()+z.im.sq()
        return C((self.re*z.re+self.im*z.im)/den,(self.im*z.re-self.re*z.im)/den)
    def __rtruediv__(self,z):return C(z)/self
    def l1mag(self):return HI.add(self.re.mag(),self.im.mag())
    def aslist(self):return [self.re.aslist(),self.im.aslist()]


def expi(x):
    s,c=sincos(x);return C(c,s)


def hankel(x,n):
    x=I(x);ee=expi(x)
    h=[C(0,-1)*ee/C(x),-ee*(1+C(0,1)/C(x))/C(x)]
    for l in range(1,n):h.append((2*l+1)*h[-1]/C(x)-h[-2])
    return h[:n+1]


def legendre(x,n,deriv=False):
    x=I(x);p=[I(1),x];dp=[I(0),I(1)]
    for l in range(1,n):
        p.append(((2*l+1)*x*p[-1]-l*p[-2])/(l+1))
        dp.append(((2*l+1)*(p[-2]+x*dp[-1])-l*dp[-2])/(l+1))
    return (p[:n+1],dp[:n+1]) if deriv else p[:n+1]


if __name__=='__main__':
    for x in ('0','1','3','13','19'):
        print(x,[v.aslist() for v in sincos(I(x))])

