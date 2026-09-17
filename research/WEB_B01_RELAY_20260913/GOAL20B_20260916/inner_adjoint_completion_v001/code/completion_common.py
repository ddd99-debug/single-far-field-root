"""All accepted arithmetic is directed integer/Fraction arithmetic at 192 bits.
NumPy object matrix entries stay Python arbitrary precision integers.
"""
from integer_matrices import *
from math import comb,isqrt
A=Fraction(10003,10000)
N=384

def ceildiv(n,d): return -((-n)//d)
class I:
 def __init__(self,lo=0,hi=None,raw=False):
  if raw:self.l,self.u=int(lo),int(hi);return
  if isinstance(lo,I):self.l,self.u=lo.l,lo.u;return
  if hi is None:hi=lo
  lo,hi=Fraction(lo),Fraction(hi)
  self.l=(lo.numerator*UNIT)//lo.denominator;self.u=ceildiv(hi.numerator*UNIT,hi.denominator)
  if self.l>self.u:raise ValueError('reversed interval')
 @classmethod
 def endpoints(cls,l,u):return cls(l,u,True)
 def __add__(s,o):
  o=I(o);return I.endpoints(s.l+o.l,s.u+o.u)
 __radd__=__add__
 def __neg__(s):return I.endpoints(-s.u,-s.l)
 def __sub__(s,o):return s+-I(o)
 def __rsub__(s,o):return I(o)+-s
 def __mul__(s,o):
  o=I(o);v=[s.l*o.l,s.l*o.u,s.u*o.l,s.u*o.u];return I.endpoints(min(v)//UNIT,ceildiv(max(v),UNIT))
 __rmul__=__mul__
 def __truediv__(s,o):
  o=I(o)
  if o.l<=0<=o.u:raise ZeroDivisionError('interval division by possible zero')
  if o.u<0:return (-s)/(-o)
  vals=[Fraction(s.l*UNIT,o.l),Fraction(s.l*UNIT,o.u),Fraction(s.u*UNIT,o.l),Fraction(s.u*UNIT,o.u)]
  return I.endpoints(min(vals).numerator//min(vals).denominator,ceildiv(max(vals).numerator,max(vals).denominator))
 def __rtruediv__(s,o):return I(o)/s
 def __pow__(s,n):
  if n<0:return I(1)/(s**(-n))
  r=I(1);a=s
  while n:
   if n&1:r=r*a
   a=a*a;n//=2
  return r
 def sqrt(s):
  if s.l<0:raise ValueError('negative interval sqrt')
  l=isqrt(s.l*UNIT);u=isqrt(s.u*UNIT)
  if u*u<s.u*UNIT:u+=1
  return I.endpoints(l,u)
 def absup(s):return Fraction(max(abs(s.l),abs(s.u)),UNIT)
 def lo(s):return Fraction(s.l,UNIT)
 def hi(s):return Fraction(s.u,UNIT)
 def record(s):return {'lo_integer':str(s.l),'hi_integer':str(s.u),'binary_scale':P}

def srcinterval(obj):
 if 'lo_integer' in obj:return I(Fraction(int(obj['lo_integer']),1<<obj['binary_scale']),Fraction(int(obj['hi_integer']),1<<obj['binary_scale']))
 raise ValueError('source endpoint encoding')
def mat_from_I(rows):
 x=np.empty((len(rows),len(rows[0])),dtype=object);radius=0
 for i,row in enumerate(rows):
  for j,s in enumerate(row):
   m=(s.l+s.u)//2;x[i,j]=m;radius=max(radius,m-s.l,s.u-m)
 return x,radius

def scale_mat(a,s):
 s=I(s);x,r=a;m=(s.l+s.u)//2;rr=max(m-s.l,s.u-m)
 y=np.empty(x.shape,dtype=object)
 for idx in np.ndindex(x.shape):y[idx]=(int(x[idx])*m)//UNIT
 mx=max(abs(int(t))for t in x.flat)
 rad=ceildiv(mx*rr+abs(m)*r+r*rr,UNIT)+1
 return y,rad

def add_mat(a,b):return a[0]+b[0],a[1]+b[1]
def neg_mat(a):return -a[0],a[1]
def coeff_legendre(n,k):
 if abs(k)>n or (n-k)%2:return Fraction(0)
 return Fraction(comb(n-k,(n-k)//2)*comb(n+k,(n+k)//2),1<<(2*n))

def legendre_matrices():
 g0=[];ga=[]
 powers=[A**k for k in range(N)]
 for n in range(N):
  r=[coeff_legendre(n,k) for k in range(N)]
  g0.append(r);ga.append([r[k]*powers[k] for k in range(N)])
 return from_fractions(g0),from_fractions(ga)

def sine_cosine_integral(j,k):
 ell=j+1
 if (ell+k)%2==0:return Fraction(0)
 return Fraction(1,ell+k)+Fraction(1,ell-k)

def row_abs_l2(a,i):
 x,r=a;return sqrt_up(Fraction(sum((abs(int(t))+r)**2 for t in x[i]),UNIT**2))
def row_abs_l1(a,i):
 x,r=a;return Fraction(sum(abs(int(t))+r for t in x[i]),UNIT)
def interval_sumsquares(a,i,start=0):
 x,r=a;v=x[i,start:]
 low=sum(max(0,abs(int(t))-r)**2 for t in v);up=sum((abs(int(t))+r)**2 for t in v)
 return Fraction(low,UNIT**2),Fraction(up,UNIT**2)

def jsonout(path,obj): path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def validate_inputs(v):
 m=json.loads((v/'INPUT_FILES.json').read_text());root=v.parents[3]
 for e in m['files']:
  f=root/e['path']
  if len(f.read_bytes())!=e['bytes'] or sha(f)!=e['sha256']:raise ValueError('dependency mismatch: '+str(f))
 p=v/'inputs'
 rr=json.loads((p/'full_remainder_parent.json').read_text())
 for name,old in [('inner_tests_parent.interval.txt','corrected_inner_tests.interval.txt'),('outer_tests_parent.interval.txt','corrected_outer_tests.interval.txt')]:
  if sha(p/name)!=rr['corrected_test_files'][old]:raise ValueError('corrected-test parent binding')
 pp=json.loads((p/'phase_lift_parent.json').read_text())
 for name in ['rankone_parent.json','modal_response_parent.json','amplitude_feedback_parent.json']:
  if sha(p/name)!=pp['input_hashes'][name] or sha(p/name)!=rr['input_sha256'][name]:raise ValueError('shared parent mismatch')
 if sha(p/'phase_response_T384_original.dyadic.txt')!=pp['input_hashes']['phase_response_T384.dyadic.txt']:raise ValueError('original T mismatch')
 mm=json.loads((p/'modal_response_parent.json').read_text())
 if sha(p/'same_phase_parent.json')!=mm['input_sha256']['inputs/same_phase.json']:raise ValueError('physical constant source mismatch')
 return m

def read_parents(v):
 p=v/'inputs';si=json.loads((p/'same_phase_parent.json').read_text());src={k:srcinterval(x)for k,x in si['source'].items()}
 nu=json.loads((p/'rankone_parent.json').read_text());nm=[rational(x['nu_upper']) for x in nu['all259_rankone_intervals_and_error_rows']]
 modal=json.loads((p/'modal_response_parent.json').read_text())['physical_high_correction_and_feedback']
 return src,nm,modal
