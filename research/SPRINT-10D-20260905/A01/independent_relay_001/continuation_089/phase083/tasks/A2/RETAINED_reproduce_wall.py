# Exact outward dyadic arithmetic, standard library only.
# Finite physical dual certificate. Full analytic tails are added explicitly.
import math,json,time
from pathlib import Path
P=512;S=1<<P;N=32;T=100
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

# Standalone whole-boundary verification of exact decimal-rational trial fields.
from fractions import Fraction
NJ=20;CELLS=512;RHO=I.rat(1,64)
import sys
CASE=int(sys.argv[1])
source=json.loads((out/'RETAINED_FROZEN_ENDPOINTS.json').read_text(encoding='utf-8'))[CASE]
def dec(v):
 f=Fraction(str(v));return I.rat(f.numerator,f.denominator)
def crabs(c):return c.r.abs()+c.i.abs()
def jzero():return [C() for _ in range(NJ+1)]
def jc(c):r=jzero();r[0]=cc(c);return r
def ja(a,b):return [x+y for x,y in zip(a,b)]
def js(a,c):return [x*c for x in a]
def jm(a,b):return [sum((a[j]*b[n-j] for j in range(n+1)),C()) for n in range(NJ+1)]
def ji(a):
 b=jzero();b[0]=C(1)/a[0]
 for n in range(1,NJ+1):b[n]=-sum((a[j]*b[n-j] for j in range(1,n+1)),C())/a[0]
 return b
def exp_ireal(q):
 term=C(1);s=C(1)
 for m in range(1,121):term=(term*C(0,q)).scale(I.rat(1,m));s=s+term
 # |q|<10 at every real center; absolute tail <=3^10*10^121/121!
 tail=I.rat(3**10*10**121,math.factorial(121))
 return C(s.r.enlarge(tail),s.i.enlarge(tail))
def je(a):
 if a[0].r.l!=0 or a[0].r.h!=0:raise ValueError('exponent constant is not pure imaginary')
 b=jzero();b[0]=exp_ireal(a[0].i)
 for n in range(1,NJ+1):b[n]=sum((a[j]*j*b[n-j] for j in range(1,n+1)),C()).scale(I.rat(1,n))
 return b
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
def radial_jet(pw,x0):
 return [C(sum((pw[m]*math.comb(m,j)*power(x0,m-j) for m in range(j,9)),I())) if j<=8 else C() for j in range(NJ+1)]
def power(a,n):
 r=I(1)
 for _ in range(n):r=r*a
 return r
def cauchy_bound(co,h):
 # Every radius graph in beta box[-.2,1.8] has |r(z)|>28/5 on the rho tube.
 # |exp(ir)|,|exp(ir z)|<2 and |P_n(z)|<=(5/4)^n there.
 K=I(2)
 for n,cn in enumerate(co):
  pol=I()
  for m in range(n+1):pol=pol+I.rat(math.factorial(n+m)*5**(m+1),2**m*math.factorial(m)*math.factorial(n-m)*28**(m+1))
  invb=min(I(6).h,I.rat(6**(n+1),odddf(2*n-1)).h)
  K=K+2*crabs(cn)*I(invb,invb,True)*I.rat(5**n,4**n)*pol
 return K
records=[]
for side in ['plus','minus']:
 row=source;beta=[dec(v) for v in row[side+'_control']];co=[C(dec(z[0]),dec(z[1])) for z in row[side]['coeffs']];M=len(co)-1;hc=hconstants(M);pw=radial_power(beta)
 K=cauchy_bound(co,hc);ratio=I.rat(64,CELLS)
 rem=K*power(ratio,NJ+1)/(1-ratio)
 # Sum_(m>NJ) m ratio^(m-1) =ratio^NJ[(NJ+1)-NJ ratio]/(1-ratio)^2
 drem=K*64*power(ratio,NJ)*((NJ+1)-NJ*ratio)/(1-ratio).sq()
 maxv=0;maxd=0;largest_cell=None;q2sum=I();g2sum=I()
 for cell in range(CELLS):
  x0=I.rat(2*cell+1-CELLS,CELLS);xj=jc(x0);xj[1]=C(1)
  rj=radial_jet(pw,x0);invr=ji(rj);eir=je(js(rj,C(0,1)))
  p=je(js(jm(rj,xj),C(0,1)))
  R0=js(jm(eir,invr),C(0,-1)/hc[0]);R1=js(jm(eir,ja(invr,js(jm(invr,invr),C(0,1)))),-C(1)/hc[1])
  P0=jc(1);P1=xj
  val=ja(p,ja(js(R0,co[0]),js(jm(R1,P1),co[1])))
  for n in range(1,M):
   R2=ja(js(jm(invr,R1),(2*n+1)*hc[n]/hc[n+1]),js(R0,-hc[n-1]/hc[n+1]))
   P2=js(ja(js(jm(xj,P1),2*n+1),js(P0,-n)),I.rat(1,n+1))
   val=ja(val,js(jm(R2,P2),co[n+1]));R0,R1=R1,R2;P0,P1=P1,P2
  delta=I.rat(1,CELLS)
  vb=sum((crabs(v)*power(delta,j) for j,v in enumerate(val)),I())+rem
  db=sum((crabs(val[j])*j*power(delta,j-1) for j in range(1,NJ+1)),I())+drem
  q2sum=q2sum+I.rat(256*22,7)*2*delta*vb.sq()
  g2sum=g2sum+I.rat(2*22,7)*2*delta*(1-x0.sq()-delta.sq()/3)*db.sq()
  if vb.h>maxv:maxv=vb.h;largest_cell=cell
  maxd=max(maxd,db.h)
 records.append({'side':side,'M':M,'K':K.record(),'tail_value':rem.record(),'tail_derivative':drem.record(),'sup_value_upper':I(0,maxv,True).record(),'sup_dmu_upper':I(0,maxd,True).record(),'largest_cell':largest_cell,'whole_wall_L2_upper':q2sum.sqrt().record(),'whole_wall_gradient_L2_upper':g2sum.sqrt().record()})
 print(json.dumps(records[-1]),flush=True)
result={'scope':'Whole real meridian plus poles, exact rational geometry and finite outgoing trial; outward Taylor jets and complex Cauchy remainder','dyadic_bits':P,'cells':CELLS,'jet_order':NJ,'rho':'1/64','source':'RETAINED_FROZEN_ENDPOINTS.json','case':CASE,'records':records}
(out/f'RETAINED_TRACE_{CASE:02d}.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
