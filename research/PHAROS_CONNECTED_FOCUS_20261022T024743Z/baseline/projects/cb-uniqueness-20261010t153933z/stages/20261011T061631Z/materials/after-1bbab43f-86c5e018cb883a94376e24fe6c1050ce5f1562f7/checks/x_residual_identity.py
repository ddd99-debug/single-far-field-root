"""Exact polynomial certificates for the clean-block S_q background.

Standard library only. Coefficients of q are rational; zero coefficient
arrays certify polynomial identities. This is not a full PDE, convergence,
or uniqueness verification.
"""
from fractions import Fraction as F
from itertools import zip_longest
from pathlib import Path
import json

def poly(*xs):
    out=list(map(F,xs))
    while out and out[-1]==0: out.pop()
    return tuple(out)
def add(a,b):
    return poly(*(x+y for x,y in zip_longest(a,b,fillvalue=F(0))))
def neg(a): return tuple(-x for x in a)
def sub(a,b): return add(a,neg(b))
def scale(c,a): return poly(*(F(c)*x for x in a))
def mul(a,b):
    if not a or not b: return ()
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return poly(*out)

q=poly(0,1)
U=mul(poly(1,1),poly(2,1))
Q=mul(poly(4,1),poly(5,1))
den=scale(16,mul(poly(3,1),U))

# After eta^2=1 and a2=eta*a1-kappa^3*zeta*b/8, put every
# term of S_q's constant coefficient over den=16(q+3)U.
# Coefficients are separated in the independent parameters
# a1/(eta*zeta), kappa*k^2, kappa^3*b, and kappa^3.
a1_numerator=scale(24,mul(q,sub(mul(Q,poly(5,3)),mul(U,poly(13,3)))))
a1_target=scale(48,mul(q,poly(37,30,5)))
b_numerator=mul(q,add(neg(mul(Q,poly(5,3))),scale(3,mul(poly(7,1),U))))
b_target=scale(-2,mul(q,poly(29,18,1)))
k2_numerator=scale(-6,q)
curvature_numerator=scale(2,mul(q,poly(-7,6,1)))

residuals={
    "S_constant_a1_coefficient":sub(a1_numerator,a1_target),
    "S_constant_b_coefficient":sub(b_numerator,b_target),
    "adjacent_T_difference":sub(sub(Q,U),scale(6,poly(3,1))),
}
assert all(not v for v in residuals.values())

def infinity_limit(num,denom):
    if len(num)<len(denom): return F(0)
    if len(num)==len(denom): return num[-1]/denom[-1]
    raise AssertionError("Unexpected growth")
limits={
    "a1_over_eta_zeta":infinity_limit(a1_numerator,den),
    "kappa_k_squared":infinity_limit(k2_numerator,den),
    "kappa_cubed_b":infinity_limit(b_numerator,den),
    "kappa_cubed":infinity_limit(curvature_numerator,den),
}
assert limits=={"a1_over_eta_zeta":F(15),"kappa_k_squared":F(0),
               "kappa_cubed_b":F(-1,8),"kappa_cubed":F(1,8)}

# Reproducible rational diagnostics for the original uncombined formula,
# including both eta signs. The all-q s_q certificate is above, not inferred
# from these sample evaluations.
diagnostics=[]
for eta in (-1,1):
    for qv in (3,6,9,12):
        qv=F(qv); kap=F(5,4); kv=F(7,5); bv=F(11,16)
        zeta=F(4,7); av=F(2,9); av2=eta*av-kap**3*zeta*bv/8
        uv=(qv+1)*(qv+2); qq=(qv+4)*(qv+5)
        lam=-kap**2*bv*uv
        r2=3*eta*zeta*kap**2*qv*(qv+7)/(128*uv*qq)
        r1=(-kap*qv*(3*qv+5)*(av+eta*av2/2)/(8*uv)
            -eta*zeta*kap**2*qv*(-6*kv**2+2*kap**2*(qv*qv+6*qv-7))/(128*uv*qq)
            +3*kap*qv*av*(3*qv+13)/(16*qq))
        pref=-8*qq/(eta*kap*zeta*(qv+3))
        constant=pref*(r2*lam+r1)
        target=(3*av*qv*(5*qv*qv+30*qv+37)/(eta*zeta*(qv+3)*uv)
                -kap*qv*(3*kv*kv+kap**2*((bv-1)*qv*qv+(18*bv-6)*qv+29*bv+7))/(8*(qv+3)*uv))
        coeff=pref*r2
        coeff_target=-3*kap*qv*(qv+7)/(16*uv*(qv+3))
        assert constant==target and coeff==coeff_target
        diagnostics.append({"eta":eta,"q":int(qv),"constant_equal":True,"L_coefficient_equal":True})

result={
 "kind":"EXACT_RATIONAL_POLYNOMIAL_COEFFICIENT_CHECK",
 "scope":"Algebra of proposed S_q background and adjacent T difference; not complete PDE or convergence verification",
 "assumptions":"eta=+/-1; nonzero denominators; a2=eta*a1-kappa^3*zeta*b/8. Formal independent-parameter checks do not require a numerical wall geometry.",
 "zero_polynomial_certificates":{k:[str(x) for x in v] for k,v in residuals.items()},
 "constant_term_infinity_limit_coefficients":{k:str(v) for k,v in limits.items()},
 "finite_diagnostics":diagnostics,
 "all_passed":True
}
destination=Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps({"all_passed":True,"polynomial_identities":len(residuals),"finite_diagnostics":len(diagnostics),"output":str(destination)}))
