# Exact dyadic outward interval arithmetic; no floating arithmetic in enclosure operations.
from fractions import Fraction
from math import isqrt,factorial
Q=1<<1024
class I:
 __slots__=('lo','hi')
 def __init__(self,x=0,y=None,raw=False):
  if raw:self.lo=int(x);self.hi=int(y);return
  x=Fraction(x);y=x if y is None else Fraction(y)
  self.lo=(x.numerator*Q)//x.denominator
  self.hi=-((-y.numerator*Q)//y.denominator)
 def __add__(a,b):
  if isinstance(b,C):return NotImplemented
  if not isinstance(b,I):b=I(b)
  return I(a.lo+b.lo,a.hi+b.hi,raw=True)
 __radd__=__add__
 def __neg__(a):return I(-a.hi,-a.lo,raw=True)
 def __sub__(a,b):return a+-asI(b)
 def __rsub__(a,b):return asI(b)+-a
 def __mul__(a,b):
  if isinstance(b,C):return NotImplemented
  b=asI(b);v=[a.lo*b.lo,a.lo*b.hi,a.hi*b.lo,a.hi*b.hi]
  return I(min(v)//Q,-((-max(v))//Q),raw=True)
 __rmul__=__mul__
 def inv(a):
  assert not a.lo<=0<=a.hi
  return I((Q*Q)//a.hi,-((-Q*Q)//a.lo),raw=True)
 def __truediv__(a,b):
  if isinstance(b,C):return NotImplemented
  return a*asI(b).inv()
 def __rtruediv__(a,b):return asI(b)*a.inv()
 def __pow__(a,n):
  assert n>=0
  v=I(1)
  while n:
   if n&1:v=v*a
   a=a*a;n//=2
  return v
 def sq(a):
  lo=0 if a.lo<=0<=a.hi else min(a.lo*a.lo,a.hi*a.hi)
  hi=max(a.lo*a.lo,a.hi*a.hi)
  return I(lo//Q,-((-hi)//Q),raw=True)
 def sqrt(a):
  assert a.lo>=0
  l=isqrt(a.lo*Q);h=isqrt(a.hi*Q)
  if h*h<a.hi*Q:h+=1
  return I(l,h,raw=True)
 def absup(a):return max(abs(a.lo),abs(a.hi))
 def midfloat(a):return (a.lo+a.hi)/(2*Q)
 def widthfloat(a):return (a.hi-a.lo)/Q
 def __repr__(a):return '[%.17g, %.17g]'%(a.lo/Q,a.hi/Q)
def asI(x):return x if isinstance(x,I) else I(x)
class C:
 __slots__=('re','im')
 def __init__(self,re=0,im=0):self.re=asI(re);self.im=asI(im)
 def __add__(a,b):
  b=asC(b);return C(a.re+b.re,a.im+b.im)
 __radd__=__add__
 def __neg__(a):return C(-a.re,-a.im)
 def __sub__(a,b):return a+-asC(b)
 def __rsub__(a,b):return asC(b)+-a
 def __mul__(a,b):
  b=asC(b);return C(a.re*b.re-a.im*b.im,a.re*b.im+a.im*b.re)
 __rmul__=__mul__
 def inv(a):
  den=a.re.sq()+a.im.sq();return C(a.re/den,-a.im/den)
 def __truediv__(a,b):return a*asC(b).inv()
 def __rtruediv__(a,b):return asC(b)*a.inv()
 def abs1up(a):return a.re.absup()+a.im.absup()
 def abs2(a):return a.re.sq()+a.im.sq()
 def midcomplex(a):return complex(a.re.midfloat(),a.im.midfloat())
 def __repr__(a):return str(a.re)+' + i '+str(a.im)
def asC(z):
 if isinstance(z,C):return z
 if isinstance(z,complex):return C(Fraction(z.real),Fraction(z.imag))
 return C(z)
def i_pow(n):return [C(1),C(0,1),C(-1),C(0,-1)][n%4]
def expi(x):
 # Taylor remainder exp(|x|)|x|^(L+1)/(L+1)!; |x|<=10, exp(10)<3^10.
 assert x.absup()<=10*Q
 mid=(x.lo+x.hi)//2;rad=max(mid-x.lo,x.hi-mid)
 xc=I(mid,mid,raw=True);t=C(1);v=t
 for n in range(1,181):t=t*C(0,xc)/n;v=v+t
 rem=I(Fraction(3**10*10**181,factorial(181)))
 rr=I(-rem.hi-rad,rem.hi+rad,raw=True)
 return v+C(rr,rr)
def hank(x,N):
 ex=expi(x);h=[C(0,-1)*ex/x]
 if N:h.append(-ex*(C(1)+C(0,1)/x)/x)
 for l in range(1,N):h.append((2*l+1)/x*h[l]-h[l-1])
 hp=[h[0]*(C(0,1)-1/x)]
 for l in range(1,N+1):hp.append(h[l-1]-(l+1)/x*h[l])
 return h,hp

def js(x,N):
 assert x.lo==3*Q and x.hi==3*Q and N>=0
 vals=[];lead=I(1)
 for l in range(N+1):
  if l:lead=lead*x/(2*l+1)
  t=I(1);s=t
  for n in range(1,121):t=t*(-x*x)/(2*n*(2*l+2*n+1));s=s+t
  # x=3 only: after 120 terms the alternating remainder <= next positive magnitude.
  nxt=t*(-x*x)/(2*121*(2*l+2*121+1));rr=I(-nxt.absup(),nxt.absup(),raw=True)
  vals.append(lead*(s+rr))
 return vals

def legendre(mu,N):
 assert -Q<=mu.lo<=mu.hi<=Q and N>=0
 p=[I(1)];d=[I(0)]
 if N:p.append(mu);d.append(I(1))
 for l in range(1,N):
  pp=((2*l+1)*mu*p[l]-l*p[l-1])/(l+1)
  dd=((2*l+1)*(p[l]+mu*d[l])-l*d[l-1])/(l+1)
  # valid for real mu in [-1,1], via standard Legendre bounds
  p.append(I(max(pp.lo,-Q),min(pp.hi,Q),raw=True))
  bd=(l+1)*(l+2)//2*Q
  d.append(I(max(dd.lo,-bd),min(dd.hi,bd),raw=True))
 return p,d

def translation(R,N):
 a=I(3);fac=[factorial(t) for t in range(4*N+2)];h,hp=hank(R,2*N);ha,_=hank(a,N);j=js(a,N)
 rt=[I(2*n+1).sqrt() for n in range(N+1)]
 T=[];Td=[]
 for n in range(N+1):
  row=[];drow=[]
  for l in range(N+1):
   v=C();vd=C()
   for p in range(abs(n-l),n+l+1,2):
    s=(n+l+p)//2
    w=Fraction(fac[s]**2*fac[2*s-2*l]*fac[2*s-2*n]*fac[2*s-2*p],fac[s-l]**2*fac[s-n]**2*fac[s-p]**2*fac[2*s+1])
    ww=i_pow(p)*I((2*p+1)*w)
    v=v+ww*h[p];vd=vd+ww*hp[p]
   lead=rt[n]*rt[l]*j[n]/ha[l]*i_pow(n-l)*((-1)**(n+l))
   row.append(lead*v);drow.append(lead*vd)
  T.append(row);Td.append(drow)
 return T,Td,j,ha,rt



