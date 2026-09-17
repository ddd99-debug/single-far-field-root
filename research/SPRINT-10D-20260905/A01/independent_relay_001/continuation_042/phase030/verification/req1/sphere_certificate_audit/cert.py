from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def add(z,w):return (z[0]+w[0],z[1]+w[1])
def mul(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def cj(z):return (z[0],-z[1])
def sc(z,t):return (z[0]*t,z[1]*t)
def div(z,w):return sc(mul(z,cj(w)),1/(w[0]**2+w[1]**2))
def polys(x,n):
 a=[(Q(0),Q(-1)),(Q(-1),-1/x)]
 for l in range(1,n-1):a.append(add(sc(a[-1],Q(2*l+1)/x),sc(a[-2],Q(-1))))
 return a[:n]
def trig(t,n=80):
 sn=sum((-1)**j*t**(2*j+1)/factorial(2*j+1) for j in range(n))
 cs=sum((-1)**j*t**(2*j)/factorial(2*j) for j in range(n))
 return sn,cs,t**(2*n+1)/factorial(2*n+1),t**(2*n)/factorial(2*n)
def enclosure(k,n=80):
 a,b=polys(5*k,n),polys(6*k,n)
 c=(Q(0),Q(0))
 for l,(v,w) in enumerate(zip(a,b)):
  z=div(mul(cj(v),w),mul(v,cj(w)))
  assert z[0]**2+z[1]**2==1
  c=add(c,sc(z,Q(2*l+1)))
 sn,cs,es,ec=trig(2*k)
 mid=c[0]*sn+c[1]*cs
 err=abs(c[0])*es+abs(c[1])*ec
 df=1
 for j in range(1,2*n,2):df*=j
 ratio=Q(18**2,(2*n+1)**2)
 tail=Q(12*18**(2*n+1),df**2)/(1-ratio)
 assert Q(18**2,2*(2*n+3))<1
 assert ratio<1
 assert tail<Q(1,10**75)
 lo,hi=mid-err-tail,mid+err+tail
 scale=10**6
 fl=lambda x:x.numerator//x.denominator
 out={'kappa':str(k),'radii':[5,6],'head_l':'0..79','full_sum_lower_scaled_1e6':fl(lo*scale),'full_sum_upper_scaled_1e6':-fl(-hi*scale),'tail_less_than':'1e-75','trig_terms':80,'all_rational_checks':True}
 if k==Q(5,2):assert Q(29)<lo<hi<Q(30);out['exact_coarse_interval']=[29,30]
 if k==Q(3):assert Q(-7)<lo<hi<Q(-6);out['exact_coarse_interval']=[-7,-6]
 return out
out={'scope':'Exact rational enclosures of the FULL actual ball scalar sum; finite head plus analytic infinite tail, not far-field equality','results':[enclosure(Q(5,2)),enclosure(Q(3))]}
(p/'cert.json').write_bytes(json.dumps(out,indent=2).encode())
print(json.dumps(out))
