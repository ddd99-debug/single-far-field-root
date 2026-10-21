"""Dependency-free, floating point DISCOVERY ONLY. No certified inequality.
Direct complete J/Y series evaluated with finite numerical cutoffs; every
reported derivative is an exact two-mode formula before numerical evaluation.
"""
from pathlib import Path
import math,cmath,json,datetime
gamma=.577215664901532860606512090082402431
def J(n,x):
 t=(x/2)**n/math.factorial(n);ts=[t]
 for j in range(1,100):t*=-(x*x/4)/(j*(n+j));ts.append(t)
 return math.fsum(ts)
def harmonic(n):return math.fsum(1/j for j in range(1,n+1))
def Y(n,x):
 neg=math.fsum(math.factorial(n-j-1)/math.factorial(j)*(x/2)**(2*j-n) for j in range(n))
 t=(x/2)**n/math.factorial(n);terms=[]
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
a=root(3.8,3.9);b=root(7,7.1)
def q(n):return -2j*(1j)**n/(math.pi*b*complex(J(n,b),Y(n,b)))
def f(n):return J(n,b)*Y(n,a)-Y(n,b)*J(n,a)
def B(n):return 0j if n==1 else -2*q(n)/(math.pi*a*f(n))
A=2*q(1)*J(0,a)/J(0,b)
rows=[]
for ell in range(1,11):
 g=-2*(A*(B(ell-1)+B(ell+1)).conjugate()).real
 rows.append({'ell':ell,'spectral_tangent':ell!=2,'full_norm_derivative_formula_value':math.pi*g})
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'AUTHOR_FLOAT_DISCOVERY_ONLY','a_float':a,'b_float':b,'A':[A.real,A.imag],'rows':rows,'series_terms':100,'no_tail_or_interval_certificate':True,'new_physical_geometry_evaluated':False,'formula':'Eprime(cos(l theta),0)=-2*pi*Re[A*conj(B_(l-1)+B_(l+1))]','dependency_failure_preserved':'probe_001.py imports unavailable mpmath; no packages installed'}
p=Path(__file__).with_name('COORDINATOR_SOURCE_GRADIENT_PROBE_002.json')
with p.open('x',encoding='utf-8') as s:json.dump(out,s,indent=2);s.write('\n')
print(json.dumps(out))
