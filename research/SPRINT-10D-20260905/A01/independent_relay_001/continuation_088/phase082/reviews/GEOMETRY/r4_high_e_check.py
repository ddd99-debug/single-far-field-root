"""Independent exact polynomial and rational checks; no floating PDE solve."""
from fractions import Fraction as Q
import json

def add(p,q):
    r=p.copy()
    for m,c in q.items(): r[m]=r.get(m,0)+c
    return {m:c for m,c in r.items() if c}
def neg(p): return {m:-c for m,c in p.items()}
def sub(p,q): return add(p,neg(q))
def mul(p,q):
    r={}
    for (i,j),c in p.items():
        for (l,m),d in q.items():
            n=(i+l,j+m); r[n]=r.get(n,0)+c*d
    return {m:c for m,c in r.items() if c}
def scale(c,p): return {m:c*v for m,v in p.items() if c*v}
def power(p,n):
    r={(0,0):1}
    for _ in range(n): r=mul(r,p)
    return r
a={(1,0):1}; b={(0,1):1}; one={(0,0):1}
real_a=sub(power(a,3),scale(15,a)); imag_a=sub(scale(6,power(a,2)),scale(15,one))
real_b=sub(power(b,3),scale(15,b)); imag_b=sub(scale(6,power(b,2)),scale(15,one))
imag_product=sub(mul(imag_b,real_a),mul(real_b,imag_a))
ab=mul(a,b); gap=sub(b,a)
bracket=sub(add(add(scale(6,power(ab,2)),scale(45,ab)),scale(225,one)),scale(15,power(gap,2)))
factorized=neg(mul(gap,bracket))
assert imag_product == factorized
checks={
    "h3_imaginary_product_identity": imag_product == factorized,
    "L_squared_above_15_using_pi_gt_3": Q(6)**2 > 15,
    "s_below_5_using_pi_lt_22_over_7": 40*Q(44,7)**2-375 < 35**2,
    "b_below_299_over_42": Q(44,7)+Q(5,6) == Q(299,42),
    "degree_seven_cutoff": Q(299,42)**2 < 7*8,
}
assert all(checks.values())
print(json.dumps({"scope":"Independent symbolic/rational check of the l=3 shell calibration; pi bounds are explicit premises 3<pi<22/7", "checks": checks, "factorization_coefficients":{str(m):c for m,c in sorted(factorized.items())},"all_pass":True},indent=2))
