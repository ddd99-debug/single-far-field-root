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
Ps=[[C(1)],[C(0),C(1)]]
for n in range(1,N):Ps.append(pscale(padd([C()]+pscale(Ps[n],2*n+1),pscale(Ps[n-1],-n)),I.rat(1,n+1)))
e6=expi(6);ys=[-e6.r/6,-e6.r/36-e6.i/6]
for n in range(1,N):ys.append(ys[-1]*I.rat(2*n+1,6)-ys[-2])
js=[]
for n in range(N+1):
 term=I(1);summ=I(1)
 for m in range(1,T+1):term=term*I.rat(-36,2*m*(2*n+2*m+1));summ=summ+term
 nextterm=term*I.rat(-36,2*(T+1)*(2*n+2*(T+1)+1))
 js.append(summ.enlarge(nextterm.abs())*I.rat(6**n,odddf(2*n+1)))
hs=[C(j,y) for j,y in zip(js,ys)]
fco=[C(0,2*n+1)*js[n]/hs[n] for n in range(N+1)]
gco=[cip(n-1).scale(I.rat(2*n+1,36))/hs[n] for n in range(N+1)]
mult=[cip(-(n+1))/hs[n] for n in range(N+1)]
f=pcomb(Ps,fco);g=pcomb(Ps,gco)
# Integral moments of exp(-4 i x), full infinite exponential enclosed.
terms=[C(1)]
for m in range(1,T+1):terms.append((terms[-1]*C(0,-4)).scale(I.rat(1,m)))
exp_tail=I.rat(81*4**(T+1),math.factorial(T+1))
mom=[]
for r in range(2*N+3):
 v=sum((tm.scale(I.rat(2,r+m+1)) for m,tm in enumerate(terms) if (r+m)%2==0),C())
 mom.append(C(v.r.enlarge(2*exp_tail),v.i.enlarge(2*exp_tail)))
def osc(poly,conjugate=False):return sum((v*(mom[n].conj() if conjugate else mom[n]) for n,v in enumerate(poly)),C())
e4=expi(4)
Dp=[];Dm=[]
for n in range(N+1):
 pol=pmul(Ps[n],f);base=integ(pol)
 Dp.append((base-e4.conj()*osc(pol,True)).scale(I.rat(2*n+1,2)))
 Dm.append((e4*osc(pol)-base).scale(I.rat(2*n+1,2)))
kp=pcomb(Ps,[m*d.conj() for m,d in zip(mult,Dp)])
km=pcomb(Ps,[m*d.conj() for m,d in zip(mult,Dm)])
qp=[-v.r for v in pmul(g,kp)];qm=[v.r for v in pmul(g,km)]
# Machin pi; arctan alternating remainders.
def ataninv(q):
 r=I(0)
 for n in range(160):r=r+I.rat((-1)**n,(2*n+1)*q**(2*n+1))
 return r.enlarge(I.rat(1,321*q**321))
pi=16*ataninv(5)-4*ataninv(239)
fabs=pmul(f,[v.conj() for v in f])
D2=4*pi*(integ(fabs).r-(e4*osc(fabs)).r)
Isigned=2*pi*(integ([C(v) for v in qp]).r+integ([C(v) for v in qm]).r)
# Bernstein transform of real polynomial from x in[-1,1] to t in[0,1].
def bern(poly):
 d=len(poly)-1;power=[]
 for j in range(d+1):power.append(sum((poly[k]*math.comb(k,j)*((-1)**(k-j))*2**j for k in range(j,d+1)),I()))
 return [sum((power[j]*I.rat(math.comb(i,j),math.comb(d,j)) for j in range(i+1)),I()) for i in range(d+1)]
def split(b):
 l=[b[0]];r=[b[-1]];v=b
 while len(v)>1:
  v=[(v[i]+v[i+1])*I.rat(1,2) for i in range(len(v)-1)];l.append(v[0]);r.append(v[-1])
 return l,list(reversed(r))
def absint(poly):
 stack=[(bern(poly),I(2),0)];total=I();nodes=0;maxdepth=0
 while stack:
  b,length,depth=stack.pop();nodes+=1;maxdepth=max(maxdepth,depth)
  integ_b=sum(b,I())*length/I(len(b))
  if all(v.l>=0 for v in b):total=total+integ_b
  elif all(v.h<=0 for v in b):total=total-integ_b
  else:
   upper=(sum((v.abs() for v in b),I())*length/I(len(b))).h
   lower=integ_b.abs().l
   if depth>=22 or upper-lower<=S//(1<<25):total=total+I(lower,upper,True)
   else:
    l,r=split(b);stack.append((l,length/2,depth+1));stack.append((r,length/2,depth+1))
 return total,dict(nodes=nodes,maxdepth=maxdepth)
bp,statp=absint(qp);bm,statm=absint(qm);B=2*pi*(bp+bm)
# Full omitted-mode majorants. n starts at33.
n=N+1
Gfirst=I.rat((2*n+1)*6**(n-1),odddf(2*n-1));Gratio=I.rat(6*(2*n+3),(2*n+1)**2);Gtail=Gfirst/(1-Gratio)
Ffirst=I.rat(3*6**(2*n+1),odddf(2*n-1)**2);Fratio=I.rat(36,(2*n+1)**2);Ftail=Ffirst/(1-Fratio)
Fbound=I((N+1)**2)+Ftail;Gbound=I.rat((N+1)**2,6)+Gtail
Ktail=2*Fbound*36*Gtail
Kbound=2*Fbound*6*(N+1)**2+Ktail
Klowerror=2*Ftail*6*(N+1)**2
qerror=Gtail*Kbound+Gbound*(Ktail+Klowerror)
D2error=16*pi*Ftail*(2*Fbound+Ftail)
Berror=8*pi*qerror
D2full=D2.enlarge(D2error);Bfull=B.enlarge(Berror);Ifull=Isigned.enlarge(Berror)
curvature=8*pi*(e4*osc(pmul(fabs,[C(1),C(0),C(-1)]))).r
curvature_full=curvature.enlarge(D2error)
checks={'curvature_gt_8':curvature_full.l>8*S,'curvature_lt_9':curvature_full.h<9*S,'D2_gt_262':D2full.l>262*S,'D2_lt_263':D2full.h<263*S,'B_lt_154':Bfull.h<154*S,'I_gt_37':Ifull.l>37*S,'I_lt_39':Ifull.h<39*S,'qerror_lt_1e-7':qerror.h<S//10**7,'Ftail_lt_1e-30':Ftail.h<S//10**30}
rec={'scope':'Outward integer dyadic finite arithmetic plus explicit full-mode majorants; no acoustic discretization premise','P':P,'N':N,'Taylor_terms':T,'curvature_full':curvature_full.record(),'D2_full':D2full.record(),'B_full':Bfull.record(),'I_full':Ifull.record(),'Gtail':Gtail.record(),'Ftail':Ftail.record(),'qerror':qerror.record(),'D2error':D2error.record(),'Berror':Berror.record(),'bernstein':{'plus':statp,'minus':statm},'checks':checks,'all_checks':all(checks.values())}
(out/'SPHERE_REAL_DUAL_AND_CURVATURE_CERTIFICATE.json').write_text(json.dumps(rec,indent=2),encoding='utf-8')
print(json.dumps(rec,indent=2))
if not rec['all_checks']:raise SystemExit(2)
