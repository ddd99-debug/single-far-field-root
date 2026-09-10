"""Finite rational diagnostics for new identities; no Bessel/native imports."""
from pathlib import Path
from fractions import Fraction as F
from math import factorial
import hashlib,json,datetime
R=Path(__file__).resolve().parent
def add(a,b):
 z=dict(a)
 for n,c in b.items():z[n]=z.get(n,F(0))+c
 return {n:c for n,c in z.items() if c}
def scale(a,c):return {n:v*c for n,v in a.items() if v*c}
def shift(a,k):return {n+k:v for n,v in a.items()}
def deriv(a,d=1):return {n-d:c*F(factorial(n),factorial(n-d)) for n,c in a.items() if n>=d}
S=[{0:F(1)},{1:F(1)}]
for l in range(1,17):S.append(add(scale(shift(S[l],1),F(2*l+1,l+1)),scale(S[l-1],F(l,l+1))))
def lead(n):return F(factorial(2*n),2**n*factorial(n)**2)
def rising(a,s):
 v=F(1)
 for j in range(s):v*=a+j
 return v
angular=[]
for l in range(17):
 for d in range(3):
  p=deriv(S[l],d)
  for n in range(17):
   exp=F(0)
   if l>=n+d and (l-n-d)%2==0:
    s=(l-n-d)//2;exp=F(factorial(n+d),factorial(n))*lead(n+d)*rising(F(2*(n+d)+1,2),s)/factorial(s)
   assert p.get(n,F(0))==exp
   angular.append((l,d,n))
def spectral(p,t):
 rem=dict(p);out={}
 while rem:
  n=max(rem);l=n+1;b=deriv(S[l]);c=rem[n]/b[n]
  rem=add(rem,scale(b,-c));out=add(out,scale(b,c*t**(l+1)))
 return out
def delta(n,j,t):
 nodes=[(n+2*h+1)*(n+2*h+2) for h in range(j+1)]
 v=F(0)
 for h,x in enumerate(nodes):
  den=1
  for k,y in enumerate(nodes):
   if k!=h:den*=x-y
  v+=t**(n+2*h+2)/den
 return v
matrix=[]
for t in (F(1,2),F(2,3),F(1)):
 for N in range(15):
  got=spectral({N:F(1)},t)
  expected={N-2*j:F(factorial(N),factorial(N-2*j))*delta(N-2*j,j,t) for j in range(N//2+1)}
  expected={n:c for n,c in expected.items() if c};assert got==expected
  assert spectral(spectral({N:F(1)},F(2,3)),t)==spectral({N:F(1)},t*F(2,3))
  matrix.append({'t':str(t),'degree':N,'coefficients':{str(n):str(c) for n,c in sorted(got.items())}})
cases=[]
for n in (64,128,256):
 term=F(1);ratio=term
 for m in range(n):term*=F(n-m,(m+1)**3);ratio+=term
 m=0
 while 16*(m+1)**3<=n:m+=1
 assert 1<=m<=n//2
 exact_term=F(factorial(n),factorial(n-m)*factorial(m)**3)
 assert ratio>=exact_term>=8**m
 cases.append({'n':n,'d':3,'gamma':1,'selected_m':m,'complete_ratio':str(ratio),'single_term':str(exact_term),'lower_bound_8_pow_m':str(8**m)})
out={'status':'EXACT_FINITE_IDENTITY_DIAGNOSTICS_OK','at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'angular_cases':len(angular),'matrix_and_semigroup_cases':matrix,'counterexample_ratios':cases,'ordinary_product_noncommutation':{'M(z_squared)':'1/3 z^2','M(z)_squared':'1/4 z^2'},'scope':'Fraction arithmetic only. Complete infinite proofs are in PROOF.md. No actual-source/Bessel computation or native run. Finite diagnostics do not prove a Mellin lower or physical conclusion.'}
b=(json.dumps(out,indent=2)+'\n').encode()
with (R/'EXACT_CHECKS.json').open('xb') as f:f.write(b)
print(b.decode(),end='')
