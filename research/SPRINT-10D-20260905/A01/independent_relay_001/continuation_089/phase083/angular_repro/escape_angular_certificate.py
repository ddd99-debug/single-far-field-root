"""Exact integer outward intervals; certifies origin-ray E+ width at beta2.
Only Python stdlib. No floating point enters any certificate assertion.
"""
from fractions import Fraction
from math import isqrt
from pathlib import Path
import json,time
S=1<<100
def rat(x):
 q=Fraction(x);p=q.numerator*S;d=q.denominator;return (p//d,-((-p)//d))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
 p=[x*y for x in a for y in b];return min(p)//S,-((-max(p))//S)
def div(a,b):
 assert b[0]>0
 p=[Fraction(x*S,y) for x in a for y in b]
 return min(p).numerator//min(p).denominator,-((-max(p).numerator)//max(p).denominator)
def sqrt(a):
 assert a[0]>=0
 lo=isqrt(a[0]*S);hi=isqrt(a[1]*S)
 if hi*hi<a[1]*S:hi+=1
 return lo,hi
ONE=rat(1);TWO=rat(2);FOUR=rat(4);SIX=rat(6)
ROOT=Path(__file__).resolve().parent
entry=json.loads((ROOT/'ESCAPE_CORRECTION.json').read_text(),parse_float=str)
bp_s=entry['beta_after'][:9]
bm_s=entry['beta_after'][9:]
bp=list(map(rat,bp_s));bm=list(map(rat,bm_s))
def F(s,mu,c,b):
 q2=sub(add(mul(s,s),FOUR),mul(mul(rat(2*c),s),mu))
 # All evaluated s>=3, |c|=2; true distance >=s-2 independently of mu.
 geometric_lower=((s[0]-2*S)**2)//S
 geometric_upper=-(-((s[1]+2*S)**2)//S)
 q=sqrt((max(q2[0],geometric_lower),min(q2[1],geometric_upper)))
 local=div(sub(mul(s,mu),rat(c)),q);t=div(add(local,ONE),TWO)
 # This geometric local cosine is known analytically in [-1,1].
 t=(max(0,t[0]),min(S,t[1]));omt=sub(ONE,t);p=b[:]
 for j in range(8):p=[add(mul(omt,p[k]),mul(t,p[k+1])) for k in range(len(p)-1)]
 radius_interval=add(SIX,p[0])
 # Real local t lies in[0,1]; exact Bernstein positivity gives29/5<=r<=39/5.
 radius_interval=(max(radius_interval[0],rat(Fraction(29,5))[0]),min(radius_interval[1],rat(Fraction(39,5))[1]))
 return sub(q,radius_interval)
def root(mu,c,b):
 lo=3*S;hi=10*S
 assert F((lo,lo),mu,c,b)[1]<0
 assert F((hi,hi),mu,c,b)[0]>0
 for _ in range(38):
  mid=(lo+hi)//2;v=F((mid,mid),mu,c,b)
  if v[1]<0:lo=mid
  elif v[0]>0:hi=mid
  else:raise RuntimeError('Indeterminate interval sign: increase precision, never guess.')
 return lo,hi

def roots_over_cell(mu,c,b):
 # Retain ONLY certified inside lower and outside upper endpoint signs.
 lo=3*S;hi=10*S
 assert F((lo,lo),mu,c,b)[1]<0
 assert F((hi,hi),mu,c,b)[0]>0
 left,right=lo,hi
 for _ in range(35):
  mid=(left+right)//2
  if F((mid,mid),mu,c,b)[1]<0:left=mid
  else:right=mid
 lower=left
 left,right=lo,hi
 for _ in range(35):
  mid=(left+right)//2
  if F((mid,mid),mu,c,b)[0]>0:right=mid
  else:left=mid
 upper=right
 assert F((lower,lower),mu,c,b)[1]<0
 assert F((upper,upper),mu,c,b)[0]>0
 return lower,upper

def atan_sum(z,n):return sum(((-1)**j*z**(2*j+1)/(2*j+1) for j in range(n)),Fraction(0))
pi_lower=16*atan_sum(Fraction(1,5),16)-4*atan_sum(Fraction(1,239),15)
target=Fraction(1001,1000)
R2=Fraction(2401,25)
rows=[];unresolved=[]
stack=[(Fraction(-1),Fraction(1),0)]
start=time.time()
while stack:
 left,right,depth=stack.pop();mu=(rat(left)[0],rat(right)[1])
 rp=roots_over_cell(mu,2,bp);rm=roots_over_cell(mu,-2,bm)
 L=Fraction(rp[1]-rm[0],S)
 vertex=max(left,min(right,Fraction(-1,2)))
 angular=(4*vertex**2+4*vertex-4)/R2
 lower=None if L<=0 else pi_lower**2/L**2+angular
 if lower is None or lower>target:
  rows.append({'left':str(left),'right':str(right),'depth':depth,'rho_plus':[str(Fraction(t,S)) for t in rp],
               'rho_minus':[str(Fraction(t,S)) for t in rm],'width_upper':str(L),'angular_lower':str(angular),
               'spectral_lower':None if lower is None else str(lower)})
 elif depth>=18:
  unresolved.append({'left':str(left),'right':str(right),'depth':depth,'width_upper':str(L),'spectral_lower':str(lower)})
 else:
  mid=(left+right)/2;stack.append((mid,right,depth+1));stack.append((left,mid,depth+1))
 if len(rows)+len(unresolved)>10000:raise RuntimeError('Bounded cell budget exceeded; do not invent completion')
out={'scope':'Exact cell test of pi²/L(mu)²+(4mu²+4mu-4)/(49/5)²>1001/1000; applies only after complete radial-angular energy proof',
     'beta_plus':bp_s,'beta_minus':bm_s,'pi_lower':str(pi_lower),'R_squared':str(R2),'target':str(target),
     'covered_cells':len(rows),'unresolved_cells':len(unresolved),'complete':not unresolved,'rows':rows,'unresolved':unresolved,
     'seconds_noncertificate':time.time()-start}
Path(__file__).with_name('ESCAPE_ANGULAR_CERTIFICATE.json').write_text(json.dumps(out,indent=2))
print(json.dumps({k:v for k,v in out.items() if k not in ['rows','unresolved']},indent=2))
