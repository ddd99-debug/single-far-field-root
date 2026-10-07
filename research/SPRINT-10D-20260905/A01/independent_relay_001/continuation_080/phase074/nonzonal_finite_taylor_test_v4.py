# Exact outward dyadic arithmetic, standard library only.
# Finite physical dual certificate. Full analytic tails are added explicitly.
import math,json,time
from pathlib import Path
P=2048;S=1<<P;N=32;T=400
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

# C080 dependent fixed-positive non-rigid step, all terms generated from actual base.
# Exact interval trial and conservative full parameter-Cauchy error; no fit.
Q=6;JET=18;LMAX=128;STEP=I.rat(1,10);TAU=I.rat(1,2)
Ps=[[C(1)],[C(0),C(1)]]
for n in range(1,LMAX):Ps.append(pscale(padd([C()]+pscale(Ps[n],2*n+1),pscale(Ps[n-1],-n)),I.rat(1,n+1)))
def pdiff(p):return [p[j]*j for j in range(1,len(p))] or [C()]
def pwI(x,n):
 v=I(1)
 for _ in range(n):v=v*x
 return v
def crabs(z):return z.r.abs()+z.i.abs()
def zeroC(z):return z.r.l==z.r.h==z.i.l==z.i.h==0
def trim(p):
 while len(p)>1 and zeroC(p[-1]):p.pop()
 return p
weight=[C(1),C(0),C(-1)]
weights=[[C(1)]]
for m in range(1,JET+1):weights.append(pmul(weights[-1],weight))
AP={}
for m in range(JET+1):
 for l in range(m,LMAX+1):
  v=Ps[l]
  for j in range(m):v=pdiff(v)
  AP[l,m]=pscale(v,(-1)**m)
def hconstants(M):
 e=expi(6);y=[-e.r/6,-e.r/36-e.i/6]
 for n in range(1,M):y.append(y[-1]*I.rat(2*n+1,6)-y[-2])
 h=[]
 for n in range(M+1):
  term=I(1);su=I(1)
  for j in range(1,301):term=term*I.rat(-36,2*j*(2*n+2*j+1));su=su+term
  nxt=term*I.rat(-36,602*(2*n+603));jn=su.enlarge(nxt.abs())*I.rat(6**n,odddf(2*n+1));h.append(C(jn,y[n]))
 return h
ha=hconstants(LMAX);lam=[C(0,1)-I.rat(1,6)]+[ha[l-1]/ha[l]-I.rat(l+1,6) for l in range(1,LMAX+1)];mult=[cip(-(l+1))/ha[l] for l in range(LMAX+1)]
def rjet(l,c0,c1):
 c=[cc(c0),cc(c1)]
 for n in range(JET-1):
  rhs=12*(n+1)**2*c[n+1]+(n*(n+1)+36-l*(l+1))*c[n]
  if n>=1:rhs=rhs+12*c[n-1]
  if n>=2:rhs=rhs+c[n-2]
  c.append(-rhs.scale(I.rat(1,36*(n+2)*(n+1))))
 return c
RJ=[rjet(l,1,lam[l]) for l in range(LMAX+1)];FJ=[rjet(l,0,1) for l in range(33)]
gco=[cip(l-1).scale(I.rat(2*l+1,36))/ha[l] for l in range(33)]
bzero={(l,0):-cip(l).scale(2*l+1)*ha[l].r for l in range(33)}
def aadd(a,b):
 r={m:list(p) for m,p in a.items()}
 for m,p in b.items():r[m]=trim(padd(r.get(m,[C()]),p))
 return r
def ascale(a,c):return {m:pscale(p,c) for m,p in a.items()}
def amul(a,b):
 r={}
 for m,p in a.items():
  for n,q in b.items():
   pq=pmul(p,q)
   if m==0 or n==0:terms=[(max(m,n),pq)]
   else:terms=[(m+n,pscale(pq,I.rat(1,2))),(abs(m-n),pscale(pmul(pq,weights[min(m,n)]),I.rat(1,2)))]
   for z,v in terms:r[z]=trim(padd(r.get(z,[C()]),v))
 return r
def project(a):
 outm={}
 for m,p in a.items():
  w=pmul(weights[m],p);top=len(p)-1+m
  if top>LMAX:raise ValueError(('degree overflow',m,top))
  for l in range(m,top+1):outm[l,m]=integ(pmul(AP[l,m],w)).scale(I.rat((2*l+1)*math.factorial(l-m),2*math.factorial(l+m)))
 return outm
