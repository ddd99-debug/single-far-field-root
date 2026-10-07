"""Small exact rational checks; no scattering solve, scan, or physical root."""
from fractions import Fraction as F
from pathlib import Path
import json

def add(p, q):
    r = [F(0)] * max(len(p), len(q))
    for n, x in enumerate(p): r[n] += x
    for n, x in enumerate(q): r[n] += x
    return r

def mul(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q): r[i+j] += x*y
    return r

def integral(p):
    return sum((2*x/F(n+1) for n, x in enumerate(p) if n % 2 == 0), F(0))

P2 = [F(-1,2), F(0), F(3,2)]
P3 = [F(0), F(-3,2), F(0), F(5,2)]
h = add(P2, P3)
centering_integral = integral(mul([F(0), F(1)], mul(h,h)))
assert centering_integral == F(12,35)
assert F(9,2)*centering_integral == F(54,35)
rho = F(1,10**18)
qp = F(105,1000)
den = F(1,10)*F(5,16)*(1-F(1001,1000)*rho)
Rtail = (4+4*F(21,800)*qp**3)/den
Stail = 16*rho/den
assert Rtail < 130
assert Stail < 600*rho
Qre = F(16,5)*(3*F(21,800)*qp**3+qp**2+qp**4+qp**6)
# v in [1/20,3/20], |u|<=9/100: |u|/v<=1.8 and (u²+v²)/v<1.
extended_tail = (Qre*(1+F(18,10)*rho)+F(512,10)*rho+F(84,100)*rho*qp**3)/(1-2*rho)
assert extended_tail < F(1,20)
out = {
    "scope": "Exact rational algebra and kinematic centering test only; no physical state computed",
    "centering_integral_for_P2_plus_P3": str(centering_integral),
    "minus_a_times_ell_acceleration": str(F(9,2)*centering_integral),
    "R_tail_upper_exact": str(Rtail),
    "R_tail_less_than_130": True,
    "S_tail_upper_exact": str(Stail),
    "S_tail_less_than_600rho": True,
    "extended_seed_tail_upper_exact": str(extended_tail),
    "extended_seed_tail_less_than_one_twentieth": True,
    "new_scattering_solves": 0,
    "old_certificate_replays": 0,
    "optimization_or_scan": 0,
}
dest = Path(__file__).resolve().parent / "EXACT_CHECKS.json"
dest.write_text(json.dumps(out, indent=2)+"\n", encoding="utf-8")
print(json.dumps(out, indent=2))
