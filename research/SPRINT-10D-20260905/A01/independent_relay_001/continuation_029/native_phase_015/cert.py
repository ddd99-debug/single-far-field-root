from fractions import Fraction as F
from pathlib import Path
import json, math, time
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
S=10**180
def ceildiv(a,b):return -((-a)//b)
class I:
 def __init__(self,a,b=None,raw=False):
  if raw:self.lo,self.hi=a,b
  else:
   a=F(a);b=a if b is None else F(b)
   self.lo=(a.numerator*S)//a.denominator;self.hi=ceildiv(b.numerator*S,b.denominator)
 @staticmethod
 def co(x):return x if isinstance(x,I) else I(x)
 def __add__(x,y):
  y=I.co(y);return I(x.lo+y.lo,x.hi+y.hi,True)
 __radd__=__add__
 def __neg__(x):return I(-x.hi,-x.lo,True)
 def __sub__(x,y):return x+-I.co(y)
 def __rsub__(x,y):return I.co(y)+-x
 def __mul__(x,y):
  y=I.co(y);q=[x.lo*y.lo,x.lo*y.hi,x.hi*y.lo,x.hi*y.hi]
  return I(min(q)//S,ceildiv(max(q),S),True)
 __rmul__=__mul__
 def __truediv__(x,y):
  y=I.co(y);assert y.lo*y.hi>0
  q=[F(a*S,b) for a in (x.lo,x.hi) for b in (y.lo,y.hi)]
  lo=min(q);hi=max(q)
  return I(lo.numerator//lo.denominator,ceildiv(hi.numerator,hi.denominator),True)
 def pair(x):return [str(F(x.lo,S)),str(F(x.hi,S))]
def trig(x):
 x=F(x);s=F(0);c=F(0)
 for m in range(61):
  s+=(-1)**m*x**(2*m+1)/math.factorial(2*m+1)
  c+=(-1)**m*x**(2*m)/math.factorial(2*m)
 # Absolute Taylor remainder, real axis: all derivatives bounded by one.
 es=abs(x)**122/math.factorial(122)
 ec=abs(x)**121/math.factorial(121)
 return I(s-es,s+es),I(c-ec,c+ec)
def jy(x,n):
 x=F(x);s,c=trig(x);j=[s/x,s/(x*x)-c/x];y=[-c/x,-c/(x*x)-s/x]
 for l in range(1,n):
  j.append((F(2*l+1)/x)*j[-1]-j[-2]);y.append((F(2*l+1)/x)*y[-1]-y[-2])
 return j,y
def solve():
 a=F(3);r=F(15,4);N=40;ja,ya=jy(a,N);jr,yr=jy(r,N);sr=I(0);si=I(0)
 for l in range(N+1):
  den=ja[l]*ja[l]+ya[l]*ya[l]
  re=-(2*l+1)*ja[l]*(ja[l]*jr[l]+ya[l]*yr[l])/den
  im=-(2*l+1)*ja[l]*(ja[l]*yr[l]-ya[l]*jr[l])/den
  re,im=[(re,im),(-im,re),(-re,-im),(im,-re)][l%4]
  sr+=re;si+=im
 L=N+1;x=a*a/r;df=math.prod(range(1,2*L,2))
 tail=F(3**math.ceil(r))*a/r*x**L/df/(1-x/F(2*L+1))
 assert tail<F(1,10**40)
 sr+=I(-tail,tail);si+=I(-tail,tail)
 re_lo,re_hi=F(9370,10000),F(9371,10000);im_lo,im_hi=F(4885,10000),F(4886,10000)
 assert sr.lo>=re_lo*S and sr.hi<=re_hi*S
 assert si.lo>=im_lo*S and si.hi<=im_hi*S
 lower=re_lo**2+im_lo**2
 assert lower>F(111,100)
 return {'arithmetic':'integer outward intervals on denominator 10^180; all transcendental errors from rational Taylor bounds','a':'3','r':'15/4','mu':'1','N':N,'tail_bound':str(tail),'Re_us_interval':sr.pair(),'Im_us_interval':si.pair(),'readable_Re_interval':[str(re_lo),str(re_hi)],'readable_Im_interval':[str(im_lo),str(im_hi)],'modulus_squared_lower':str(lower),'claims_checked':True}
if __name__=='__main__':
 t=time.time();o=solve();o['seconds']=time.time()-t
 (p/'cert.json').write_bytes(json.dumps(o,indent=2).encode());print(json.dumps(o,indent=2))
