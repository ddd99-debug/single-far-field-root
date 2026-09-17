"""Weighted Chebyshev interval algebra for the frozen outer candidate, no refit."""
from __future__ import annotations
import math
from fractions import Fraction
# Arithmetic is injected from the new certificate, never from an old main routine.
I=C=S=ar=None
RHO=None
INV=[]
def setup(arithmetic,rho):
 global I,C,S,ar,RHO,INV
 ar=arithmetic;I=ar.I;C=ar.C;S=ar.SCALE;RHO=I(rho);INV=[I(1)]
def ub(x):return I(x).upper()
def cm(c):return ub(c.r.ab()+c.i.ab())
def inv2(n):
 while len(INV)<=n:INV.append(INV[-1]/(RHO*RHO))
 return INV[n]
def tr(a):
 while len(a)>1 and not a[-1]:a.pop()
 return a
class P:
 __slots__=('a','e')
 def __init__(self,a=None,e=0):self.a=tr(list(a) if a is not None else [0]);self.e=int(e)
 @staticmethod
 def scalar(x):
  x=I(x);m=(x.lo+x.hi)//2;return P([m],max(m-x.lo,x.hi-m))
 def normint(self):return sum(map(abs,self.a))+self.e
 def norm(self):return I(self.normint(),raw=True)
 def __neg__(self):return P([-a for a in self.a],self.e)
 def __add__(self,b):
  if not isinstance(b,P):b=P.scalar(b)
  o=[0]*max(len(self.a),len(b.a))
  for j,a in enumerate(self.a):o[j]+=a
  for j,a in enumerate(b.a):o[j]+=a
  return P(o,self.e+b.e)
 __radd__=__add__
 def __sub__(self,b):return self+(-b)
 def scale(self,b):
  b=I(b);m=(b.lo+b.hi)//2;rr=max(m-b.lo,b.hi-m)
  o=[a*m//S for a in self.a]
  er=ar.ceildiv(sum(map(abs,self.a))*rr+abs(m)*self.e+rr*self.e,S)+len(o)
  return P(o,er)
 def __mul__(self,b):
  if not isinstance(b,P):return self.scale(b)
  na,nb=len(self.a),len(b.a);hi=[0]*(na+nb-1);lo=[0]*(na+nb-1)
  inv2(min(na,nb));ws=[(x.lo+x.hi)//2 for x in INV];es=[max(w-x.lo,x.hi-w) for x,w in zip(INV,ws)]
  ee=0
  for j,x in enumerate(self.a):
   if not x:continue
   for k,y in enumerate(b.a):
    if not y:continue
    z=x*y;m=min(j,k);hi[j+k]+=z;lo[abs(j-k)]+=z*ws[m];ee+=abs(z)*es[m]
  den=2*S*S;o=[(h*S+l)//den for h,l in zip(hi,lo)]
  er=ar.ceildiv(ee,den)+len(o)+ar.ceildiv(sum(map(abs,self.a))*b.e+sum(map(abs,b.a))*self.e+self.e*b.e,S)
  return P(o,er)
 __rmul__=__mul__
 def add_error(self,x):return P(self.a,self.e+ub(x).hi)
 def crop(self,n):return P(self.a[:n],self.e+sum(map(abs,self.a[n:])))
 def dump(self):return {'basis':'Chebyshev_T','coefficient_convention':'stored midpoint is 2^512 * H^n * coefficient_n','H':RHO.dump(),'midpoint_integers':[str(x) for x in self.a],'global_weighted_l1_error_integer':str(self.e),'weighted_l1_upper':self.norm().dump()}
class CP:
 __slots__=('r','i')
 def __init__(self,r=None,i=None):self.r=r if isinstance(r,P) else P.scalar(0 if r is None else r);self.i=i if isinstance(i,P) else P.scalar(0 if i is None else i)
 def __add__(self,b):return CP(self.r+b.r,self.i+b.i)
 def __neg__(self):return CP(-self.r,-self.i)
 def mul(self,p):return CP(self.r*p,self.i*p)
 def norm(self):return ub(self.r.norm()+self.i.norm())
 def add_error(self,x):return CP(self.r.add_error(x),self.i.add_error(x))
def normalized_legendre(n):
 # The polynomial is P_n/H^n, so each weighted coefficient is <=1.
 a=[0]*(n+1);ee=0;den=1<<(2*n)
 for k in range(n//2+1):
  j=n-2*k;num=math.comb(2*k,k)*math.comb(2*(n-k),n-k)*(2 if j else 1)
  x=I(Fraction(num,den))*(RHO**(j-n));m=(x.lo+x.hi)//2;a[j]=m;ee+=max(m-x.lo,x.hi-m)
 return P(a,ee)
def radial(n,r,y0,y1,J):
 out=[y0,y1]
 for j in range(J-1):
  v=out[j+1]*(2*r*(j+1)**2)+out[j]*(j*(j+1)+r*r-n*(n+1))
  if j>=1:v+=out[j-1]*(2*r)
  if j>=2:v+=out[j-2]
  out.append(-v/(r*r*(j+1)*(j+2)))
 return out[:J+1]
def compose(so,h,cap=1000):
 r=so[-1]
 for x in reversed(so[:-1]):
  r=r.mul(h)+x;r=CP(r.r.crop(cap),r.i.crop(cap))
 return r

def run(data,const,rotation_report,weights,pars,H,disk,J=4,L=320):
 setup(ar,H)
 a,b,al,be=[I(int(const[k]['lo_integer']),int(const[k]['hi_integer']),raw=True) for k in ['a','b','alpha','beta']]
 u,c,z=pars['u'],pars['c'],pars['z'];v=I('0.1');q=a/b;MV=len(weights)
 basis=[normalized_legendre(n) for n in range(L)]
 pa=[ar.pol(n,a) for n in range(MV)];pb=[ar.pol(n,b) for n in range(MV)]
 eh=[(pb[n]/pa[n])*q*(q*H)**n for n in range(MV)]
 so=[CP() for _ in range(J+1)]
 jw=[];wn=I(1)
 for n in range(L):
  if n:wn=wn*(b*H)/(2*n-1)
  jw.append(wn*ar.jnorm(n,b)/(2*n+1))
 # Plane radial coefficients, all angular modes beyond L explicitly bounded below.
 for n in range(L):
  y1=-jw[1]/H if n==0 else H*jw[n-1]-(n+1)/b*jw[n]
  pl=radial(n,b,C(jw[n]),C(y1),J)
  if n<MV:
   yh=eh[n]*C(-1/b,1) if n==0 else eh[n-1]*(a*H/(2*n-1))*(pa[n-1]/pa[n])-eh[n]*((n+1)/b)
   out=radial(n,b,eh[n],yh,J)
  else:out=[C() for _ in range(J+1)]
  for j in range(J+1):
   t=pl[j]*z*ar.ipow(n)*(2*n+1)
   if n<MV:t+=out[j]*weights[n]
   so[j]=so[j]+CP(basis[n].scale(t.r),basis[n].scale(t.i))
 # Exact auxiliary boundary values and radial derivatives; complete source fixed.
 a0=radial(0,b,C(),C(al),J);a3=radial(3,b,C(),C(be),J)
 P3=basis[3].scale(H**3)
 for j in range(J+1):
  ss=c*a3[j];so[j]=so[j]+CP(P.scalar(a0[j].r)+P3.scale(ss.r),P.scalar(a0[j].i)+P3.scale(ss.i))
 # Uniform norm on complex radial disk: exact finite outgoing sum plus the entire plane.
 rlo=b-disk;rhi=b+disk;mH=(H+1/H)/2
 nonaux=ub(2*cm(z)*ar.expi(rhi*mH))
 for n,w in enumerate(weights):
  # P_n^H'(r) <= exp(|r|), from all finite coefficients <= 1/j!.
  ph=cm(pb[n])+disk*ar.expi(rhi)
  nonaux=ub(nonaux+cm(w)*ar.expi(disk)*(a/rlo)*(a*H/rlo)**n*ph)
 y3a=ub(((6*a*a-15).ab()+(a**3-15*a).ab())/(a**4))
 y3r=ub((6*rhi*rhi+15+rhi**3+15*rhi)*ar.expi(disk)/(rlo**4))
 j3r=ub(rhi**3/105*ar.expi(rhi*rhi/18))
 aux=ub(disk*ar.expi(disk)/(a*rlo)+cm(c)*H**3*(j3r*y3a+y3r*pars['jna'][3].ab()))
 major=ub(nonaux+aux)
 wl=I(1)
 for n in range(1,L+1):wl=wl*(rhi*H)/(2*n-1)
 ratio=rhi*H/(2*L+1);assert ratio.hi<S
 angular_tail=ub(cm(z)*wl*ar.expi(rhi*rhi/(2*(2*L+3)))/(1-ratio))
 for j in range(J+1):so[j]=so[j].add_error(angular_tail/(disk**j))
 ps=[(x.r-x.i.scale(u/v)).scale(1/al) for x in so]
 Lu=ub((1+u.ab()/v)/(-al));hr=I('1e-8');x=hr/disk
 rem=ub(major*x**(J+1)/(1-x));drem=ub(major/disk*x**J*((J+1)-J*x)/(1-x)**2)
 lip=ub((ps[1]-P.scalar(1)).norm()+sum((ps[j].norm()*j*hr**(j-1) for j in range(2,J+1)),I(0))+Lu*drem)
 assert lip.hi<I('0.01').lo;assert (ps[0].norm()+lip*hr+Lu*rem).hi<hr.lo
 h=P()
 for it in range(5):
  pp=ps[-1]
  for xj in reversed(ps[:-1]):pp=(pp*h+xj).crop(1000)
  h=(h-pp).crop(1000);assert h.norm().hi<hr.lo
  print('  WEIGHTED_ROOT_STEP',it+1,h.norm().approx(),flush=True)
 f=compose(so,h)
 proj=(f.r-f.i.scale(u/v)).scale(1/al)
 herr=ub((proj.norm()+Lu*rem)/(1-lip))
 der=ub(sum((so[j].norm()*j*hr**(j-1) for j in range(1,J+1)),I(0))+drem)
 fbound=ub(f.norm()+2*rem+der*herr)
 WB=rotation_report['outer_weighted_field_bound']
 # Composition r=b+h in the Banach algebra requires the full Cauchy series.
 # A uniform radial-disk norm is not by itself the same bound after substitution.
 WX=hr/disk
 WC=ub(WB/(1-WX));Wder=ub(WB/disk/(1-WX)**2);lc=ub(lip+Lu*Wder)
 assert lc.hi<I('0.01').lo
 assert (ps[0].norm()+Lu*WC+lc*hr+Lu*rem).hi<hr.lo
 sh=ub(Lu*WC/(1-lc))
 Ftrue=ub(fbound+WC+(der+Wder)*sh)
 # A frozen polynomial representative plus a certified bound on the entire true residual.
 Ferr=ub(f.r.norm()*0 + 2*rem+der*herr+WC+(der+Wder)*sh)
 maxrow=max(range(max(len(f.r.a),len(f.i.a))),key=lambda n:abs(f.r.a[n] if n<len(f.r.a) else 0)+abs(f.i.a[n] if n<len(f.i.a) else 0))
 print('WEIGHTED_CANDIDATE',fbound.approx(),'ROOT_ERROR',herr.approx(),flush=True)
 print('WEIGHTED_TRUE',Ftrue.approx(),'CORRECTION_ERROR',Ferr.approx(),'LARGEST_WEIGHTED_MODE',maxrow,flush=True)
 return {'angular_cutoff_for_evaluation_not_physical_field':L,'radial_Taylor_order':J,'radial_cauchy_majorant':major.dump(),'full_angular_tail_on_radial_disk':angular_tail.dump(),'root_ball_radius':hr.dump(),'candidate_root_lipschitz':lip.dump(),'candidate_root_polynomial':h.dump(),'candidate_root_approximation_error':herr.dump(),'candidate_whole_weighted_residual':fbound.dump(),'candidate_residual_polynomial_real':f.r.dump(),'candidate_residual_polynomial_imag':f.i.dump(),'candidate_radial_derivative_norm':der.dump(),'composed_correction_norm':WC.dump(),'composed_correction_radial_derivative_norm':Wder.dump(),'corrected_root_lipschitz':lc.dump(),'corrected_root_shift_upper':sh.dump(),'corrected_full_weighted_outer_residual_bound':Ftrue.dump(),'true_residual_error_from_saved_polynomial':Ferr.dump(),'dominant_weighted_coefficient_index':maxrow,'corrected_inner_trace_exact_zero':True,'corrected_outer_trace_zero_certified':False,'all_c_fin_zero':False}
