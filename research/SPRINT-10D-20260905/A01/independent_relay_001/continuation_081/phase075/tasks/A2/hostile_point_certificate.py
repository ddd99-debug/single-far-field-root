"""Exact outward dyadic certificate of a rejected outgoing trial wall defect.
The finite decimals in DIRECT_M40_Q96_A8.json are defined as exact rationals.
This is a trial countertest, never an original physical counterpair.
"""
import json,math,cmath
from fractions import Fraction as F
from pathlib import Path
OUT=Path(__file__).resolve().parent
P=256;S=1<<P
def ceildiv(a,b):return -((-a)//b)
class I:
 def __init__(self,v=0,h=None):
  if h is not None:self.l,self.h=int(v),int(h)
  else:
   q=F(v);self.l=(q.numerator*S)//q.denominator;self.h=ceildiv(q.numerator*S,q.denominator)
 def __add__(self,o):o=ii(o);return I(self.l+o.l,self.h+o.h)
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l)
 def __sub__(self,o):return self+-ii(o)
 def __rsub__(self,o):return ii(o)+-self
 def __mul__(self,o):
  o=ii(o);v=[self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h];return I(min(v)//S,ceildiv(max(v),S))
 __rmul__=__mul__
 def __truediv__(self,o):
  o=ii(o)
  if o.l<=0<=o.h:raise ZeroDivisionError()
  vals=[F(a*S,b) for a in [self.l,self.h] for b in [o.l,o.h]];lo=min(vals);hi=max(vals)
  return I(lo.numerator//lo.denominator,ceildiv(hi.numerator,hi.denominator))
 def sq(self):
  low=0 if self.l<=0<=self.h else min(self.l*self.l,self.h*self.h)
  return I(low//S,ceildiv(max(self.l*self.l,self.h*self.h),S))
 def sqrt(self):
  if self.l<0:raise ValueError('sqrt')
  a=math.isqrt(self.l*S);b=math.isqrt(self.h*S)
  return I(a,b+(b*b<self.h*S))
 def record(self):return dict(lo_num=str(self.l),hi_num=str(self.h),denominator_power_two=P,lo_display=self.l/S,hi_display=self.h/S)
def ii(x):return x if isinstance(x,I) else I(x)
class C:
 def __init__(self,r=0,i=0):self.r,self.i=ii(r),ii(i)
 def __add__(self,o):o=cc(o);return C(self.r+o.r,self.i+o.i)
 __radd__=__add__
 def __neg__(self):return C(-self.r,-self.i)
 def __sub__(self,o):return self+-cc(o)
 def __mul__(self,o):o=cc(o);return C(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
 __rmul__=__mul__
 def __truediv__(self,o):
  o=cc(o);d=o.r.sq()+o.i.sq();return C((self.r*o.r+self.i*o.i)/d,(self.i*o.r-self.r*o.i)/d)
def cc(x):return x if isinstance(x,C) else C(x)
def ip(n):return [C(1),C(0,1),C(-1),C(0,-1)][n%4]
def expi(q):
 q=F(q);z=C(1);s=z
 for n in range(1,241):z=z*C(0,I(q))/n;s=s+z
 # |q|<10 in this computation; exp(10)<3^10. Exact Taylor remainder.
 if abs(q)>=10:raise ValueError('exponential domain')
 tail=I(F(3**10*10**241,math.factorial(241)));return C(I(s.r.l-tail.h,s.r.h+tail.h),I(s.i.l-tail.h,s.i.h+tail.h))
def hp(n,r):
 r=F(r);return sum((ip(j-n-1)*I(F(math.factorial(n+j),2**j*math.factorial(j)*math.factorial(n-j))*r**(-j-1)) for j in range(n+1)),C())
def leg(x,N):
 p=[F(1),x]
 for l in range(1,N):p.append(((2*l+1)*x*p[-1]-l*p[-2])/(l+1))
 return p[:N+1]
def assoc_exact(x,l,m):
 if m%2:raise ValueError('even azimuth only')
 p=F(math.prod(range(1,2*m,2)))*(1-x*x)**(m//2)
 if l==m:return I(p)*I(F(math.factorial(l-m),math.factorial(l+m))).sqrt()
 pm=p;p=(2*m+1)*x*p
 for j in range(m+1,l):pm,p=p,((2*j+1)*x*p-(j+m)*pm)/(j-m+1)
 return I(p)*I(F(math.factorial(l-m),math.factorial(l+m))).sqrt()
raw=json.loads((OUT/'DIRECT_M40_Q96_A8.json').read_text(),parse_float=str)
row=next(r for r in raw['rows'] if F(r['t'])==2);co=row['sides'][1]['coefficients'];index=raw['index'];beta=raw['beta_exact_strings'][1];dirs=raw['direction_hundredths'][1]
def radius(x,s):
 z=(x+1)/2;r=6+sum(F(b)*math.comb(8,j)*z**j*(1-z)**(8-j) for j,b in enumerate(beta))
 return r+2*(1-x*x)*sum(F(d,100)*p for d,p in zip(dirs,leg(x,4)))*s
def evaluate(x,s):
 r=radius(x,s);phase=expi(r-6);v=expi(r*x);den=[hp(l,F(6)) for l in range(41)];num=[hp(l,r) for l in range(41)]
 for (a,l),(cr,ci) in zip(index,co):v=v+C(I(cr),I(ci))*assoc_exact(x,l,2*a)*phase*num[l]/den[l]*(s**a)
 return r,v,(v.r.sq()+v.i.sq()).sqrt()
# These fixed rational points are selected for a hostile test, not searched to certify a whole norm.
tests=[]
for x in [F(-7,16),F(-5,12),F(-3,8),F(-11,24),F(-1,2)]:
 for ss in [1,-1]:
  r,v,n=evaluate(x,ss);tests.append({'mu':str(x),'cos_2phi':ss,'radius':str(r),'real':v.r.record(),'imag':v.i.record(),'abs_trace':n.record(),'abs_trace_gt_one':n.l>S})
target=next(t for t in tests if t['mu']=='-3/8' and t['cos_2phi']==1)
target_check=int(target['abs_trace']['lo_num'])>450*S and int(target['abs_trace']['hi_num'])<460*S
rec={'scope':'EXACT isolated wall-point lower bound for the frozen rejected outgoing trial, not the unknown actual total field','source':'DIRECT_M40_Q96_A8.json','side':'minus','t':'2','precision':P,'tests':tests,'some_trace_gt_one':any(t['abs_trace_gt_one'] for t in tests),'target_trace_between_450_and_460':target_check}
(OUT/'HOSTILE_POINT_CERTIFICATE.json').write_text(json.dumps(rec,indent=2));print(json.dumps(rec,indent=2))
