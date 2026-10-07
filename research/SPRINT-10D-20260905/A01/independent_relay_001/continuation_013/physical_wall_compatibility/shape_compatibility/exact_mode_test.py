"""Exact rational spherical transfer tests; no old imports or bytecode writes."""
from fractions import Fraction as F
from math import factorial, log10
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent

def coeff(ell, j):
    return F(factorial(ell+j)*factorial(2*j),
             factorial(ell-j)*4**j*factorial(j)**2)

def qpoly(ell, z):
    return sum((coeff(ell,j)/z**(2*j) for j in range(ell+1)), F(0))

def frac_text(x):
    return f"{x.numerator}/{x.denominator}"

def exact_hankel_poly_modulus(ell, z):
    real, imag = F(0), F(0)
    for m in range(ell+1):
        v=F(factorial(ell+m), factorial(m)*factorial(ell-m)*2**m)/z**m
        if m%4 == 0: real += v
        elif m%4 == 1: imag += v
        elif m%4 == 2: real -= v
        else: imag -= v
    return real**2+imag**2

rows=[]
assertions=0
for ell in range(81):
    qa,qb=qpoly(ell,F(1)),qpoly(ell,F(2))
    for z,qval in ((F(1),qa),(F(2),qb)):
        assert exact_hankel_poly_modulus(ell,z)==qval
        assertions+=1
        for j in range(ell):
            ratio=F((2*j+1)*(ell-j)*(ell+j+1),2*(j+1))
            assert coeff(ell,j+1)==coeff(ell,j)*ratio
            assertions+=1
        factor=sum((F(2*z*z,ell+1)**m/factorial(m)
                    for m in range(ell+1)),F(0))
        assert qval<=coeff(ell,ell)*z**(-2*ell)*factor
        assertions+=1
    tau2=F(1,4)*qb/qa
    low=F(1,2)**(2*ell+2)
    finite_exp=sum((F(8,ell+1)**m/factorial(m)
                    for m in range(ell+1)),F(0))
    assert low<=tau2<=low*finite_exp
    assertions+=2
    if ell%2==0 and ell>=2:
        n=ell//2
        g2=F(1,2)**(2*n)
        inverse2=g2/tau2
        assert inverse2>=g2/(low*finite_exp)
        assertions+=1
        if n in (1,2,5,10,20,40):
            rows.append({"ell":ell,"tau_abs_squared_exact":frac_text(tau2),
                         "target_coefficient_squared_exact":frac_text(g2),
                         "inverse_coefficient_squared_exact":frac_text(inverse2),
                         "inverse_coefficient_log10_abs_diagnostic":
                         (log10(inverse2.numerator)-log10(inverse2.denominator))/2})

# Exact polynomial cancellation behind the local q-zero countertest.
assert F(2)+(-F(1,3)*6)==0
assertions+=1
result={"arithmetic":"fractions.Fraction; exact assertions",
        "normalized_radii":{"ka":1,"kR":2,"a_over_R":"1/2"},
        "degrees_checked":[0,80],"assertions_passed":assertions,
        "exact_claim_scope":"Finite identities/bounds only. All-degree nonrange result is proved in STATEMENT_AND_PROOF.md.",
        "diagnostic_scope":"log10 columns are floating diagnostic displays only.",
        "selected_rows":rows}
out=ROOT/"EXACT_MODE_OUTPUT.json"
out.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps({"assertions_passed":assertions,"output":str(out),
                  "selected_log10_inverse_abs":
                  [[r['ell'],r['inverse_coefficient_log10_abs_diagnostic']] for r in rows]},indent=2))
