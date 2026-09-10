"""Exact finite adversarial checks; the whole-ray proof is analytic in AUTHOR_REVIEW.md."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent
tau=F(5,4);d=F(3,2);b=F(7,6);N=32
rows=[]
for q in (F(1,4),F(1,2),F(3,4)):
 eta=(1+q)/2
 germ=[]
 for n in range(1,81):
  u=(-q)**n;alpha=1+u;ratio=-d/(n*alpha)
  integral=-d*(1-eta**n)/n
  remainder=ratio-integral
  assert alpha>0
  assert remainder==d*u/(n*(1+u))-d*eta**n/n
  assert abs(remainder)<=(d/(1-q)+d)*eta**n
  assert abs(u)<=eta**n
  germ.append({"n":n,"ratio_numerator":str(ratio.numerator),"ratio_denominator":str(ratio.denominator),
               "remainder_numerator":str(remainder.numerator),"remainder_denominator":str(remainder.denominator)})
 A=[F(1)]+[tau**n*(1+(-q)**n)/factorial(n)**3 for n in range(1,N+1)]
 W=[F(0)]+[-d*tau**n/(n*factorial(n)**3) for n in range(1,N+1)]
 V=[F(0),F(0)]+[A[n]/((n+1)*(n+2)) for n in range(N+1)]
 assert all(V[n+2]*(n+1)*(n+2)==A[n] for n in range(N+1))
 M=[];R=[]
 for k in range(N+1):
  mk=F(0) if k==0 else sum((b**(k-1-j)/factorial(k-1-j)*((-1)**j-(-1)**(k-1-j))*W[j] for j in range(k)),F(0))
  rk=sum((b**(k-j)/factorial(k-j)*((-1)**j+(-1)**(k-j))*A[j] for j in range(k+1)),F(0))
  M.append(mk);R.append(rk)
 assert M[2]==2*d*tau and R[0]==2
 assert all(M[k]==R[k]==0 for k in range(1,N+1,2))
 # Independent formal-torus constant term: finite Fourier coefficients, not a sampled integral.
 torus=[]
 for degree in range(13):
  val=F(0)
  for j in range(degree+1):
   for k in range(degree-j+1):
    ell=degree-j-k
    if j-ell==0 and k-ell==0:val+=F((-1)**ell,factorial(j)*factorial(k)*factorial(ell))
  expected=F((-1)**(degree//3),factorial(degree//3)**3) if degree%3==0 else F(0)
  assert val==expected
  torus.append(str(val))
 rows.append({"q":str(q),"eta_equal_exp_minus_cutoff":str(eta),"germ_cases":germ,
              "M_coefficients":[str(x) for x in M],"R_coefficients":[str(x) for x in R],
              "formal_torus_coefficients_by_total_degree":torus})
report={"scope":"Finite exact rational diagnostic only; no finite check proves the entire estimates, asymptotic limits or actual physical source claim.",
        "source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "tau":str(tau),"d":str(d),"b":str(b),"degree":N,"rows":rows,
        "germ_cases":240,"V_second_derivative_cases":99,"evenness_cases":96,
        "formal_torus_cases":39,"mathematical_source_unmodified":True}
with(D/"EXACT_OUTPUT.json").open("x",encoding="utf-8",newline="\n")as f:json.dump(report,f,indent=2);f.write("\n")
print(json.dumps({k:v for k,v in report.items() if k!="rows"},indent=2))

