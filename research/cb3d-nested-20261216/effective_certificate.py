"""Integer interval certificate for two auxiliary spherical surface loads.
No third-party modules. k=1. The inner effective load is NOT a hard-wall pressure.
See effective-pressures.md for the rigorously bounded parts outside finite sums.
"""
from fractions import Fraction as F
from math import prod, factorial
S=10**220
class I:
    def __init__(self,a,b=None):
        self.a=int(a)*S if b is None else a
        self.b=int(a)*S if b is None else b
        assert self.a<=self.b
    def __add__(self,y):
        y=as_i(y)
        return I(self.a+y.a,self.b+y.b)
    __radd__=__add__
    def __neg__(self):return I(-self.b,-self.a)
    def __sub__(self,y):return self+(-as_i(y))
    def __rsub__(self,y):return as_i(y)+(-self)
    def __mul__(self,y):
        y=as_i(y)
        z=[p*q for p in [self.a,self.b] for q in [y.a,y.b]]
        return I(min(z)//S,-((-max(z))//S))
    __rmul__=__mul__
    def __truediv__(self,y):
        y=as_i(y)
        assert y.a*y.b>0
        return self*I(S*S//y.b,-((-S*S)//y.a))
    def __pow__(self,n):
        assert type(n)==int and n>=0
        s=I(1); w=self
        while n:
            if n&1:s=s*w
            w=w*w;n//=2
        return s
    def show(self):
        return (self.a*10**4//S,-((-self.b*10**4)//S))
def as_i(x):
    if type(x)==int:return I(x)
    assert isinstance(x,I)
    return x
def dec(x):
    t=F(x)*S
    assert t.denominator==1
    return t.numerator
tiny=I(-1,1)
def J(l,x):
    # (2l+1)!! j_l(x) / x^l
    v=x*x; z=I(1); y=z
    for m in range(1,181):
        z=-z*v/(2*m*(2*l+2*m+1))
        y=y+z
    return y+tiny
def cos(x):
    v=x*x;z=I(1);y=z
    for m in range(1,181):
        z=-z*v/(2*m*(2*m-1))
        y=y+z
    return y+tiny
def radial(x):
    assert 4*S<=x.a<=x.b<=8*S
    v=x*x
    yy=[cos(x)]; yy.append(yy[0]+v*J(0,x))
    for m in range(1,64):
        yy.append(yy[-1]-v*yy[-2]/((2*m-1)*(2*m+1)))
    jj=[];y=[]
    for m in range(65):
        d=prod(range(1,2*m,2))
        jj.append(J(m,x)*x**m/(d*(2*m+1)))
        y.append(-yy[m]*d/x**(m+1))
    return jj,y
def finite(a,bdata):
    ja,ya=radial(a);jb,yb=bdata
    assert ja[0].b<0 and ja[1].a>0
    assert jb[0].a>0 and jb[1].a>0
    E=I(0);P=I(0)
    X=[];Y=[];H=[]
    for l in range(65):
        X.append(ja[l]*yb[l]-jb[l]*ya[l])
        Y.append(jb[l]/ja[l])
        H.append(jb[l]*jb[l]+yb[l]*yb[l])
        E=E+(2*l+1)*X[l]*Y[l]/H[l]
        if l:
            cross=(jb[l-1]*jb[l]+yb[l-1]*yb[l])/(H[l-1]*H[l])
            P=P+a*l*cross*(X[l-1]*Y[l]-X[l]*Y[l-1])
    tail=I(-S//10**50,S//10**50)
    return E+tail,P+tail
def main():
    assert __debug__
    # next Taylor coefficients bounded by the cosine one. ratios below one.
    assert S*8**362 < factorial(362)
    # for l>=64 the bound on the combined tails in the text
    assert 10**50*100000*(16**64)**2 < prod(range(1,128,2))**2
    for lo,hi,b,sign in [('4.49340871765','4.49340871768','7.8',-1),
                          ('4.49340459512','4.49340459515','8',1)]:
        lo=dec(lo);hi=dec(hi);bd=radial(I(dec(b),dec(b)))
        E0=finite(I(lo,lo),bd)[0]
        E1=finite(I(hi,hi),bd)[0]
        P=finite(I(lo,hi),bd)[1]
        print('b',b,'interval enclosures in units of 1/10000',E0.show(),E1.show(),P.show())
        assert E0.a>0>E1.b and (P*sign).a>0
    print('PASS for the two auxiliary loads only')
if __name__=='__main__':main()
