"""Exact polynomial and rational checks for high-E radial seed. No guessed PDE output."""
from fractions import Fraction as Q
from pathlib import Path
import json

# Polynomials in A,B; coefficient dictionaries (degreeA,degreeB)->integer.
def add(p,q):
    r=p.copy()
    for m,v in q.items(): r[m]=r.get(m,0)+v
    return {m:v for m,v in r.items() if v}
def scale(p,c): return {m:v*c for m,v in p.items() if v*c}
def mul(p,q):
    r={}
    for (i,j),v in p.items():
        for (u,w),z in q.items(): r[i+u,j+w]=r.get((i+u,j+w),0)+v*z
    return {m:v for m,v in r.items() if v}
Are={(3,0):1,(1,0):-15}; Aim={(2,0):6,(0,0):-15}
Bre={(0,3):1,(0,1):-15}; Bim={(0,2):6,(0,0):-15}
imag=add(mul(Bim,Are),scale(mul(Bre,Aim),-1))
gap={(0,1):1,(1,0):-1}
bracket=add({(2,2):6,(1,1):45,(0,0):225},scale(mul(gap,gap),-15))
factor=scale(mul(gap,bracket),-1)
assert imag==factor

# Bounds rely only on classical exact 3<pi<22/7.
pi_upper=Q(22,7)
assert pi_upper**2<10
L_lower=Q(6); L_upper=2*pi_upper
discriminant_lower=40*L_lower**2-375
discriminant_upper=40*L_upper**2-375
assert discriminant_lower>225 and discriminant_upper<1225
s_upper=Q(5)
A_upper=s_upper/L_lower
B_upper=L_upper+A_upper
assert B_upper==Q(299,42) and B_upper**2<56

# In s=(-15+D)/4, D²=40L²-375, the residual
# 16*(2s²+15s+75-5L²)=2D²+750-80L² is identically zero.
assert 2*(-375)+750==0 and 2*40-80==0

result={
 "scope":"exact algebra only; high-E auxiliary seed, not original-plane coincidence",
 "h3_imaginary_product_polynomial":{str(k):v for k,v in sorted(imag.items())},
 "factorization_checked":True,
 "s_quadratic_checked_mod_discriminant":True,
 "bounds":{"discriminant_lower":str(discriminant_lower),
           "discriminant_upper":str(discriminant_upper),
           "s_upper":"5","A_upper":str(A_upper),
           "B_upper":str(B_upper),"B_squared_upper":str(B_upper**2),
           "all_degrees_ell_ge_7_excluded_by_56":True},
 "mathematical_interpretation":"h3 endpoint determinant vanishes; degree 0 plus seven degree 3 modes yield dim(E)>=8; no claim E is exhausted",
 "nonnested_candidate_gap":{"rectangle_second_eigenvalue_lower_minus_potential":str(Q(5*9,36)-Q(1,100)),
       "greater_than_1":Q(5*9,36)-Q(1,100)>1,
       "status":"independent exact bound for proposed follow-through, not a full torus theorem"}
}
Path(__file__).with_name("exact_high_e_checks.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2))
