"""Author computer-assisted contour certificate for ONE actual source symbol.
Exact rational source intervals, explicit infinite tails, binary64 Horner
error budget and exact dyadic polygon winding. No physical root claim.
"""
from pathlib import Path
from fractions import Fraction as F
import math,json,sys,time,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];DEST=ROOT/'results/coordinator_certificate_012'
DEST.mkdir(exist_ok=False)
clock=json.loads((ROOT/'runtime/RUN_CLOCK.json').read_text())
assert time.time()<clock['hard_end_epoch']-1800
assert sys.float_info.radix==2 and sys.float_info.mant_dig==53
START=datetime.datetime.now(datetime.timezone.utc).isoformat()
NQ=40;NSERIES=80;SCALE=10**50
def checktime():
 if time.time()>=clock['hard_end_epoch']-300:raise RuntimeError('Stop before research deadline')
def floor_rat(x):return F(x.numerator*SCALE//x.denominator,SCALE)
def ceil_rat(x):return -floor_rat(-x)
class I:
 def __init__(self,lo,hi=None):self.lo=F(lo);self.hi=F(lo if hi is None else hi);assert self.lo<=self.hi
 def __add__(self,other):
  o=other if isinstance(other,I) else I(other);return I(self.lo+o.lo,self.hi+o.hi)
 __radd__=__add__
 def __neg__(self):return I(-self.hi,-self.lo)
 def __sub__(self,o):return self+(-o if isinstance(o,I) else -F(o))
 def __rsub__(self,o):return I(o)+(-self)
 def __mul__(self,other):
  o=other if isinstance(other,I) else I(other);p=[self.lo*o.lo,self.lo*o.hi,self.hi*o.lo,self.hi*o.hi];return I(min(p),max(p))
 __rmul__=__mul__
 def __truediv__(self,other):
  o=other if isinstance(other,I) else I(other);assert o.lo>0 or o.hi<0
  return self*I(1/o.hi,1/o.lo)
 def square(self):
  return I(0 if self.lo<=0<=self.hi else min(self.lo*self.lo,self.hi*self.hi),max(self.lo*self.lo,self.hi*self.hi))
 def rounded(self):return I(floor_rat(self.lo),ceil_rat(self.hi))
 def absmax(self):return max(abs(self.lo),abs(self.hi))
 def data(self):return [str(self.lo),str(self.hi)]
def atan_interval(x,n):
 s=sum(((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(n)),F(0))
 nxt=(-1)**n*x**(2*n+1)/F(2*n+1)
 return I(min(s,s+nxt),max(s,s+nxt))
def log_positive(x,n):
 t=(x-1)/(x+1);assert 0<=t<1
 s=2*sum((t**(2*j+1)/F(2*j+1) for j in range(n)),F(0))
 rem=2*t**(2*n+1)/(F(2*n+1)*(1-t*t))
 return I(s,s+rem)
pi=(16*atan_interval(F(1,5),50)-4*atan_interval(F(1,239),16)).rounded()
log3=log_positive(F(3),110).rounded()
log10=log_positive(F(10),400).rounded()
# Elementary trapezoidal bound:
# H_n-log n-1/(2n) < gamma < H_n-log n-1/(2n)+1/(12n^2).
HN=10000;harm=sum((F(1,j) for j in range(1,HN+1)),F(0))
gam0=I(harm)-4*log10-F(1,2*HN)
gamma=I(gam0.lo,gam0.hi+F(1,12*HN*HN)).rounded()
harmonics=[F(0)]
for j in range(1,NQ+NSERIES+3):harmonics.append(harmonics[-1]+F(1,j))
def q_intervals(radius):
 result=[];x=F(radius,2)
 logx=I(0) if radius==2 else log3
 for n in range(NQ+1):
  checktime()
  term=x**n/F(math.factorial(n));jv=term;dv=harmonics[n]*term
  for j in range(1,NSERIES+1):
   term*=-(x*x)/F(j*(n+j));jv+=term
   dv+=(harmonics[j]+harmonics[n+j])*term
  j=NSERIES+1;tnext=abs(term*x*x/F(j*(n+j)))
  ratio=x*x/F((j+1)*(n+j+1));assert ratio<1
  jt=tnext/(1-ratio)
  dt=tnext*2*(n+NSERIES+2)/(1-ratio)**2
  J=I(jv-jt,jv+jt)
  D=I(dv-dt,dv+dt)
  finite=sum((F(math.factorial(n-j-1),math.factorial(j))*x**(2*j-n) for j in range(n)),F(0))
  Y=(-I(finite)+2*(logx+gamma)*J-D)/pi
  den=pi*radius*(J.square()+Y.square());assert den.lo>0
  re=(-2*Y)/den;im=(-2*J)/den
  for _ in range(n%4):re,im=-im,re
  result.append((re.rounded(),im.rounded()))
 return result
qa=q_intervals(2);qb=q_intervals(6)
print(json.dumps({'stage':'source_intervals_complete','at':datetime.datetime.now(datetime.timezone.utc).isoformat()}),flush=True)
K=2*NQ
coeff=[I(0) for _ in range(2*K+1)]
for j in range(-NQ,NQ+1):
 for m in range(-NQ,NQ+1):
  ar,ai=qa[abs(m)];br,bi=qb[abs(j)]
  # Im(conj(q_b,j) q_a,m), with the exact shift multiplier 3^j.
  coeff[j+m+K]=coeff[j+m+K]+F(3)**j*(br*ai-bi*ar)
coeff=[x.rounded() for x in coeff]
mid=[(x.lo+x.hi)/2 for x in coeff]
rads=[(x.hi-x.lo)/2 for x in coeff]
def tail_moments(radius,shift):
 x=F(radius,2)*shift;n=NQ+1
 vals=[]
 for r in range(3):
  ratio=x/F(n)*(F(n+1,n)**r);assert ratio<1
  vals.append(F(8,radius)*n**r*x**n/F(math.factorial(n-1))/(1-ratio))
 return vals
# Lower Hankel bound for all n>=41 follows from the exact integer series:
# regular part / leading negative-power term <=
# (n+24) e^9 9^n/(n!(n-1)!) < 1/2, decreasing in n.
# e^9<3^9 suffices, using e<3 from its positive factorial series.
n=NQ+1
regular_ratio=F((n+24)*3**9*9**n,math.factorial(n)*math.factorial(n-1))
assert regular_ratio<F(1,2)
ta=tail_moments(2,F(1));tb=tail_moments(6,F(3))
def finite_moments(q,shift):
 out=[]
 for r in range(3):
  value=F(0)
  for n,(re,im) in enumerate(q):
   if n==0:
    if r==0:value+=re.absmax()+im.absmax()
   else:value+=n**r*(shift**n+shift**(-n))*(re.absmax()+im.absmax())
  out.append(value)
 return out
ma=finite_moments(qa,F(1));mb=finite_moments(qb,F(3))
tail=[sum((F(math.comb(r,j))*(tb[j]*ma[r-j]+mb[j]*ta[r-j]+tb[j]*ta[r-j]) for j in range(r+1)),F(0)) for r in range(3)]
# For P(e^{iθ})=e^{iKθ} a_+(θ), include the monomial in every derivative.
err0=sum(rads,F(0))+tail[0]
err1=sum((abs(n)*rads[n] for n in range(2*K+1)),F(0))+tail[1]+K*tail[0]
M2=sum((n*n*x.absmax() for n,x in enumerate(coeff)),F(0))+tail[2]+2*K*tail[1]+K*K*tail[0]
C0=sum((abs(x) for x in mid),F(0))
C1=sum((n*abs(x) for n,x in enumerate(mid)),F(0))
def upperfloat(x):
 y=float(x)
 if F.from_float(y)<x:y=math.nextafter(y,math.inf)
 return y
def up(x):return math.nextafter(x,math.inf)
u=2.0**-53;degree=2*K
# For normal finite IEEE binary64 operations, this exceeds the forward
# error from coefficient conversion, rational-node division, and <=degree
# complex Horner multiplies/adds, even with component cancellation.
# Exact node has modulus 1; its rounded representation differs by <4u.
eval0=up(1024*(degree+1)**2*u*upperfloat(C0+1))
eval1=up(1024*(degree+1)**2*u*upperfloat(C1+1))
E0=up(upperfloat(err0)+eval0);E1=up(upperfloat(err1)+eval1);D2=upperfloat(M2)
poly=[complex(float(x),0) for x in mid]
dpoly=[complex(0,n*float(x)) for n,x in enumerate(mid)]
def evaluate(z,c):
 v=c[-1]
 for value in reversed(c[:-1]):v=v*z+value
 return v
def winding_dyadic(values):
 winding=0;crossings=[]
 for n,p in enumerate(values):
  q=values[(n+1)%len(values)]
  if p.imag<=0<q.imag or q.imag<=0<p.imag:
   det=F.from_float(p.real)*F.from_float(q.imag)-F.from_float(q.real)*F.from_float(p.imag)
   step=1 if p.imag<=0<q.imag and det>0 else (-1 if q.imag<=0<p.imag and det<0 else 0)
   if step:
    winding+=step;crossings.append({'index':n,'increment':step,'p':[p.real,p.imag],'q':[q.real,q.imag],'determinant_sign':1 if det>0 else -1})
 return winding,crossings
attempts=[]
for mesh in [4096,8192,16384,32768]:
 checktime();values=[];minmargin=math.inf;worst=None
 h=2.0/mesh
 quadratic=up(up(up(.5*D2)*h)*h)
 for quadrant in range(2):
  for j in range(mesh):
   den=mesh*mesh+j*j
   z=complex((mesh*mesh-j*j)/den,2*j*mesh/den)
   if quadrant:z*=1j
   p=evaluate(z,poly);dp=evaluate(z,dpoly)
   derivative=up(up(abs(dp.real)+abs(dp.imag))+E1)
   radius=up(up(2*E0+up(derivative*h))+quadratic)
   margin=max(abs(p.real),abs(p.imag))-radius
   if margin<minmargin:minmargin=margin;worst={'quadrant':quadrant,'j':j,'value':[p.real,p.imag],'radius':radius}
   values.append(p)
  checktime()
 # Endpoints -1 and the conjugate reflected lower semicircle.
 values.append(evaluate(-1+0j,poly))
 full=values+[x.conjugate() for x in reversed(values[1:-1])]
 w,crossings=winding_dyadic(full)
 attempt={'quarter_mesh':mesh,'total_vertices':len(full),'strict_minimum_nonzero_ball_margin':minmargin,'worst':worst,'polynomial_winding':w,'symbol_winding':w-K}
 attempts.append(attempt)
 print(json.dumps({'stage':'contour','attempt':attempt}),flush=True)
 if minmargin>0:break
assert minmargin>0,'No contour certificate: keep failure, do not promote winding'
report={'started_at_utc':START,'completed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'activation_id':clock['activation_id'],'exact_trial':{'k':1,'d':[1,0],'amplitude':1,'a':2,'b':6},
 'a_plus':'(q6_sharp(theta-i log3) q2(theta)-q6(theta-i log3) q2_sharp(theta))/(2i)',
 'source_order':NQ,'regular_series_order':NSERIES,'gamma_harmonic_index':HN,
 'constant_intervals':{'pi':pi.data(),'gamma':gamma.data(),'log3':log3.data()},
 'regular_Hankel_ratio_bound_at_41':str(regular_ratio),
 'full_source_tail_moments':[str(x) for x in tail],
 'source_coefficient_and_tail_error_in_P':str(err0),'source_derivative_error_in_P':str(err1),
 'full_P_second_derivative_bound':str(M2),'binary64_horner_error_budgets':[eval0,eval1],
 'finite_degree':degree,'monomial_shift':K,'attempts':attempts,
 'certified_nonzero_and_winding_under_stated_arithmetic_model':True,'symbol_winding':w-K,
 'polygon_crossings':crossings,'terminal_U_B_N':False,
 'scope':'Author computer-assisted symbol certificate only; no actual-rhs cokernel pairing or full real inverse or nonlinear endpoint.',
 'arithmetic_model':'Exact Fraction bounds for coefficients/tails; normal finite IEEE binary64 Horner with explicit conservative forward-error budget; exact dyadic polygon winding.',
 'source_intervals':{'q2':[[re.data(),im.data()] for re,im in qa],'q6':[[re.data(),im.data()] for re,im in qb]},
 'polynomial_coefficient_intervals':[x.data() for x in coeff],
 'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(DEST/'SYMBOL_CONTOUR_CERTIFICATE.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'completed':True,'winding':w-K,'margin':minmargin,'terminal':False}),flush=True)
