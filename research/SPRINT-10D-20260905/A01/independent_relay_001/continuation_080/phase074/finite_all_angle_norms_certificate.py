# Exact outward dyadic arithmetic, standard library only.
# Finite physical dual certificate. Full analytic tails are added explicitly.
import math,json,time
from pathlib import Path
P=256;S=1<<P;N=32;T=100
out=Path(__file__).resolve().parent
class I:
 def __init__(self,l=0,h=None,raw=False):
  if raw:self.l=l;self.h=l if h is None else h
  else:self.l=int(l)*S;self.h=self.l if h is None else int(h)*S
 @staticmethod
 def rat(a,b=1):return I((a*S)//b,-((-a*S)//b),True)
 def __add__(self,o):
  o=ii(o);return I(self.l+o.l,self.h+o.h,True)
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l,True)
 def __sub__(self,o):return self+-ii(o)
 def __rsub__(self,o):return ii(o)+-self
 def __mul__(self,o):
  o=ii(o);v=[self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h]
  return I(min(v)//S,-((-max(v))//S),True)
 __rmul__=__mul__
 def __truediv__(self,o):
  o=ii(o)
  if o.l<=0<=o.h:raise ZeroDivisionError('interval denominator')
  pairs=[(a*S,b) for a in [self.l,self.h] for b in [o.l,o.h]]
  lo=min(a//b for a,b in pairs);hi=max(-((-a)//b) for a,b in pairs)
  return I(lo,hi,True)
 def abs(self):return I(0 if self.l<=0<=self.h else min(abs(self.l),abs(self.h)),max(abs(self.l),abs(self.h)),True)
 def sq(self):
  if self.l<=0<=self.h:return I(0,-((-max(self.l*self.l,self.h*self.h))//S),True)
  return self*self
 def enlarge(self,r):
  r=ii(r).abs().h;return I(self.l-r,self.h+r,True)
 def sqrt(self):
  if self.l<0:raise ValueError('negative sqrt')
  lo=math.isqrt(self.l*S);hi=math.isqrt(self.h*S)
  if hi*hi<self.h*S:hi+=1
  return I(lo,hi,True)
 def record(self):return {'lo_num':str(self.l),'hi_num':str(self.h),'denominator_power_two':P,'display_lo':self.l/S,'display_hi':self.h/S}
def ii(a):return a if isinstance(a,I) else I(a)
class C:
 def __init__(self,r=0,i=0):self.r=ii(r);self.i=ii(i)
 def __add__(self,o):o=cc(o);return C(self.r+o.r,self.i+o.i)
 __radd__=__add__
 def __neg__(self):return C(-self.r,-self.i)
 def __sub__(self,o):return self+-cc(o)
 def __rsub__(self,o):return cc(o)+-self
 def __mul__(self,o):o=cc(o);return C(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
 __rmul__=__mul__
 def __truediv__(self,o):o=cc(o);d=o.r.sq()+o.i.sq();return C((self.r*o.r+self.i*o.i)/d,(self.i*o.r-self.r*o.i)/d)
 def conj(self):return C(self.r,-self.i)
 def scale(self,q):return C(self.r*q,self.i*q)
def cc(a):return a if isinstance(a,C) else C(a)
def cip(n):return [C(1),C(0,1),C(-1),C(0,-1)][n%4]
def padd(a,b):
 r=[C() for _ in range(max(len(a),len(b)))]
 for n,v in enumerate(a):r[n]=r[n]+v
 for n,v in enumerate(b):r[n]=r[n]+v
 return r
def pscale(a,c):return [v*c for v in a]
def pmul(a,b):
 r=[C() for _ in range(len(a)+len(b)-1)]
 for n,v in enumerate(a):
  for m,w in enumerate(b):r[n+m]=r[n+m]+v*w
 return r
def integ(a):return sum((v.scale(I.rat(2,n+1)) for n,v in enumerate(a) if n%2==0),C())
def pcomb(Ps,co):
 r=[C() for _ in range(len(Ps))]
 for p,c in zip(Ps,co):r=padd(r,pscale(p,c))
 return r
def expi(q):
 s=C(1);term=C(1)
 for m in range(1,T+1):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # absolute Taylor remainder <= 3^ceil(|q|)*|q|^(T+1)/(T+1)!
 tail=I.rat(3**abs(q)*abs(q)**(T+1),math.factorial(T+1))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def odddf(n):
 r=1
 for q in range(1,n+1,2):r*=q
 return r
def hconstants(M):
 e=expi(6);y=[-e.r/6,-e.r/36-e.i/6]
 for n in range(1,M):y.append(y[-1]*I.rat(2*n+1,6)-y[-2])
 h=[]
 for n in range(M+1):
  term=I(1);su=I(1)
  for m in range(1,101):term=term*I.rat(-36,2*m*(2*n+2*m+1));su=su+term
  nxt=term*I.rat(-36,202*(2*n+203))
  j=su.enlarge(nxt.abs())*I.rat(6**n,odddf(2*n+1));h.append(C(j,y[n]))
 return h
def radial_power(beta):
 # r(mu)=6+sum beta_j binom8j ((1+mu)/2)^j((1-mu)/2)^(8-j)
 pw=[I(6)]+[I() for _ in range(8)]
 for j,b in enumerate(beta):
  for u in range(j+1):
   for v in range(8-j+1):pw[u+v]=pw[u+v]+b*I.rat(math.comb(8,j)*math.comb(j,u)*math.comb(8-j,v)*(-1)**v,256)
 return pw

from fractions import Fraction
N=72
Ps=[[C(1)],[C(0),C(1)]]
for n in range(1,N):Ps.append(pscale(padd([C()]+pscale(Ps[n],2*n+1),pscale(Ps[n-1],-n)),I.rat(1,n+1)))
def dec(v):
 q=Fraction(str(v));return I.rat(q.numerator,q.denominator)
ha=hconstants(N)
terms=[C(1)]
for m in range(1,T+1):terms.append((terms[-1]*C(0,-4)).scale(I.rat(1,m)))
etail=I.rat(81*4**101,math.factorial(101));mom=[]
for r in range(2*N+1):
 v=sum((tm.scale(I.rat(2,r+m+1)) for m,tm in enumerate(terms) if (r+m)%2==0),C())
 mom.append(C(v.r.enlarge(2*etail),v.i.enlarge(2*etail)))
def osc(poly):return sum((v*mom[n] for n,v in enumerate(poly)),C())
def ataninv(q):
 r=I(0)
 for n in range(160):r=r+I.rat((-1)**n,(2*n+1)*q**(2*n+1))
 return r.enlarge(I.rat(1,321*q**321))
pi=16*ataninv(5)-4*ataninv(239);e4=expi(4)
def normpair(fp,fm):
 a=integ(pmul(fp,[v.conj() for v in fp])).r+integ(pmul(fm,[v.conj() for v in fm])).r
 cross=(e4*osc(pmul(fp,[v.conj() for v in fm]))).r
 return (2*pi*(a-2*cross)).sqrt()
def trialpoly(data):
 co=[C(dec(z[0]),dec(z[1]))*cip(-(n+1))/ha[n] for n,z in enumerate(data['coeffs'])]
 return pcomb(Ps,co)
s1=json.loads((out/'FINITE_BERNSTEIN_RESPONSE_FIXED_GEOMETRY.json').read_text(encoding='utf-8'))['rows'][0]
s2=json.loads((out/'UPDATED_FINITE_RESPONSE.json').read_text(encoding='utf-8'))['rows'][1]
f1p=trialpoly(s1['plus']);f1m=trialpoly(s1['minus']);f2p=trialpoly(s2['plus']);f2m=trialpoly(s2['minus'])
n1=normpair(f1p,f1m);n2=normpair(f2p,f2m)
# Exact initial physical derivative at the stored finite first displacement.
fco=[C(0,2*n+1)*ha[n].r/ha[n] for n in range(33)]
gco=[cip(n-1).scale(I.rat(2*n+1,36))/ha[n] for n in range(33)]
f0=pcomb(Ps[:33],fco);g=pcomb(Ps[:33],gco)
def linear_poly(control):
 rp=radial_power([dec(v) for v in control]);rp[0]=rp[0]-6
 prod=pmul([C(v) for v in rp],g)
 b=[(-integ(pmul(Ps[n],prod))).scale(I.rat(2*n+1,2)) for n in range(41)]
 co=[v*cip(-(n+1))/ha[n] for n,v in enumerate(b)]
 return padd(f0,pcomb(Ps[:41],co))
lp=linear_poly(s1['plus_control']);lm=linear_poly(s1['minus_control'])
linorm=normpair(lp,lm);remainder=normpair(padd(f1p,pscale(lp,-1)),padd(f1m,pscale(lm,-1)))
rec={'scope':'Exact decimal-rational finite outgoing fields and all-angle translated norm integrals; actual response error supplied separately by whole-wall certificate','step1_trial_norm':n1.record(),'step2_trial_norm':n2.record(),'step1_linear_norm_truncated_g':linorm.record(),'step1_trial_remainder_norm_truncated_g':remainder.record(),'checks':{'step1_between_15_327_and_15_329':n1.l>I.rat(15327,1000).h and n1.h<I.rat(15329,1000).l,'step2_between_15_153_and_15_155':n2.l>I.rat(15153,1000).h and n2.h<I.rat(15155,1000).l,'remainder_between_0215_and_0217':remainder.l>I.rat(215,1000).h and remainder.h<I.rat(217,1000).l}}
(out/'FINITE_ALL_ANGLE_NORMS_CERTIFICATE.json').write_text(json.dumps(rec,indent=2),encoding='utf-8');print(json.dumps(rec,indent=2))
if not all(rec['checks'].values()):raise SystemExit(2)
