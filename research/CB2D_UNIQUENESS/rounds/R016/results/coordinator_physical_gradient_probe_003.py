"""Discovery-only actual two-disk far-field first variation, full-series formula.
Finite evaluations below are not a tail/interval certificate or a new geometry.
"""
from pathlib import Path
import math,json,datetime
gamma=.577215664901532860606512090082402431
def J(n,x):
 t=(x/2)**n/math.factorial(n);ts=[t]
 for j in range(1,100):t*=-(x*x/4)/(j*(n+j));ts.append(t)
 return math.fsum(ts)
def harmonic(n):return math.fsum(1/j for j in range(1,n+1))
def Y(n,x):
 neg=math.fsum(math.factorial(n-j-1)/math.factorial(j)*(x/2)**(2*j-n) for j in range(n));t=(x/2)**n/math.factorial(n);terms=[]
 for j in range(100):
  if j:t*=-(x*x/4)/(j*(n+j))
  terms.append(t*(harmonic(j)+harmonic(n+j)-2*gamma))
 return (2*math.log(x/2)*J(n,x)-neg-math.fsum(terms))/math.pi
def root(lo,hi):
 fl=J(1,lo)
 for _ in range(70):
  md=(lo+hi)/2;fm=J(1,md)
  if fm*fl>0:lo=md;fl=fm
  else:hi=md
 return (lo+hi)/2
a=root(3.8,3.9);b=root(7,7.1);cache={}
def H(n,r):
 key=(abs(n),r)
 if key not in cache:cache[key]=complex(J(abs(n),r),Y(abs(n),r))
 return cache[key]
def q(n,r):return -2j*(1j)**abs(n)/(math.pi*r*H(n,r))
def Fdiff(n):return 4j*(J(abs(n),a)/H(n,a)-J(abs(n),b)/H(n,b))
def variation(n,ell,r):return 4j*(1j)**(-abs(n))*(q(n-ell,r)+q(n+ell,r))/(2*H(n,r))
rows=[]
for ell in [1,3,4,5,6]:
 for N in [16,24,32]:
  for wall,r,sign in [('inner',a,1),('outer',b,-1)]:
   val=4*math.pi*math.fsum((Fdiff(n).conjugate()*sign*variation(n,ell,r)).real for n in range(-N,N+1))
   rows.append({'ell':ell,'cutoff':N,'wall':wall,'derivative_full_norm_squared_finite_sum':val})
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'AUTHOR_FLOAT_DISCOVERY_ONLY','a_float':a,'b_float':b,'full_norm_finite_N32':math.sqrt(2*math.pi*math.fsum(abs(Fdiff(n))**2 for n in range(-32,33))),'rows':rows,'no_tail_or_interval_certificate':True,'new_physical_geometry_evaluated':False,'all_actual_original_fields':True}
p=Path(__file__).with_name('COORDINATOR_PHYSICAL_GRADIENT_PROBE_003.json')
with p.open('x',encoding='utf-8') as f:json.dump(out,f,indent=2);f.write('\n')
print(json.dumps(out))
