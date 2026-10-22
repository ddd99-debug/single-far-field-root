"""Exact rational checks for the proposed C158 uniform transfer lemma.

This is an arithmetic companion to C158_TRANSFER_DERIVATION.md, not a
physical nonzero certificate or a formal proof of the PDE estimates.
All computations use Python integers and fractions.Fraction; no floats.
"""

from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json


def fraction_string(q):
    return str(q.numerator) + "/" + str(q.denominator)


checks = []


def record(name, condition, **values):
    if not condition:
        raise AssertionError(name)
    checks.append({
        "name": name,
        "passed": True,
        **{
            key: fraction_string(value) if isinstance(value, F) else value
            for key, value in values.items()
        },
    })


def atan_interval(x, terms=12):
    """Strict alternating-series enclosure of atan(x), 0<x<1."""
    assert F(0) < x < F(1)
    total = sum(
        ((-1) ** j * x ** (2 * j + 1) / F(2 * j + 1)
         for j in range(terms)),
        F(0),
    )
    next_term = x ** (2 * terms + 1) / F(2 * terms + 1)
    return (total, total + next_term) if terms % 2 == 0 else (total - next_term, total)


# Machin's exact identity: pi = 16 atan(1/5) - 4 atan(1/239).
l5, u5 = atan_interval(F(1, 5))
l239, u239 = atan_interval(F(1, 239))
pi_lower = 16 * l5 - 4 * u239
pi_upper = 16 * u5 - 4 * l239
record("pi>3 from Machin enclosure", pi_lower > 3)
record("pi<22/7 from Machin enclosure", pi_upper < F(22, 7))

p = F(393, 500)  # 0.786, strict lower bound for r_star.
q = F(89, 100)   # 0.89, strict upper bound for R.
j_upper = F(9, 10)
record(
    "r_star>393/500",
    5 > (1 + 2 * p**2)**2,
    squared_gap=5 - (1 + 2 * p**2)**2,
)
record(
    "R<89/100",
    (3 + 2 * q**2)**2 > 21,
    squared_gap=(3 + 2 * q**2)**2 - 21,
)
record(
    "radial surface Jacobian <9/10",
    q**3 / p < j_upper,
    rational_upper=q**3 / p,
    gap=j_upper - q**3 / p,
)

rho_upper = F(5, 6)
z_lower = F(943, 1000)
separation = F(53, 1000)
a = separation**2
b = F(37, 25)
record(
    "Z>943/1000 for every x on Sigma and rho<=5/6",
    p / rho_upper > z_lower,
    lower=p / rho_upper,
    gap=p / rho_upper - z_lower,
)
record(
    "Z-r>53/1000",
    z_lower - q == separation and separation > 0,
    lower=separation,
)
record(
    "2 Z r>37/25",
    2 * z_lower * p > b,
    lower=2 * z_lower * p,
    gap=2 * z_lower * p - b,
)

log_argument = (a + 2 * b) / a
exp7_partial = sum((F(7**n, factorial(n)) for n in range(21)), F(0))
record(
    "log((a+2b)/a)<7 from positive exp(7) partial sum",
    exp7_partial > log_argument,
    argument=log_argument,
    exp7_sum_n_0_through_20=exp7_partial,
    gap=exp7_partial - log_argument,
)
i2_upper = 2 * F(22, 7) * j_upper / b * 7
i4_upper = 4 * F(22, 7) * j_upper / (a * (a + 2 * b))
record("I2<28", i2_upper < 28, rational_upper=i2_upper, gap=28-i2_upper)
record("I4<1400", i4_upper < 1400, rational_upper=i4_upper, gap=1400-i4_upper)
record("sqrt(28)<53/10", F(53, 10)**2 > 28,
       squared_gap=F(53, 10)**2-28)
record("sqrt(1400)<75/2", F(75, 2)**2 > 1400,
       squared_gap=F(75, 2)**2-1400)

kappa_upper = F(50, 3)
single_layer_upper = F(53, 10) / 12
double_layer_upper = (kappa_upper * F(53, 10) + F(75, 2)) / 12
record("||Phi||_L2<9/20", single_layer_upper < F(9, 20),
       rational_upper=single_layer_upper, gap=F(9, 20)-single_layer_upper)
record("||partial_nu Phi||_L2<11", double_layer_upper < 11,
       rational_upper=double_layer_upper, gap=11-double_layer_upper)

record("sqrt(1+(kappa R)^2)<15",
       1+(kappa_upper*q)**2 < 15**2,
       squared_upper=1+(kappa_upper*q)**2,
       squared_gap=15**2-1-(kappa_upper*q)**2)
record("sqrt(R/r_star)<11/10", q/p < F(11, 10)**2,
       squared_upper=q/p, squared_gap=F(11, 10)**2-q/p)
x_g_upper = F(30)/p
x_t_upper = 2*q/p+F(11, 10)
record("coefficient of G in X is below 39", x_g_upper < 39,
       rational_upper=x_g_upper, gap=39-x_g_upper)
record("coefficient of T in X is below 17/5", x_t_upper < F(17, 5),
       rational_upper=x_t_upper, gap=F(17, 5)-x_t_upper)

transfer_g = F(11)+F(9, 20)*39
transfer_t = F(9, 20)*F(17, 5)
record("full Green G coefficient 571/20<29",
       transfer_g == F(571, 20) and transfer_g < 29,
       coefficient=transfer_g, gap=29-transfer_g)
record("full Green T coefficient 153/100<8/5",
       transfer_t == F(153, 100) and transfer_t < F(8, 5),
       coefficient=transfer_t, gap=F(8, 5)-transfer_t)
budget = F(29, 400)+F(8, 5)*F(1, 40)
record("G<=1/400,T<=1/40 implies error<=9/80",
       budget == F(9, 80), budget=budget)

result = {
    "schema": "c158-uniform-transfer-exact-check-v1",
    "status": "AUTHOR_RESEARCH_ARITHMETIC_COMPANION",
    "all_checks_passed": True,
    "arithmetic": "Python integers and Fraction only; no floating point",
    "premises": [
        "K={sum_j(x_j^4+x_j^2)<1}; r_star^2=(sqrt(5)-1)/2; R^2=(sqrt(21)-3)/2",
        "Convexity and inner-ball inclusion give y dot nu>=r_star; radial area Jacobian is r^3/(y dot nu)",
        "x belongs to Sigma, rho in [3/4,5/6], and 0<kappa<=50/3",
        "Outgoing homogeneous exterior Helmholtz w has smooth trace g and q=partial_nu w",
        "Exact exterior multiplier estimate and full Green formula proved in C157",
        "Classical exact Machin identity, alternating atan series, and positive exponential series",
    ],
    "conclusion": "The proposed analytic lemma yields |w(x/rho)|<=29G+(8/5)T uniformly in every x on Sigma. It does not establish a numerical approximant, small G,T, or a physical nonzero witness.",
    "zero_case": "Use weak inequalities universally. If G=T=0 then the multiplier gives X=0 and Green gives w=0 at every observation. Strict final inequality is only asserted when G+T>0.",
    "check_count": len(checks),
    "checks": checks,
}
destination = Path(__file__).with_name("C158_TRANSFER_CHECK.json")
destination.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
print(json.dumps({"all_checks_passed": True, "check_count": len(checks),
                  "output": str(destination)}))
