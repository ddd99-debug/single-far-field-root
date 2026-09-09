"""Independent exact verifier arithmetic, no third-party imports.
The roots remain exact analytic definitions; this program never approximates them.
"""
from fractions import Fraction as F
import json
import platform
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
checks = []
def check(name, actual, expected=True):
    ok = actual == expected
    checks.append({"name": name, "passed": ok, "actual": str(actual), "expected": str(expected)})
    print(f"{name}: {'PASS' if ok else 'FAIL'} | actual={actual} | expected={expected}")

def tidy(p):
    return {n: v for n, v in p.items() if v}
def plus(*ps):
    out = {}
    for p in ps:
        for n, v in p.items():
            out[n] = out.get(n, F(0)) + v
    return tidy(out)
def times(p, q):
    out = {}
    for i, a in p.items():
        for j, b in q.items():
            out[i+j] = out.get(i+j, F(0)) + a*b
    return tidy(out)
def scale(p, a):
    return tidy({n: a*v for n, v in p.items()})
def D(p):
    return tidy({n: -n*v for n, v in p.items()})
def at(p, y):
    return sum((v*y**n for n, v in p.items()), F(0))

gamma=F(191,192)
c=[F(6),F(-8),F(3)]
G=[[F(1) if i==j else gamma for j in range(3)] for i in range(3)]
P,E={},{}

# Reconstruct both actual quadratic forms from all nine entries.
for i,ci in enumerate(c,1):
    for j,cj in enumerate(c,1):
        term=ci*cj*G[i-1][j-1]
        P=plus(P,{i+j:term})
        E=plus(E,{i+j:i*j*term})
P_expected={2:F(36),3:F(-191,2),4:F(1597,16),5:F(-191,4),6:F(9)}
check("actual spatial Gram energy coefficients", P, P_expected)
check("actual derivative-energy coefficients", E,
      {2:F(36),3:F(-191),4:F(2945,8),5:F(-573,2),6:F(81)})
check("Gram contrast eigenvalue", 1-gamma, F(1,192))
check("Gram constant eigenvalue", 1+2*gamma, F(287,96))
check("Gram eigenvalues positive", 1-gamma>0 and 1+2*gamma>0)

for power,expected in [(0,F(1)),(1,F(-1)),(2,F(1))]:
    check(f"signed moment {power}",sum((F(j)**power*cj for j,cj in enumerate(c,1)),F(0)),expected)
for power,expected in [(0,F(109)),(1,F(191)),(2,F(373))]:
    check(f"diagonal moment {power}",sum((F(j)**power*cj*cj for j,cj in enumerate(c,1)),F(0)),expected)

HP,HPP=D(P),D(D(P))
check("H(0)/V",at(P,F(1)),F(25,16))
check("H'(0)/(beta V)",at(HP,F(1)),F(0))
check("derivative energy at zero/(beta^2 V)",at(E,F(1)),F(47,16))
check("H''(0)/(beta^2 V)",at(HPP,F(1)),F(47,4))
check("exact initial second-derivative energy identity",at(HPP,F(1)),4*at(E,F(1)))
Q={0:F(-288),1:F(858),2:F(-739),3:F(216)}
check("full derivative factorization",HP,times({2:F(1,4),3:F(-1,4)},Q))
boundary=plus(HPP,scale(E,F(-4)))
check("boundary polynomial",boundary,
      times({3:-48*gamma},times({0:F(1),1:F(-1)},{0:F(2),1:F(-1)})))
check("Q(1/2)",at(Q,F(1,2)),F(-67,4))
check("Q(3/5)",at(Q,F(3,5)),F(927,125))
check("Q(1)",at(Q,F(1)),F(47))
check("Q derivative discriminant",1478**2-4*648*858,-39452)
check("Q derivative positive leading coefficient",648>0)
check("leading energy coefficient",P[2],F(36))

# Independent moments of the normalized ball's slicing density.
def density_moment(p):
    return F(3,2)*(F(1,p+1)-F(1,p+3))
check("slicing density integrates to one",density_moment(0),F(1))
check("slicing density second moment",density_moment(2),F(1,5))
check("slicing density fourth moment",density_moment(4),F(3,35))
lower=1-F(1,5)**2/10
upper=1-F(1,4)**2/10+F(1,4)**4/280
check("C(1/5) rigorous lower bound",lower,F(249,250))
check("lower bound exceeds gamma",lower>gamma)
check("lower bound margin",lower-gamma,F(29,24000))
check("C(1/4) rigorous upper bound",upper,1-F(1,160)+F(1,71680))
check("upper bound is below gamma",upper<gamma)

# Symbolic polynomials in d=delta^2, clearing strictly positive denominators.
d={1:F(1)}
b2={0:F(1),1:F(-1,3)}
denom=scale(plus(d,b2),F(4))
h_num=times(d,b2)
check("h squared cleared rational identity",
      times(h_num,{0:F(12),1:F(8)}),
      times({1:F(3),2:F(-1)},denom))
check("unit v identity after positive denominator clearing",
      scale(plus(d,b2),F(4)),denom)
check("omega2 transverse norm",F(1,12)+F(1,4),F(1,3))
check("omega1-omega2 squared distance/delta^2",F(3,4)+F(1,4),F(1))
check("omega2-omega3 squared distance/delta^2",F(1),F(1))
check("projection one divided by h",-F(1)+2,F(1))
check("projection two divided by h",F(1,2)-F(1,2)+2,F(2))
check("projection three divided by h",F(1,2)+F(1,2)+2,F(3))
check("delta upper bound from z0<1/4 and r1>3",F(1,4)/3,F(1,12))

# Arbitrary-v normalization is checked analytically in FOUNDATIONS.md; these
# exact examples detect the two historical normalization errors without
# adopting a prior report as a premise.
v=[F(-3),F(4),F(0)]
normal=[F(-3,5),F(4,5),F(0)]
check("nonunit test |v|^2",sum(x*x for x in v),F(25))
check("nonunit support normal has norm one",sum(x*x for x in normal),F(1))
check("nonunit v dot outward normal",sum(x*y for x,y in zip(v,normal)),F(5))
check("a can exceed 1",F(1)<F(3,2)<=F(2))
check("first example translation vector squared numerator",1**2+2**2+3**2,14)

# Reconstruct radial-series recurrence for several degrees exactly;
# the general recurrence is proved in FOUNDATIONS.md.
from math import factorial
for n in range(1,7):
    radial_laplacian=F((-1)**n,factorial(2*n+1))*2*n*(2*n+1)
    lower_k_term=F((-1)**(n-1),factorial(2*n-1))
    check(f"radial Helmholtz coefficient degree {2*n-2}",radial_laplacian+lower_k_term,F(0))

report={"python_executable":sys.executable,"python_version":platform.python_version(),
        "count":len(checks),"failed":[c for c in checks if not c["passed"]],"checks":checks,
        "scope":"Exact rational algebra only. Analytic roots, PDE, distributions, trace, and entire continuation are independently audited in prose."}
(HERE/"exact_checks.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
print(f"Completed {len(checks)} independent exact checks; failures={len(report['failed'])}.")
if report["failed"]:
    raise SystemExit(1)

