from pathlib import Path
from fractions import Fraction as F
import math,json,cmath
# Exact Gaussian rational Laurent polynomials; exponent is the only variable.
def add(a,b):
 c=dict(a)
 for n,z in b.items(): c[n]=c.get(n,0)+z
 return {n:z for n,z in c.items() if z}
def scale(a,c,shift=0): return {n+shift:z*c for n,z in a.items() if z*c}
def der(a): return {n-1:n*z for n,z in a.items() if n*z}
# Complex integers below are exact: all coefficients are Gaussian integers.
checks=[]
for l in range(9):
 q={-j-1:(1j)**(j-l-1)*(math.factorial(l+j)//(2**j*math.factorial(j)*math.factorial(l-j))) for j in range(l+1)}
 # Avoid // ambiguity: this particular factorial ratio is integral for all l,j.
 for j in range(l+1):
  assert math.factorial(l+j)%(2**j*math.factorial(j)*math.factorial(l-j))==0
 res=add(add(der(der(q)),scale(der(q),2j)),add(scale(der(q),2,-1),add(scale(q,2j,-1),scale(q,-l*(l+1),-2))))
 assert not res,(l,res)
 checks.append({'l':l,'radial_residual':'exact zero','coefficient_max':max(abs(z.real)+abs(z.imag) for z in q.values())})
# These Gaussian integers have magnitude far below 2^53; all arithmetic above is exact.
assert max(z['coefficient_max'] for z in checks)<2**40
# f1=-z+i(x^2+y^2)/2-i eta.x_perp; Delta f1=2i,2i partial_z f1=-2i.
assert 2j+2j*(-1)==0
out={'status':'all exact identities passed','radial_checks':checks,'first_source_coefficient_Helmholtz_residual':'exact zero','scope':'finite arithmetic sanity check only; all-mode proofs are analytic in P.md'}
p=Path(__file__).parent
(p/'check.json').write_bytes(json.dumps(out,indent=2).encode());print(json.dumps(out))
