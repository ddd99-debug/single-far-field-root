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

N=48;Ps=[[C(1)],[C(0),C(1)]]
for n in range(1,N):Ps.append(pscale(padd([C()]+pscale(Ps[n],2*n+1),pscale(Ps[n-1],-n)),I.rat(1,n+1)))
def pdiff(p):return [p[j]*j for j in range(1,len(p))] or [C()]
ha=hconstants(N);mult=[cip(-(n+1))/ha[n] for n in range(N+1)]
lam=[C(0,1)-I.rat(1,6)]+[ha[n-1]/ha[n]-I.rat(n+1,6) for n in range(1,N+1)]
f=pcomb(Ps[:33],[C(0,2*n+1)*ha[n].r/ha[n] for n in range(33)])
g=pcomb(Ps[:33],[cip(n-1).scale(I.rat(2*n+1,36))/ha[n] for n in range(33)])
Hps=[I.rat(-4,10),I.rat(3,10),I.rat(-2,10),I(0),I.rat(1,10)]
Hms=[I.rat(4,10),I.rat(-1,10),I.rat(-4,10),I.rat(6,10),I(0)]
Hp=pcomb(Ps[:5],Hps);Hm=pcomb(Ps[:5],Hms);weight=[C(1),C(0),C(-1)]
terms=[C(1)]
for m in range(1,T+1):terms.append((terms[-1]*C(0,-4)).scale(I.rat(1,m)))
err=I.rat(81*4**101,math.factorial(101));mom=[]
for r in range(2*N+1):
 v=sum((tm.scale(I.rat(2,r+m+1)) for m,tm in enumerate(terms) if (r+m)%2==0),C());mom.append(C(v.r.enlarge(2*err),v.i.enlarge(2*err)))
def osc(p,conj=False):return sum((v*(mom[n].conj() if conj else mom[n]) for n,v in enumerate(p)),C())
def ataninv(q):
 s=I()
 for n in range(160):s=s+I.rat((-1)**n,(2*n+1)*q**(2*n+1))
 return s.enlarge(I.rat(1,321*q**321))
pi=16*ataninv(5)-4*ataninv(239);e4=expi(4)
def wz(H):
 hg=pmul(H,g);b=[C()]+[integ(pmul(weight,pmul(pdiff(Ps[n]),hg))).scale(I.rat(2*n+1,2*n*(n+1))) for n in range(1,38)]
 W=[C()];Rad=[C()]
 for n in range(1,38):
  W=padd(W,pscale(pdiff(Ps[n]),-mult[n]*b[n]));Rad=padd(Rad,pscale(pdiff(Ps[n]),-lam[n]*b[n]))
 zboundary=pmul(weight,padd(pscale(pmul(H,Rad),-1),pscale(pmul(pmul(H,H),g),I.rat(1,6))))
 zcoef=[integ(pmul(Ps[n],zboundary)).scale(I.rat(2*n+1,2))*mult[n] for n in range(43)]
 return W,pcomb(Ps[:43],zcoef)
Wp,Zp=wz(Hp);Wm,Zm=wz(Hm)
wabs=padd(pmul(Wp,[v.conj() for v in Wp]),pmul(Wm,[v.conj() for v in Wm]));wcross=pmul(Wp,[v.conj() for v in Wm])
first=2*pi*(integ(pmul(weight,wabs)).r-2*(e4*osc(pmul(weight,wcross))).r)
fc=[v.conj() for v in f];p=pmul(fc,Zp);m=pmul(fc,Zm)
second=4*pi*(integ(padd(p,m))-e4*osc(p)-e4.conj()*osc(m,True)).r
curv=(first+second).enlarge(I.rat(1,10**10))
rec={'scope':'Full physical second normal variation for specified rational real m1 wall direction, with analytic infinite-g tail error less than1e-10 supplied in proof','Hplus_P_coeffs':['-4/10','3/10','-2/10','0','1/10'],'Hminus_P_coeffs':['4/10','-1/10','-4/10','6/10','0'],'first_positive_term':first.record(),'second_pairing_term':second.record(),'curvature_full':curv.record(),'checks':{'curvature_lt_minus30':curv.h<-30*S,'curvature_gt_minus40':curv.l>-40*S}}
(out/'NONZONAL_SHAPE_HESSIAN_CERTIFICATE.json').write_text(json.dumps(rec,indent=2),encoding='utf-8');print(json.dumps(rec,indent=2))
if not all(rec['checks'].values()):raise SystemExit(2)
