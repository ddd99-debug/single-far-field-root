"""Exact rational check of the new Beta formula, never an asymptotic fit."""
from pathlib import Path
from fractions import Fraction as F
from math import comb,factorial
import json,hashlib,datetime
R=Path(__file__).resolve().parent
def bary(n,j,t):
 xs=[(n+2*h+1)*(n+2*h+2) for h in range(j+1)];ans=F(0)
 for h,x in enumerate(xs):
  den=1
  for k,y in enumerate(xs):
   if k!=h:den*=x-y
  ans+=t**(n+2*h+2)/den
 return ans
def beta(n,j,t):
 integral=F(0)
 for a in range(j):
  for b in range(j):
   integral+=F((-1)**(a+b)*comb(j-1,a)*comb(j-1,b))*t**(2*b)/F(2*n+5+2*a+2*b,2)
 return F((-1)**j,4**j*factorial(j)*factorial(j-1))*t**(n+2)*(1-t*t)*integral
cases=[]
for t in (F(1,2),F(2,3),F(1)):
 for n in range(21):
  for j in range(1,10):
   a=bary(n,j,t);b=beta(n,j,t);assert a==b
   cases.append({'t':str(t),'n':n,'j':j,'exact_value':str(a)})
low=[]
for t in (F(1,2),F(2,3)):
 for N in range(4):
  vals={str(N-2*j):str(F(factorial(N),factorial(N-2*j))*bary(N-2*j,j,t)) for j in range(N//2+1)}
  low.append({'t':str(t),'N':N,'coefficients':vals})
 assert 2*bary(0,1,t)==(t**4-t*t)/5
 assert 6*bary(1,1,t)==F(3,7)*(t**5-t**3)
out={'status':'EXACT_BETA_IDENTITY_CHECKS_OK','at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'cases':cases,'low_modes':low,'arithmetic':'stdlib Fraction and integers only','scope':'567 finite exact divided-difference/Beta identities and8 low-mode cases. Not a proof of the infinite formula or any asymptotic, native verifier, physical source calculation or numerical fit.'}
b=(json.dumps(out,indent=2)+'\n').encode()
with (R/'EXACT_CHECKS.json').open('xb') as f:f.write(b)
print(b.decode(),end='')
