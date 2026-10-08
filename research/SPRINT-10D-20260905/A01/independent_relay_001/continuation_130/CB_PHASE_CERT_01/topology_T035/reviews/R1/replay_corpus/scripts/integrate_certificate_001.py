"""Fixed J034/v1 certificate integration. Exact Fractions, outward dyadic intervals.
No floating scattering/eigensystem and no parameter scan. Reads A's actual
full eigenvalue enclosures; full Schur tails are reintroduced below.
AUTHOR_RESEARCH until complete independent verification.
"""
from fractions import Fraction as Q
from math import isqrt, factorial
from pathlib import Path
import json, hashlib, traceback
from datetime import datetime,timezone

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'lead'/'certificate001'
OUT.mkdir(parents=True,exist_ok=True)
BITS=240; DEN=1<<BITS; LMAX=64; NOUT=20; NMODE=18
def floorq(x): return x.numerator//x.denominator
def ceilq(x): return -((-x.numerator)//x.denominator)
def loq(x): return Q(floorq(x*DEN),DEN)
def hiq(x): return Q(ceilq(x*DEN),DEN)
class I:
 def __init__(self,a,b=None):
  if isinstance(a,I): self.a,self.b=a.a,a.b; return
  a=Q(a); b=a if b is None else Q(b); assert a<=b
  self.a,self.b=loq(a),hiq(b)
 def __add__(x,y):
  y=I(y); return I(x.a+y.a,x.b+y.b)
 __radd__=__add__
 def __neg__(x): return I(-x.b,-x.a)
 def __sub__(x,y): return x+-I(y)
 def __rsub__(x,y): return I(y)+-x
 def __mul__(x,y):
  y=I(y); v=[a*b for a in (x.a,x.b) for b in (y.a,y.b)]; return I(min(v),max(v))
 __rmul__=__mul__
 def __truediv__(x,y):
  y=I(y); assert not y.a<=0<=y.b, ('zero divisor',y.a,y.b)
  return x*I(1/y.b,1/y.a)
 def __rtruediv__(x,y): return I(y)/x
 def sq(x):
  return I(0 if x.a<=0<=x.b else min(x.a*x.a,x.b*x.b),max(x.a*x.a,x.b*x.b))
 def sqrt(x):
  assert x.a>=0
  la=isqrt((x.a.numerator<<(2*BITS))//x.a.denominator)
  hb=isqrt((x.b.numerator<<(2*BITS))//x.b.denominator)+1
  return I(Q(la,DEN),Q(hb,DEN))
 def absmax(x): return max(abs(x.a),abs(x.b))
 def widen(x,e): return I(x.a-e,x.b+e)
 def enc(x): return [str(x.a),str(x.b)]
 def dec(x,p=14):
  d=10**p; aa=floorq(x.a*d); bb=ceilq(x.b*d)
  def f(t):
   sign='-' if t<0 else ''; t=abs(t); return sign+str(t//d)+'.'+str(t%d).zfill(p)
  return [f(aa),f(bb)]
class Z:
 def __init__(self,r=0,i=0): self.r,self.i=I(r),I(i)
 def __add__(x,y):
  if not isinstance(y,Z): y=Z(y)
  return Z(x.r+y.r,x.i+y.i)
 __radd__=__add__
 def __neg__(x): return Z(-x.r,-x.i)
 def __sub__(x,y): return x+-y
 def __mul__(x,y):
  if not isinstance(y,Z): y=Z(y)
  return Z(x.r*y.r-x.i*y.i,x.r*y.i+x.i*y.r)
 __rmul__=__mul__
 def conj(x): return Z(x.r,-x.i)
 def norm2(x): return x.r.sq()+x.i.sq()
 def __truediv__(x,y):
  if not isinstance(y,Z): y=Z(y)
  q=y.norm2(); assert q.a>0, 'radial denominator not separated from zero'
  z=x*y.conj(); return Z(z.r/q,z.i/q)
 def mag(x): return x.norm2().sqrt().b
 def enc(x): return {'real':x.r.enc(),'imag':x.i.enc()}
 def dec(x): return {'real':x.r.dec(),'imag':x.i.dec()}
def ipow(l): return (Z(1),Z(0,1),Z(-1),Z(0,-1))[l%4]
def b2(l): return Q(l*l,(2*l-1)*(2*l+1)) if l else Q(0)
def diag(l): return Q(l*(l+1))+4*(b2(l)+b2(l+1))
def down(l): return Q(4*(l+1)*(l+2),(2*l+1)*(2*l+3))
def up(l): return Q(4*(l+1)*(l+2),(2*l+5)*(2*l+3))
def wt(l): return Q(2,2*l+1)
def df(l):
 r=1
 for k in range(1,2*l,2): r*=k
 return r
def trig(x):
 # Polynomial degree159 with Lagrange remainder <=x^160/160! for real sin/cos.
 co=sum(((-1)**k*x**(2*k)/factorial(2*k) for k in range(80)),Q(0))
 si=sum(((-1)**k*x**(2*k+1)/factorial(2*k+1) for k in range(80)),Q(0))
 er=x**160/factorial(160)
 return I(co-er,co+er),I(si-er,si+er)
def jl(l,x):
 term=x**l/df(l+1); s=Q(0)
 for q in range(100):
  s+=term; term*=-x*x/Q(2*(q+1)*(2*l+2*q+3))
 ratio=x*x/Q(202*(2*l+203)); assert ratio<1
 er=abs(term)/(1-ratio); return I(s-er,s+er)
def hl(l,x):
 poly=Z()
 for m in range(l+1):
  a=Q(factorial(l+m),factorial(m)*factorial(l-m)*2**m)/x**m
  poly+=ipow(m)*a
 co,si=trig(x)
 return ipow(-(l+1))*Z(co,si)*poly*(1/x)
def pi_interval():
 def atan(q):
  s=sum((Q((-1)**m,(2*m+1)*q**(2*m+1)) for m in range(100)),Q(0))
  er=Q(1,201*q**201); return I(s-er,s+er)
 return 16*atan(5)-4*atan(239)
PI=pi_interval()
def coeffs(n,lam):
 ls=list(range(n%2,LMAX+n%2+1,2)); upper={}; lower={}; u={n:I(1)}
 L=ls[-1]
 t=I(Q(L*(L+1))-lam.b,diag(L)-lam.a)
 for l in reversed([l for l in ls if l>n]):
  if l!=L: t=diag(l)-lam-up(l)*down(l)/t
  assert t.a>0
  upper[l]=-I(down(l-2))/t
 for l in [l for l in ls if l>n]: u[l]=upper[l]*u[l-2]
 t=None
 for l in [l for l in ls if l<n]:
  t=diag(l)-lam if t is None else diag(l)-lam-down(l-2)*up(l-2)/t
  assert t.b<0
  lower[l]=-I(up(l))/t
 for l in reversed([l for l in ls if l<n]): u[l]=lower[l]*u[l+2]
 ru=Q(4)/(Q((L+2)*(L+3))-lam.b); assert ru<1
 tail_l1=u[L].absmax()*ru/(1-ru)
 tail_l2sq=wt(L+2)*(u[L].absmax()*ru)**2/(1-ru**2)
 return ls,u,tail_l1,tail_l2sq
def one_mode(n):
 source=ROOT/'authors'/'A'/('MODE_%02d.json'%n)
 data=json.loads(source.read_text(encoding='utf-8'))
 lam=I(*map(Q,data['full_eigenvalue_interval']))
 ls,u,tail1,tail2=coeffs(n,lam); L=ls[-1]
 norm=sum((u[l].sq()*wt(l) for l in ls),I(0))+I(0,tail2)
 s=sum((u[l] for l in ls),I(0)).widen(tail1)
 assert not s.a<=0<=s.b
 fields={}
 for label,x in [('1',Q(5,2)),('2',Q(6))]:
  csum=sum((ipow(l)*Z(u[l]*jl(l,x)) for l in ls),Z())
  ce=I(tail2/2).sqrt().b
  csum=Z(csum.r.widen(ce),csum.i.widen(ce))
  bsum=sum((ipow(l)*hl(l,x)*Z(u[l]) for l in ls),Z())
  ratio=Q(4)/(x*x)*max(Q(1),Q((L+1)*(L+2))/(Q((L+2)*(L+3))-lam.b))
  assert ratio<1
  radial_tail=u[L].absmax()*729*df(L)/x**(L+1)*ratio/(1-ratio)
  bsum=Z(bsum.r.widen(radial_tail),bsum.i.widen(radial_tail))
  g=Z(0,8)*Z(PI*s)*csum/(Z(norm)*bsum)
  fields[label]={'g':g,'norm':norm,'u':u,'ls':ls,'tail2':tail2,
   'radial_denominator_squared':bsum.norm2(),'radial_tail':radial_tail,
   's':s,'lambda':lam}
 result={'n':n,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
  'lambda':lam.enc(),'angular_tail_l1':str(tail1),'angular_tail_l2_squared':str(tail2),
  'fields':{j:{'g':v['g'].enc(),'g_decimal':v['g'].dec(),
  'radial_denominator_squared':v['radial_denominator_squared'].enc(),
  'radial_tail':str(v['radial_tail'])} for j,v in fields.items()}}
 (OUT/('RADIAL_MODE_%02d.json'%n)).write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
 print(json.dumps({'n':n,'fields':{j:v['g'].dec() for j,v in fields.items()}}),flush=True)
 return fields
def main():
 start=datetime.now(timezone.utc).isoformat(); modes=[one_mode(n) for n in range(NMODE)]
 a={}; eps={}; total={}; high={}
 for j,x in [('1',Q(5,2)),('2',Q(6))]:
  # B001 bound n>=18, now recorded as proof dependency rather than hidden oracle.
  sq=72*PI.sq()*x**38/Q(df(18)**2)/(1-Q(x*x,37**2))
  high[j]=sq.sqrt().b
  a[j]=[]
  for l in range(NOUT+3):
   val=sum((m[j]['g']*Z(m[j]['u'].get(l,I(0))) for m in modes),Z())*Z(I(wt(l)).sqrt())
   a[j].append(Z(val.r.widen(high[j]),val.i.widen(high[j])))
  e=Q(0); normsq=I(0)
  for m in modes:
   v=m[j]
   tail=sum((v['u'][l].sq()*wt(l) for l in v['ls'] if l>NOUT),I(0))+I(0,v['tail2'])
   e+=v['g'].mag()*tail.sqrt().b
   normsq+=v['g'].norm2()*v['norm']
  eps[j]=e+high[j]; total[j]=(normsq+sq).sqrt().b
 th=I(0)
 for l in range(NOUT+1):
  d=1-b2(l)-b2(l+1)
  th+=(a['1'][l]*a['2'][l].conj()).r*d
  bl=I(b2(l+1)*b2(l+2)).sqrt()
  th-=((a['1'][l]*a['2'][l+2].conj()).r+(a['1'][l+2]*a['2'][l].conj()).r)*bl
 headinterface=PI*th
 tailerr=PI.b*eps['1']*eps['2']
 theta=headinterface.widen(tailerr)
 k4=PI.b*Q(3,4)*total['1']*total['2']
 payload={'status':'AUTHOR_RESEARCH_CONDITIONAL_ON_COMPLETE_PROOF_AUDIT',
  'fixed_object':'c=2,a1=5/4,a2=3,p=exp(iy3)','start_utc':start,
  'end_utc':datetime.now(timezone.utc).isoformat(),'bits':BITS,'radial_angular_cutoff':LMAX,
  'spheroidal_modes':NMODE,'ordinary_output_N':NOUT,'both_interfaces':[NOUT-1,NOUT],
  'Theta_head_plus_interfaces':headinterface.enc(),'Theta_total':theta.enc(),
  'Theta_decimal':theta.dec(),'tail_tail_error':str(tailerr),
  'ordinary_output_tail_norms':{j:str(v) for j,v in eps.items()},
  'high_spheroidal_tail_norms':{j:str(v) for j,v in high.items()},
  'K4_upper':str(k4),'K4_decimal':I(k4).dec(),
  'coefficients':{j:[v.enc() for v in vs] for j,vs in a.items()},
  'sign':'negative' if theta.b<0 else ('positive' if theta.a>0 else 'undetermined'),
  'dependencies':['M002_RADIAL_SERIES_PROOF.md','A/ANGULAR_CERTIFICATE_PROOF.md','B complete n>=18 response tail proof'],
  'limitations':'Exact arithmetic is not independent proof review; every mathematical dependency and actual radial identity must be audited.'}
 (OUT/'RESULT.json').write_text(json.dumps(payload,indent=2)+'\n',encoding='utf-8')
 print(json.dumps({k:payload[k] for k in ('Theta_decimal','K4_decimal','sign')}),flush=True)
if __name__=='__main__':
 try: main()
 except BaseException:
  (OUT/'ERROR.txt').write_text(traceback.format_exc(),encoding='utf-8'); raise
