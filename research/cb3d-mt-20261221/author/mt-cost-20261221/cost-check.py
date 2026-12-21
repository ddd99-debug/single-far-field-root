"""Proof-side interval checks. Python 3.10+ standard library, no floats for bounds.
Usage: python -B cost-check.py. Keep assertions enabled. See cost-proof.md.
"""
from math import isqrt,factorial,prod
from fractions import Fraction as F
assert __debug__
P=180
S=1<<P
class I:
    """Real interval with endpoints represented by integers in units 1/S."""
    __slots__='l','h'
    def __init__(self,a,b=None):
        if b is not None:
            self.l,self.h=a,b
            assert a<=b
        elif isinstance(a,int):self.l=self.h=a*S
        else:
            assert isinstance(a,F)
            n=a.numerator*S
            d=a.denominator
            self.l=n//d
            self.h=-((-n)//d)
    def __neg__(x):return I(-x.h,-x.l)
    def __add__(x,y):
        if not isinstance(y,I):y=I(y)
        return I(x.l+y.l,x.h+y.h)
    __radd__=__add__
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return -x+y
    def __mul__(x,y):
        if not isinstance(y,I):y=I(y)
        a=x.l*y.l,x.l*y.h,x.h*y.l,x.h*y.h
        return I(min(a)//S,-((-max(a))//S))
    __rmul__=__mul__
    def __truediv__(x,y):
        if not isinstance(y,I):y=I(y)
        assert y.l>0
        return x*I(S*S//y.h,-((-S*S)//y.l))
    def __rtruediv__(x,y):return I(y)/x
    def __pow__(x,n):
        assert isinstance(n,int) and n>=0
        if n==0:return I(1)
        if n==1:return x
        y=x**(n//2)
        return y*y if n%2==0 else y*y*x
    def encl(x,n=6):return [x.l*10**n//S,-((-x.h*10**n)//S)]
L=isqrt(2*S*S)
rt=I(L,L+1)
mu=rt/2
def plus(p,q):
    d=p.copy()
    for k,z in q.items():d[k]=d.get(k,0)+z
    return d
def times(p,q):
    d={}
    for (i,j),a in p.items():
        for (k,l),b in q.items():
            m=(i+k,j+l)
            d[m]=d.get(m,0)+a*b
    return d
def derivative(p,d):
    return {(i-(d==0),j-(d==1)):v*(i,j)[d] for (i,j),v in p.items() if (i,j)[d]}
def int1(p,a,b):
    assert all(j==0 for i,j in p)
    return sum(I(1)*z*(b**(i+1)-a**(i+1))/(i+1) for (i,j),z in p.items())
def subint(p,q):
    # substitute Y=q(x) in the Y-antiderivative vanishing at 0
    r={}
    powers=[{(0,0):1}]
    for (i,j),z in p.items():
        while len(powers)<j+2:powers.append(times(powers[-1],q))
        r=plus(r,times({(i,0):I(1)*z/(j+1)},powers[j+1]))
    return r
def volume(p):
    a=subint(p,{(0,0):1,(2,0):-1})
    b=subint(p,{(0,0):-1,(1,0):2*rt,(2,0):-1})
    return int1(a,I(-1),mu)-int1(b,rt-1,mu)
def ritz():
    vec=[594,-1004,710,-189,1101,-2144,1225,885,-2066,1038,397,-664,-22,37,-231,-131]
    terms=[(i,j) for i in range(7) for j in range((6-i)//2+1)]
    assert len(terms)==len(vec)
    f=times(dict(zip(terms,vec)),times({(0,0):1,(2,0):-1,(0,1):-1},
                                       {(0,0):1,(1,0):-2*rt,(2,0):1,(0,1):1}))
    fx=derivative(f,0)
    y={(0,1):1}
    f1=plus(f,times({(0,1):2},derivative(f,1)))
    a=times(f,f)
    q=volume(plus(plus(a,times(f1,f1)),times(y,times(fx,fx))))/volume(times(y,a))
    assert q.h<F(21737,1000)*S
    print('Ritz upper test, units 1e-6',q.encl())
def bes(t,n,l=1):
    assert l in (0,1)
    return sum((-1)**k*(2*(k+1))**l*t**(2*k+l)/factorial(2*k+1+2*l) for k in range(n+1))
def cap():
    lo,hi=F(449,100),F(45,10)
    assert bes(lo,19)>0>bes(hi,20)
    b=F(57,10)
    assert 3*bes(b,19)/b-bes(b,20,0)>0
    s=F(0)
    for j in range(12):
        a=F(48+4*j,100)
        d=a+F(1,25)
        c=(1+a*a)/(2*F(1414,1000)*a)
        h=min(bes(a*lo,19),bes(d*hi,19))
        assert 0<c<1 and h>0
        s+=(d-a)*a*a*h*h*(1-c**3)*(1+lo**2)
    assert s>F(145,1000)
    lam=lo*lo+(b*b-lo*lo)*s
    assert lam>F(219,10)
    print("removed mass and m=0 second lower tests, units 1e-6",I(s).encl(),I(lam).encl())
def coeffs(n):
    u,v=I(1),mu
    a,b=I(0),I(1)
    yield u,a
    for l in range(1,n):
        yield v,b
        u,v,a,b=v,((2*l+1)*mu*v-l*u)/(l+1),b,((2*l+1)*(v+mu*b)-l*a)/(l+1)
def envelope():
    n=32
    tail=F((2*n+1)*n*(n+1)*5**(n-1),2*prod(range(1,2*n,2)))
    assert 2*tail<F(1,10**16)
    err=I(F(1,10**16)).h
    error=I(-err,err)
    pp=list(coeffs(n))
    lo=[10*S,10*S,10*S]
    hi=[-10*S,-10*S,-10*S]
    # R in [4.49,4.67]
    z=10
    for j in range(449*z,467*z):
        r=I(I(F(j,100*z)).l,I(F(j+1,100*z)).h)
        a,b=I(0),-1/r
        c,d=-1/r,-1/(r*r)
        qr=qi=dr=di=error
        for l,(p,dp) in enumerate(pp):
            div=(2*l+1)/(r*r*(a*a+b*b))
            x,y=(( -b,-a),(a,-b),(b,a),(-a,b))[l%4]
            x,y=x*div,y*div
            qr,qi,dr,di=qr+p*x,qi+p*y,dr+dp*x,di+dp*y
            e=(2*l+3)/r
            a,b,c,d=c,d,e*c-a,e*d-b
        for k,v in enumerate((qr*qr+qi*qi,qr*di-qi*dr,qr*dr+qi*di)):
            lo[k]=min(lo[k],v.l)
            hi[k]=max(hi[k],v.h)
    print('pressure |q|^2, Im(conj(q) q_Z), Re(conj(q) q_Z) units 1e-6',
          [I(a,b).encl() for a,b in zip(lo,hi)])
    assert lo[0]>F(27,1000)*S and hi[0]<F(35,1000)*S and lo[1]>F(1,4)*S
if __name__=='__main__':
    ritz()
    cap()
    envelope()
