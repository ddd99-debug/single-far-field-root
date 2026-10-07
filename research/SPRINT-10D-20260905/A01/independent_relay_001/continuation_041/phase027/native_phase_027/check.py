from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json
def b(l,j):
 return F(factorial(l+j),2**j*factorial(j)*factorial(l-j)) if 0<=j<=l else F(0)
rows=[]
for l in range(21):
 ok=all(b(l,j+1)==F((l-j)*(l+j+1),2*(j+1))*b(l,j) for j in range(l))
 rev=all(b(l,l-m)/b(l,l)<=F(1,factorial(m)) for m in range(l+1))
 rows.append({'l':l,'radial_recursion_exact':ok,'reverse_coefficient_bound_exact':rev})
# Eliminating Y from A X+B Y=-1 and Abar/X+Bbar/Y=-1:
# Abar*(1+A X)-B Bbar X+X*(1+A X)=0.
# Coefficients are [Abar, 1+A Abar-B Bbar, A]. Check algebra with
# arbitrary Gaussian-rational values and X, with nonzero denominators.
def mul(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def add(z,w):return(z[0]+w[0],z[1]+w[1])
def neg(z):return(-z[0],-z[1])
def conj(z):return(z[0],-z[1])
one=(F(1),F(0))
A=(F(2,3),F(1,5));B=(F(-3,7),F(4,9));X=(F(5,11),F(-2,13))
C=add(add(one,mul(A,conj(A))),neg(mul(B,conj(B))))
left=add(add(mul(conj(A),add(one,mul(A,X))),neg(mul(mul(B,conj(B)),X))),mul(X,add(one,mul(A,X))))
right=add(add(conj(A),mul(C,X)),mul(A,mul(X,X)))
out={'scope':'finite exact diagnostics only; full-degree theorem proved in P.md; no interval or nonlinear existence claim','radial':rows,'two_source_elimination_exact':left==right,'all_checks':all(x['radial_recursion_exact'] and x['reverse_coefficient_bound_exact'] for x in rows) and left==right}
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
(p/'check.json').write_bytes(json.dumps(out,indent=2).encode())
print(json.dumps(out,indent=2))
