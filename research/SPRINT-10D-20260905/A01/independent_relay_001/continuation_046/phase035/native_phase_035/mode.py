from fractions import Fraction as F
from pathlib import Path
import json
p=Path(__file__).resolve().parent

def trim(a):
 a=list(a)
 while len(a)>1 and a[-1]==0:a.pop()
 return tuple(a)
def pa(a,b):return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
def pn(a):return tuple(-x for x in a)
def pm(a,b):
 c=[F(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return trim(c)
def divmodp(a,b):
 a=list(trim(a));b=trim(b);q=[F(0)]*max(1,len(a)-len(b)+1)
 while len(a)>=len(b) and any(a):
  j=len(a)-len(b);v=a[-1]/b[-1];q[j]+=v
  for i,x in enumerate(b):a[i+j]-=v*x
  a=list(trim(a))
 return trim(q),trim(a)
def gcd(a,b):
 while any(b):a,b=b,divmodp(a,b)[1]
 return tuple(x/a[-1] for x in a)
class R:
 def __init__(self,a=0,b=1):
  a=trim(tuple(map(F,a)) if isinstance(a,(list,tuple)) else (F(a),))
  b=trim(tuple(map(F,b)) if isinstance(b,(list,tuple)) else (F(b),))
  assert any(b)
  g=gcd(a,b);a,ra=divmodp(a,g);b,rb=divmodp(b,g);assert not any(ra) and not any(rb)
  lead=b[-1];self.a=tuple(x/lead for x in a);self.b=tuple(x/lead for x in b)
 def __bool__(self):return any(self.a)
 def __add__(a,b):
  if not isinstance(b,R):b=R(b)
  return R(pa(pm(a.a,b.b),pm(b.a,a.b)),pm(a.b,b.b))
 __radd__=__add__
 def __neg__(a):return R(pn(a.a),a.b)
 def __sub__(a,b):return a+-b
 def __mul__(a,b):
  if not isinstance(b,R):b=R(b)
  return R(pm(a.a,b.a),pm(a.b,b.b))
 __rmul__=__mul__
 def __truediv__(a,b):
  if not isinstance(b,R):b=R(b)
  return R(pm(a.a,b.b),pm(a.b,b.a))
 def out(a):return {'num':[str(x) for x in a.a],'den':[str(x) for x in a.b]}
 def eval(a,n):
  return sum(x*F(n)**j for j,x in enumerate(a.a))/sum(x*F(n)**j for j,x in enumerate(a.b))
def add(d,key,v):
 if v:
  d[key]=d.get(key,R())+v
  if not d[key]:del d[key]
def sin_norm(delta,stage):
 # sin(delta*pi/6), dividing by sqrt(3)/2 for even stage.
 assert (delta-stage)%2==0
 delta%=12
 if stage%2:return {1:F(1,2),3:F(1),5:F(1,2),7:F(-1,2),9:F(-1),11:F(-1,2)}[delta]
 return {0:F(0),2:F(1),4:F(1),6:F(0),8:F(-1),10:F(-1)}[delta]

def run():
 # Branch monomials z^(n+a) zbar^b plus epsilon times the reflected monomial.
 # key(a,b,h,j) carries K^h M^j with coefficient rational in symbolic n.
 Q={0:{(0,0,0,0):R(1)}}; stages=[]
 for degree in range(1,7):
  part={}
  for prev,terms in Q.items():
   vd=degree-2-prev
   if vd<0:continue
   for a0 in range(vd+1):
    b0=vd-a0
    vs=[(1,0,F((a0+1)*(b0+1)))]
    if a0==b0:vs.append((0,1,F(a0+1)))
    for (a,b,h,j),v in terms.items():
     aa=a+a0+1;bb=b+b0+1
     for dh,dj,f in vs:add(part,(aa,bb,h+dh,j+dj),-v*f/R([4*bb*aa,4*bb]))
  trace={}
  for (a,b,h,j),v in part.items():add(trace,(h,j),v*sin_norm(a-b,degree))
  stages.append({'increment':degree,'trace':{str(k):v.out() for k,v in sorted(trace.items())}})
  if degree<6:
   sn=sin_norm(degree,degree)
   for (h,j),v in trace.items():add(part,(degree,0,h,j),-v/sn)
   Q[degree]=part
  else:
   return trace,stages
r,stages=run()
out={'scope':'exact symbolic n recurrence through FIRST same-parity resonance n+6, for EVERY n positive multiple3; not sampled extrapolation','parameters':'K=(kR)^2, M=1-4m^2','mode_potential':'K/((1-z)^2(1-zbar)^2)+M/(1-z*zbar)^2','normalization':'leading z^n+epsilon zbar^n; trace divided by 2i exp(i n pi/6) and sqrt(3)/2','compatibility':{str(k):v.out() for k,v in sorted(r.items())},'evaluations':{str(n):{str(k):str(v.eval(n)) for k,v in sorted(r.items())} for n in [3,6,9,12]},'stages':stages}
(p/'mode.json').write_bytes(json.dumps(out,indent=2).encode())
print(json.dumps(out,indent=2))
