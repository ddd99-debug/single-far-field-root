"""Finite exact diagnostics only; the all-index theorem is proved in PROOF.md."""
from fractions import Fraction as F
from math import factorial,comb
from pathlib import Path
import hashlib,json
D=Path(__file__).resolve().parent
def trim(a):
 a=list(a)
 while len(a)>1 and a[-1]==0:a.pop()
 return a
def add(a,b):
 c=[F(0)]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]+=x
 for i,x in enumerate(b):c[i]+=x
 return trim(c)
def mul(a,b):
 c=[F(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return trim(c)
def power(a,k):
 ans=[F(1)]
 for _ in range(k):ans=mul(ans,a)
 return ans
def shift(a,b):
 out=[F(0)]
 for h,p in enumerate(a):out=add(out,[p*comb(h,k)*b**(h-k) for k in range(h+1)])
 return trim(out)
def divmod_poly(a,b):
 a=trim(a);q=[F(0)]*max(1,len(a)-len(b)+1)
 while len(a)>=len(b) and any(a):
  k=len(a)-len(b);v=a[-1]/b[-1];q[k]=v
  a=add(a,[F(0)]*k+[-v*x for x in b])
 return trim(q),trim(a)
def rising(n,k):
 out=F(1)
 for j in range(k):out*=n+j
 return out
def value(a,n):return sum((x*n**j for j,x in enumerate(a)),F(0))
# Expansion of rational factor at n=infinity: coefficients of x^k after x=1/n.
def inv_series(a,N):
 assert a[0]==1
 out=[F(1)]+[F(0)]*N
 for n in range(1,N+1):out[n]=-sum(a[j]*out[n-j] for j in range(1,min(n,len(a)-1)+1))
 return out
factor_cases=[]
for s in range(1,11):
 for n in range(1,21):
  left=rising(F(n)+F(1,2),s)/rising(F(n+1),2*s)**3
  right=F(1)
  for j in range(1,s+1):right*=1-F(1,2*(n+j))
  right/=rising(F(n+1),s)**2*rising(F(n+s+1),s)**3
  assert left==right
  assert left>0 and left<=F(factorial(s),factorial(2*s)**3)
  factor_cases.append({"s":s,"n":n,"value":str(left)})
polynomials=[
 [F(1)], [F(0)]*5+[F(1)],
 [F(2),F(0),F(-3)]+[F(0)]*4+[F(1)],
 [F(1),F(-2)]+[F(0)]*10+[F(1)]
]
boundary=[]
for pi,P in enumerate(polynomials):
 m=len(P)-1
 for s in range(1,7):
  num=[F(1)];den=[F(1)]
  nr=[F(1)];dr=[F(1)]
  for j in range(s):
   num=mul(num,[F(j)+F(1,2),F(1)])
   nr=mul(nr,[F(1),F(j)+F(1,2)])
  for j in range(1,2*s+1):
   den=mul(den,power([F(j),F(1)],3))
   dr=mul(dr,power([F(1),F(j)],3))
  top=mul(shift(P,F(2*s)),num)
  quotient,remainder=divmod_poly(top,den)
  inv=inv_series(dr,m)
  ser=mul(nr,inv)[:m+1]
  # r_s(n)=n^(-5s) sum ser[k]n^-k, so R_s^(j)(0)=ser[j+1-5s].
  jets=[F(0)]*(m+1)
  for j in range(m+1):
   if j+1>=5*s:jets[j]=ser[j+1-5*s]
  Q=[F(0)]
  for h,p in enumerate(P):
   for k in range(h):
    Ljet=sum(F(comb(k,j))*(2*s)**(k-j)*jets[j] for j in range(k+1))
    term=shift([F(0)]*(h-1-k)+[p*Ljet],F(2*s))
    Q=add(Q,term)
  assert Q==quotient,(pi,s,Q,quotient)
  if 5*s>m:assert Q==[F(0)]
  else:assert len(Q)-1<=m-5*s
  for n in (1,3,11):
   assert value(top,n)==value(Q,n)*value(den,n)+value(remainder,n)
  boundary.append({"polynomial_id":pi,"P":[str(x)for x in P],"s":s,
                   "exact_boundary_polynomial":[str(x)for x in Q],
                   "proper_remainder_degree":len(remainder)-1})
assert [r for r in boundary if r["polynomial_id"]==1 and r["s"]==1][0]["exact_boundary_polynomial"]==["1"]
report={"kind":"FINITE_EXACT_RATIONAL_DIAGNOSTIC_ONLY",
 "source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 "factor_cases":factor_cases,"boundary_cases":boundary,
 "counts":{"rational_factorization_and_positive_bound":len(factor_cases),"independent_polynomial_long_division_vs_boundary_jets":len(boundary)},
 "scope":"No finite test certifies the infinite angular sum, L1 estimates, compact convergence or all-cutoff Mellin closure."}
with(D/"EXACT_OUTPUT.json").open("x",encoding="utf-8",newline="\n")as f:json.dump(report,f,indent=2);f.write("\n")
print(json.dumps({"counts":report["counts"],"source_sha256":report["source_sha256"],"scope":report["scope"]},indent=2))