def radialang(co,j):
 ans={}
 for (l,m),b in co.items():ans[m]=padd(ans.get(m,[C()]),pscale(AP[l,m],b*RJ[l][j]))
 return ans
def baseang(j):return {0:pcomb(Ps[:33],[gco[l]*FJ[l][j] for l in range(33)])}
def derive(side,Hcoef):
 H=pcomb(Ps[:5],[I.rat(v,10) for v in Hcoef]);h={1:H};hp=[{0:[C(1)]}]
 for q in range(1,Q+1):hp.append(amul(hp[-1],h))
 bs=[bzero]
 for q in range(1,Q+1):
  source={}
  for j in range(q):source=aadd(source,amul(hp[q-j],baseang(q) if j==0 else radialang(bs[j],q-j)))
  bs.append(project(ascale(source,-1)))
  print(json.dumps({'side':side,'order':q,'modes':len(bs[-1]),'max_l':max(l for l,m in bs[-1])}),flush=True)
 return bs
bp=derive('plus',[-4,3,-2,0,1]);bm=derive('minus',[4,-1,-4,6,0])
# Uniform complex-shape disk |t|<=1/2, rmin21/4, |exp(ir)|<3.
RB=[];RDB=[];SB={}
for l in range(LMAX+1):
 p=I();dp=I()
 for j in range(l+1):
  term=I.rat(math.factorial(l+j)*4**(j+1),2**j*math.factorial(j)*math.factorial(l-j)*21**(j+1))
  p=p+term;dp=dp+term*(1+I.rat(4*(j+1),21))
 inv=min(I(6).h,I.rat(6**(l+1),odddf(2*l-1)).h)
 RB.append(3*I(inv,inv,True)*p);RDB.append(3*I(inv,inv,True)*dp)
 for m in range(min(Q,l)+1):SB[l,m]=I.rat(math.factorial(l+m),math.factorial(l-m)).sqrt()
def bound(bs):
 K=I(4);KG=I(45)
 for q,co in enumerate(bs):
  for (l,m),b in co.items():
   c=crabs(b)*pwI(TAU,q)*SB[l,m]
   K=K+c*RB[l];KG=KG+c*(RDB[l]*I.rat(7,2)+RB[l]*I(l*(l+1)).sqrt())
 ratio=STEP/TAU;tv=K*pwI(ratio,Q+1)/(1-ratio);tg=KG*pwI(ratio,Q+1)/(1-ratio)
 # All regular-plane modes l>=33 at real r<=123/20. Overbound derivative separately.
 R=I.rat(123,20);l=33;first=(2*l+1)*3*pwI(R,l)/odddf(2*l+1);rat=R/I(2*l+1);plane_tail=first/(1-rat)
 gradfirst=first*(l*(l+1)/2+I.rat(7,10)*(I.rat(20*l,117)+R/I(2*l+3)))
 gradratio=rat*I.rat((l+2)*(l+2),l*l);gradtail=gradfirst/(1-gradratio)
 tv=tv+plane_tail;tg=tg+gradtail
 error=160*(I.rat(20,29)*tg+4*tv)
 return {'K':K.record(),'K_gradient':KG.record(),'whole_trace_error':tv.record(),'whole_gradient_error':tg.record(),'physical_farfield_error':error.record()},error
brp,ep=bound(bp);brm,em=bound(bm)

# Real angular Fourier bounds for the explicit order6 trial's parameter jets.
# This computes the residual, not additional response/correction modes.
cosP=[];sinP=[]
for n in range(LMAX+1):
 cosP.append({n-2*j:C(I.rat(math.comb(n,j),2**n)) for j in range(n+1)})
 if n<=JET:sinP.append({n-2*j:cip(-n).scale(I.rat((-1)**j*math.comb(n,j),2**n)) for j in range(n+1)})
def lmul(a,b):
 c={}
 for j,v in a.items():
  for k,w in b.items():c[j+k]=c.get(j+k,C())+v*w
 return c
def lp(p):
 c={}
 for n,v in enumerate(p):
  if zeroC(v):continue
  for j,w in cosP[n].items():c[j]=c.get(j,C())+v*w
 return c
def angular_bounds(a):
 vb=I();gb=I()
 for m,p in a.items():
  pp=lp(p);z=lmul(pp,sinP[m]);vb=vb+sum((crabs(v) for v in z.values()),I())
  gb=gb+sum((abs(j)*crabs(v) for j,v in z.items()),I())
  if m:gb=gb+m*sum((crabs(v) for v in lmul(pp,sinP[m-1]).values()),I())
 return vb,gb
