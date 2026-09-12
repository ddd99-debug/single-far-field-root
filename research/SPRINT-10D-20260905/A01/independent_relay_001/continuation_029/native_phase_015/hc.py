from fractions import Fraction as F
from pathlib import Path
import json, math, time
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
S=10**700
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
 for m in range(241):
  s+=(-1)**m*x**(2*m+1)/math.factorial(2*m+1)
  c+=(-1)**m*x**(2*m)/math.factorial(2*m)
 # Absolute Taylor remainder, real axis: all derivatives bounded by one.
 es=abs(x)**482/math.factorial(482)
 ec=abs(x)**481/math.factorial(481)
 return I(s-es,s+es),I(c-ec,c+ec)
def jy(x,n):
 x=F(x);s,c=trig(x);j=[s/x,s/(x*x)-c/x];y=[-c/x,-c/(x*x)-s/x]
 for l in range(1,n):
  j.append((F(2*l+1)/x)*j[-1]-j[-2]);y.append((F(2*l+1)/x)*y[-1]-y[-2])
 return j,y

def calc(mu):
 a=F(3);r=F(6);N=100;ja,ya=jy(a,N);jr,yr=jy(r,N)
 P=[I(1),I(mu)];Pd=[I(0),I(1)]
 for l in range(1,N):
  P.append(((2*l+1)*mu*P[-1]-l*P[-2])/(l+1))
  Pd.append(((2*l+1)*(P[-2]+mu*Pd[-1])-l*Pd[-2])/(l+1))
 sr=I(0);si=I(0);sm=I(0);sn=I(0)
 for l in range(N+1):
  den=ja[l]*ja[l]+ya[l]*ya[l]
  re=-(2*l+1)*ja[l]*(ja[l]*jr[l]+ya[l]*yr[l])/den
  im=-(2*l+1)*ja[l]*(ja[l]*yr[l]-ya[l]*jr[l])/den
  re,im=[(re,im),(-im,re),(-re,-im),(im,-re)][l%4]
  sr+=re*P[l];si+=im*P[l];sm+=re*Pd[l];sn+=im*Pd[l]
 L=N+1;x=8*a*a/r;df=math.prod(range(1,2*L,2))
 tail=F(3**6)*a/r*x**L/df/(1-x/F(2*L+1))
 assert tail<F(1,10**75)
 t=I(-tail,tail);s,c=trig(r*mu)
 return c+sr+t,s+si+t,-r*s+sm+t,r*c+sn+t,tail
def solve():
 x=F(3,2);y=F(2);xr,xi,xpr,xpi,t=calc(x);yr,yi,ypr,ypi,t2=calc(y)
 Jx=xr*xpi-xi*xpr;Jy=yr*ypi-yi*ypr;K=(xr*yi-xi*yr)/(y-x);det=Jx*Jy-K*K
 assert Jx.lo>43*S and Jx.hi<44*S
 assert Jy.lo>58*S and Jy.hi<60*S
 assert det.hi<-505*S and det.lo>-506*S
 def small(q):return [str(F(q.lo//(10**690),10**10)),str(F(ceildiv(q.hi,10**690),10**10))]
 return {'arithmetic':'outward integer intervals, grid10^-700','a':'3','r':'6','x':'3/2','y':'2','N':100,'tail_value_and_derivative':str(t),'Jx':small(Jx),'Jy':small(Jy),'Kxy':small(K),'det':small(det),'claims_checked':True,'scope':'actual angular analytic continuation, x and y outside physical interval; obstruction to a global half-plane Hermite-Biehler hypothesis, not current negativity on physical points'}
if __name__=='__main__':
 t=time.time();o=solve();o['seconds']=time.time()-t
 (p/'hc.json').write_bytes(json.dumps(o,indent=2).encode());print(json.dumps(o,indent=2))
