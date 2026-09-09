"""Exact rational checks for the written bounds, not a proof verifier.

No angular derivative, scattering solution, or floating-point residual is used.
The script supplements the analytic argument in PROOF.md.
"""
from fractions import Fraction as Q

checks = {
    "3^27 < 2^44": 3**27 < 2**44,
    "field tail < 1/160": Q(1, 2**156) < Q(1, 160),
    "gradient tail < 2^-154": Q(3, 2**156) < Q(1, 2**154),
    "gradient tail < 1/40": Q(1, 2**154) < Q(1, 40),
    "first collar derivative > 1/20": Q(309, 2312) > Q(1, 20),
    "second collar derivative > 1/20": Q(681, 8712) > Q(1, 20),
    "sin(1/4) lower bound > 1/5": Q(1, 4)-Q(1, 4)**3/6 > Q(1, 5),
    "negative current bound": Q(17, 8)-Q(9, 4)*Q(31, 32) == -Q(7, 128),
    "collar 1 lower bound derived": ((Q(11, 4)*Q(31, 32)-Q(1, 4))/Q(17, 4)**2) == Q(309, 2312),
    "collar 2 lower bound derived": ((Q(23, 4)*Q(31, 32)-Q(1, 4))/Q(33, 4)**2) == Q(681, 8712),
}
for name, ok in checks.items():
    print(f"{name}: {ok}")
assert all(checks.values())
print("All exact arithmetic checks succeeded. No native proof verification claimed.")
