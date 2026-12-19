"""Certified reference sphere inequalities. Python 3, standard library, no floating decisions."""
from fractions import Fraction as F
from math import comb, factorial, prod
if not __debug__: raise RuntimeError("run without -O")
S = 10**60
N = 22
def divup(n,d): return -((-n)//d)
class I:
    # Signed integers divided by S. Round out after each arithmetic operation.
    def __init__(self,a,b=None):
        self.a,self.b=a,a if b is None else b
        assert self.a<=self.b
    def __add__(self,o):
        o=box(o)
        return I(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self): return I(-self.b,-self.a)
    def __sub__(self,o): return self+(-box(o))
    def __rsub__(self,o): return -self+o
    def __mul__(self,o):
        o=box(o)
        p=[x*y for x in (self.a,self.b) for y in (o.a,o.b)]
        return I(min(p)//S,divup(max(p),S))
    __rmul__=__mul__
    def inv(self):
        assert self.a*self.b>0
        return I(S*S//self.b,divup(S*S,self.a))
    def __truediv__(self,o): return self*box(o).inv()
    def __rtruediv__(self,o): return self.inv()*o
    def inside(self,l,h): return F(l)*S<self.a and self.b<F(h)*S
    def __repr__(self): # display only
        return '[%.14g,%.14g]'%(self.a/S,self.b/S)
def box(x):
    if isinstance(x,I):return x
    y=F(x)*S
    return I(y.numerator//y.denominator,divup(y.numerator,y.denominator))
def seg(l,h):return I(box(l).a,box(h).b)
def plus(z,w):return (z[0]+w[0],z[1]+w[1])
def times(z,t):return (z[0]*t,z[1]*t)
def mul(z,w):
    x,y=z
    u,v=w
    return x*u-y*v,x*v+y*u
def conj(z):return z[0],-z[1]
def inv(z):return times(conj(z),1/(z[0]*z[0]+z[1]*z[1]))
def cis(x): # exact rational x
    x=F(x); assert abs(x)<=4
    err=F(4**57,factorial(57))
    return tuple(box(sum((-1)**(i//2)*x**i/factorial(i) for i in range(j,57,2)))+seg(-err,err) for j in (0,1))
def H(x):
    x=box(x)
    a=[(box(0),box(-1)),(box(-1),-1/x)]
    for l in range(1,N-1):a.append(plus(times(a[l],(2*l+1)/x),times(a[l-1],-1)))
    return a
ip=[(box(1),box(0)),(box(0),box(1)),(box(-1),box(0)),(box(0),box(-1))]
P=[[F(1)],[F(0),F(1)]]
for l in range(1,N-1):
    P.append([((2*l+1)*u-l*v)/(l+1) for u,v in zip([F(0)]+P[l],P[l-1]+[F(0)]*2)])
def pressure(R): # monomial coefficients of Q
    a=[(box(0),box(0)) for _ in range(N)]
    for l,h in enumerate(H(R)):
        c=times(mul(ip[(l-1)%4],inv(h)),2*l+1)
        for j,p in enumerate(P[l]):a[j]=plus(a[j],times(c,p))
    return a
def val(a,u):
    y=(box(0),box(0))
    for v in a[::-1]: y=plus(times(y,u),v)
    return y
def derivative(a):return [times(a[j],j) for j in range(1,len(a))]
def product(a,b,part): # real or imaginary part of conjugate(a) * b
    d=[box(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):d[i+j]=d[i+j]+mul(conj(x),y)[part]
    return d
def bern(d,sign): # polynomial of sign*t, 0<=t<=1
    n=len(d)-1
    return [sum(sign**j*d[j]*F(comb(i,j),comb(n,j)) for j in range(i+1)) for i in range(n+1)]
def axis(R,z):
    h=H(R); f=H(z); v=(box(0),box(0))
    for l,(hr,hz) in enumerate(zip(h,f)):
        j=mul(cis(R),hr)[0]/R
        term=mul(ip[l%4],mul(hz,inv(hr)))
        v=plus(v,times(term,j*(2*l+1)))
    return plus(cis(z),times(mul(cis(z-R),v),-R/z))
eta=F(1,10**15)
tail=seg(-eta,eta)
e=F(2**N*(2*N+1)*N*(N+1),2*prod(range(1,2*N,2)))
assert 2*e<eta and 2*F(2**N*(2*N+1)*N*N,prod(range(1,2*N,2)))<eta
R=F(3,2);theta=F(213,100)
a=pressure(R)
arr=[mul(cis(theta-R),val(a,u))[1]/R+tail for u in [F(-9,10),0,F(9,10)]]
arr.append(mul(cis(theta),axis(R,4))[1]+tail)
for x,s in zip(arr,['-.75445578','1.20767639','-.47172829','.17462163']):
    assert (x-F(s)).inside('-.00000001','.00000001'), x
for x,k in zip(arr,[-754455785,1207676385,-471728289,174621630]):
    assert x.inside(F(k,10**9),F(k+1,10**9))
print('four projected quantities',arr)
lo,hi='1.7712304808','1.7712304809'
a=pressure(seg(lo,hi)); b=derivative(a)
assert sum(abs(x.a)+abs(x.b) for z in a+b for x in z)<1000*S
D=product(a,b,1)
M=product(a,a,0)
for side,U in [(-1,3),(1,8)]:
    T=[U*x-y for x,y in zip(M,D+[box(0)])]
    for name,d in [('D',D),('U*M-D',T)]:
        c=bern(d,side)
        x=min(c,key=lambda i:i.a)
        print('side',side,name,'min Bernstein',x)
        cut={(-1,'D'):'9',(-1,'U*M-D'):'1',(1,'D'):'2',(1,'U*M-D'):'.3'}
        assert x.a>S*F(cut[side,name])
def end(z):return z[0]+tail,z[1]+tail
q=end(val(a,1))
ratio=mul(inv(q),end(val(b,1)))[1]
assert ratio.inside('5.793315','5.793317')
cross=mul(conj(end(val(a,-1))),q)
print('north angle derivative',ratio,'south-north product',cross)
assert cross[0].inside(3,4) and cross[1].inside('-.00001','.00001')
for R,l,h in [(lo,'-2e-10','-1e-11'),(hi,'1e-10','1e-9')]:
    p=pressure(R)
    v=mul(conj(end(val(p,-1))),end(val(p,1)))[1]
    print('R',R,'imaginary product',v)
    assert v.inside(l,h)
def cisbox(x):
    x=box(x)
    def poly(par):
        y=box(0)
        for j in range(56-par,par-1,-2):
            y=y*x*x+F((-1)**(j//2),factorial(j))
        return y if par==0 else x*y
    err=F(4**57,factorial(57))
    return tuple(poly(p)+seg(-err,err) for p in (0,1))
def J(l,R):
    # After index 24, each ratio is below 1/2. Use twice the bound for term 24.
    t=box(1)
    for j in range(1,l+1):t=t*R/(2*j+1)
    y=t
    for j in range(1,25):
        t=-t*R*R/(2*j*(2*l+2*j+1))
        y=y+t
    rem=max(abs(t.a),abs(t.b))*2
    return y+I(-rem,rem)
def all_axis(R):
    R=box(R)
    co=conj(cisbox(R))
    p=[box(1)]+[box(0)]*N
    zero=(box(0),box(0))
    z=[[ip[3]],[ip[2],times(ip[3],1/R)]]
    for l in range(1,N-1):
        z.append([plus(times(u,(2*l+1)/R),times(v,-1)) for u,v in zip([zero]+z[l],z[l-1]+[zero]*2)])
    for l,h in enumerate(H(R)):
        coeff=times(mul(mul(co,ip[l%4]),inv(h)),(2*l+1)*J(l,R))
        for m,w in enumerate(z[l]):p[m+1]=p[m+1]-sum(mul(coeff,w))
    d=[-sum(p[j+1:]) for j in range(N)]
    v=min(bern(d,1),key=lambda x:x.a)
    print('axis quotient min Bernstein',R,v)
    assert v.a>S*3//4
for R in [box('1.5'),seg(lo,hi)]:all_axis(R)
print('All inequalities PASS. Decimal displays are rounded. Decisions use integer bounds.')
