from fractions import Fraction as F
from math import comb
import json
# Exponents: X,Y,K,kappa,m,B,S; S^2=3. Exact rational polynomial ring.
Z=(0,)*7
def c(q): return {Z:F(q)} if q else {}
def var(i):
 a=list(Z);a[i]=1;return {tuple(a):F(1)}
def add(*polys):
 out={}
 for p in polys:
  for a,q in p.items():out[a]=out.get(a,F(0))+q
 return {a:q for a,q in out.items() if q}
def scale(p,q):return {a:v*F(q) for a,v in p.items() if v*q}
def mul(p,q):
 out={}
 for a,v in p.items():
  for b,w in q.items():
   ex=[a[i]+b[i] for i in range(7)]
   co=v*w*3**(ex[6]//2);ex[6]%=2
   ex=tuple(ex);out[ex]=out.get(ex,F(0))+co
 return {a:q for a,q in out.items() if q}
def power(p,n):
 out=c(1)
 for j in range(n):out=mul(out,p)
 return out
def sub(p,q):return add(p,scale(q,-1))
def deriv(p,i):
 out={}
 for a,v in p.items():
  if a[i]:
   ex=list(a);factor=ex[i];ex[i]-=1
   out[tuple(ex)]=v*factor
 return out
def lap(p):return add(deriv(deriv(p,0),0),deriv(deriv(p,1),1))
X,Y,K,kap,m,B,S=[var(i) for i in range(7)]
def H(n):
 out={}
 for j in range((n-1)//2+1):
  a=list(Z);a[0]=n-(2*j+1);a[1]=2*j+1
  out[tuple(a)]=F((-1)**j*comb(n,2*j+1))
 return out
def ray(p):
 out={}
 for a,v in p.items():
  ex=list(a); sy=ex[1]+ex[6]
  co=v*F(1,2**(ex[0]+ex[1]))*3**(sy//2)
  ex[0]=ex[1]=0;ex[6]=sy%2
  ex=tuple(ex);out[ex]=out.get(ex,F(0))+co
 return {a:q for a,q in out.items() if q}
r2=add(power(X,2),power(Y,2))
Lm=mul(power(kap,2),sub(c(F(1,4)),power(m,2)))
D=scale(mul(power(kap,3),S),F(-7,256))
V6=mul(B,H(6)); V7=mul(S,H(7))
V8=scale(mul(mul(add(K,Lm),B),mul(r2,H(6))),F(-1,28))
W9=add(scale(mul(mul(add(K,Lm),S),mul(r2,H(7))),F(-1,32)),
 scale(mul(mul(mul(kap,Lm),B),add(scale(mul(r2,H(7)),F(1,32)),scale(mul(power(r2,2),H(5)),F(1,56)))),-1))
checks={}
checks['V8_pde']=add(lap(V8),mul(add(K,Lm),V6))
checks['V9_pde']=add(lap(W9),mul(add(K,Lm),V7),scale(mul(mul(kap,Lm),mul(X,V6)),2))
checks['V7_ray']=sub(ray(V7),c(F(3,2)))
T9=scale(sub(K,scale(power(kap,2),F(35,4))),F(-3,32))
eq=add(ray(W9),scale(mul(D,B),6),scale(T9,-1))
coefB={};const={}
for ex,q in eq.items():
 if ex[5]==1:
  ee=list(ex);ee[5]=0;coefB[tuple(ee)]=q
 elif ex[5]==0: const[ex]=q
 else:raise AssertionError('not linear in B')
num=scale(add(K,mul(power(kap,2),sub(power(m,2),c(F(71,4))))),7)
den=mul(mul(power(kap,3),S),sub(c(F(99,4)),power(m,2)))
checks['B_formula_cleared']=add(mul(coefB,num),mul(const,den))
assert all(not value for value in checks.values()),checks
print(json.dumps({'status':'EXACT_STANDARD_LIBRARY_FINITE_POLYNOMIAL_IDENTITIES',
 'checks':{name:len(value) for name,value in checks.items()},
 'B_formula':'7*(K+kappa^2*(m^2-71/4))/(kappa^3*sqrt(3)*(99/4-m^2))',
 'm2_denominator_factor':'83/4','m4_denominator_factor':'35/4',
 'scope':'Finite normal degrees only; not local convergence or physical correction'},indent=2))