def ir(rec):return I(int(rec['lo_num']),int(rec['hi_num']),True)
def refined_bound(side,bs,Hco,old):
 H=pcomb(Ps[:5],[I.rat(v,10) for v in Hco]);hp=[{0:[C(1)]}]
 for n in range(1,JET+1):hp.append(amul(hp[-1],{1:H}))
 vb=I();gb=I();rows=[]
 for n in range(Q+1,JET+1):
  rr=amul(hp[n],baseang(n))
  for q in range(1,Q+1):rr=aadd(rr,amul(hp[n-q],radialang(bs[q],n-q)))
  v,g=angular_bounds(rr);vb=vb+pwI(STEP,n)*v;gb=gb+pwI(STEP,n)*g
  rows.append({'order':n,'coefficient_value_bound':v.record(),'coefficient_gradient_bound':g.record()})
  print(json.dumps({'side':side,'residual_jet':n,'weighted_value':(pwI(STEP,n)*v).record()['display_hi'],'weighted_gradient':(pwI(STEP,n)*g).record()['display_hi']}),flush=True)
 ratio=STEP/TAU;tailv=ir(old['K'])*pwI(ratio,JET+1)/(1-ratio);tailg=ir(old['K_gradient'])*pwI(ratio,JET+1)/(1-ratio)
 # Same complete regular-plane n>=33 remainder, with conservative fixed bound.
 # At r<=6.15 both composed value and gradient tails are less1e-15.
 vb=vb+tailv+I.rat(1,10**15);gb=gb+tailg+I.rat(1,10**15)
 err=160*(I.rat(20,29)*gb+4*vb)
 return {'method':'exact order7-18 residual jets with whole angular Laurent bounds; Cauchy tail19+','broad_shape_disk':old,'jet_rows':rows,'tail_value':tailv.record(),'tail_gradient':tailg.record(),'whole_trace_error':vb.record(),'whole_gradient_error':gb.record(),'physical_farfield_error':err.record()},err
brp,ep=refined_bound('plus',bp,[-4,3,-2,0,1],brp)
brm,em=refined_bound('minus',bm,[4,-1,-4,6,0],brm)

def ff(bs):
 a={}
 for q,co in enumerate(bs):
  for (l,m),b in co.items():a[m]=padd(a.get(m,[C()]),pscale(AP[l,m],b*mult[l]*pwI(STEP,q)))
 return a
fp=ff(bp);fm=ff(bm)
terms=[C(1)]
for j in range(1,T+1):terms.append((terms[-1]*C(0,-4)).scale(I.rat(1,j)))
err=I.rat(81*4**401,math.factorial(401));mom=[]
for r in range(2*LMAX+1):
 v=sum((v.scale(I.rat(2,r+j+1)) for j,v in enumerate(terms) if (r+j)%2==0),C());mom.append(C(v.r.enlarge(2*err),v.i.enlarge(2*err)))
def osc(p):return sum((v*mom[n] for n,v in enumerate(p)),C())
def ataninv(q):
 s=I()
 for n in range(160):s=s+I.rat((-1)**n,(2*n+1)*q**(2*n+1))
 return s.enlarge(I.rat(1,321*q**321))
pi=16*ataninv(5)-4*ataninv(239);e4=expi(4);norm2=I()
for m in sorted(set(fp)|set(fm)):
 pp=fp.get(m,[C()]);pm=fm.get(m,[C()]);ab=padd(pmul(pp,[v.conj() for v in pp]),pmul(pm,[v.conj() for v in pm]));cross=pmul(pp,[v.conj() for v in pm])
 norm2=norm2+(2 if m==0 else 1)*pi*(integ(pmul(weights[m],ab)).r-2*(e4*osc(pmul(weights[m],cross))).r)
(out/'NONZONAL_FINITE_V4_PRE_SQRT.json').write_text(json.dumps({'norm2':norm2.record(),'plus':brp,'minus':brm},indent=2),encoding='utf-8')
norm=norm2.sqrt();totalerror=ep+em
rec={'scope':'AUTHOR_RESEARCH fixed t=1/10 nonrigid finite Taylor trial; whole-response error bound, not finite fit','order':Q,'shape_disk_radius':'1/2','step':'1/10','plus':brp,'minus':brm,'trial_norm':norm.record(),'combined_actual_error_upper':totalerror.record(),'actual_norm_enclosure':norm.enlarge(totalerror).record(),'claims':'No descent inferred unless full actual enclosure supports it; no exact endpoint'}
(out/'NONZONAL_FINITE_TAYLOR_TEST_V4.json').write_text(json.dumps(rec,indent=2),encoding='utf-8');print(json.dumps(rec,indent=2))
