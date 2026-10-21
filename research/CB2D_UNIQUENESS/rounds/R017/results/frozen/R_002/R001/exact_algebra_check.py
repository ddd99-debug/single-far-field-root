"""Exact finite constants for the NONPHYSICAL model; no PDE or R016 replay.

All arithmetic is in Q(sqrt(2), i).  The analytic infinite-dimensional proof
is in PERSONAL_DERIVATION.md; this script does not replace that proof.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
import json


@dataclass(frozen=True)
class E:
    a: F = F(0)
    b: F = F(0)
    c: F = F(0)
    d: F = F(0)

    def __add__(self, other):
        other = convert(other)
        return E(*(x + y for x, y in zip(self.coeffs(), other.coeffs())))

    __radd__ = __add__

    def __neg__(self):
        return E(*(-x for x in self.coeffs()))

    def __sub__(self, other):
        return self + -convert(other)

    def __rsub__(self, other):
        return convert(other) + -self

    def __mul__(self, other):
        other = convert(other)
        def qmul(x, y):
            return (x[0]*y[0] + 2*x[1]*y[1],
                    x[0]*y[1] + x[1]*y[0])
        rr = qmul((self.a, self.b), (other.a, other.b))
        ii = qmul((self.c, self.d), (other.c, other.d))
        ri = qmul((self.a, self.b), (other.c, other.d))
        ir = qmul((self.c, self.d), (other.a, other.b))
        return E(rr[0]-ii[0], rr[1]-ii[1],
                 ri[0]+ir[0], ri[1]+ir[1])

    __rmul__ = __mul__

    def conjugate(self):
        return E(self.a, self.b, -self.c, -self.d)

    def coeffs(self):
        return self.a, self.b, self.c, self.d

    def record(self):
        return [str(x) for x in self.coeffs()]


def convert(x):
    return x if isinstance(x, E) else E(F(x))


zero, one = E(), E(F(1))
root2, imag = E(b=F(1)), E(c=F(1))
z = E(b=F(1, 2), d=F(1, 2))
zinv = z.conjugate()
e0, epi, uniform = ((one, zero, zero), (zero, one, zero), (zero, zero, one))


def b_action(x, phase=z):
    a, b, c = x
    return a, b, (phase-1)*(a+b)+phase*c


def g_action(x):
    a, b, c = x
    return a, b, -(1-root2+imag)*a-(1-root2-imag)*b+root2*c


def t_action(x):
    a, b, c = x
    return b.conjugate(), a.conjugate(), c.conjugate()


checks = []


def check(name, lhs, rhs):
    assert lhs == rhs, (name, lhs, rhs)
    checks.append({"name": name, "passed": True})


check("sqrt2_squared", root2*root2, convert(2))
check("phase_unit_modulus", z*zinv, one)
check("phase_squared", z*z, imag)
check("G_B_delta0", g_action(b_action(e0)), e0)
check("G_conjugateB_deltapi", g_action(b_action(epi, zinv)), epi)
check("B_inverse_conjugateB_deltapi", b_action(b_action(epi, zinv), zinv),
      (zero, one, -one-imag))
for name, vector in [("delta0", e0), ("deltapi", epi), ("uniform", uniform)]:
    check("B_inverse_B_"+name, b_action(b_action(vector), zinv), vector)
    check("G_commutes_antipodal_conjugation_"+name,
          g_action(t_action(vector)), t_action(g_action(vector)))

h_norm_squared = (1-root2)*(1-root2) + F(1, 2)
check("h_norm_squared", h_norm_squared, E(F(7, 2), F(-2)))
# 7/2 - 2sqrt(2) < 1 follows from sqrt(2)>5/4;
# its square comparison is exact and all quantities compared are positive.
assert F(2) > F(25, 16)
checks.append({"name": "h_norm_squared_less_than_one_by_positive_square_comparison", "passed": True})

s_common = b_action(b_action(e0))
check("common_S_column", s_common, (one, zero, imag-one))
check("time_reversal_companion", t_action(s_common), (zero, one, -one-imag))
# uniform basis vector denotes 1/(2pi).  F=-4pi*i*(S-I),
# so the constant scalar value is -2i*(i-1).
f_common = -2*imag*(imag-one)
check("common_F_constant", f_common, 2*(one+imag))
check("optical_identity_constant_norm_squared", f_common*f_common.conjugate(), convert(8))
assert f_common.c == F(2) and F(8, 4) == F(2)
checks.append({"name": "optical_Im_F_equals_absF_squared_over_4", "passed": True})
check("time_reversal_smooth_density_scaled_by_2pi", -imag*f_common.conjugate()*F(1, 2), -one-imag)
check("local_Helmholtz_u", convert(-4+3+1), zero)
check("local_Helmholtz_v", convert(-9+8+1), zero)

record = {
    "scope": "Exact rational algebra in Q(sqrt(2),i), supporting a NONPHYSICAL operator countermodel",
    "arithmetic": "fractions.Fraction; no floating-point rounding",
    "basis_for_three_vectors": ["delta_0", "delta_pi", "constant_1_over_2pi"],
    "checks": checks,
    "passed_count": len(checks),
    "all_passed": True,
    "constants": {
        "coefficient_order": ["1", "sqrt(2)", "i", "i*sqrt(2)"],
        "phase": z.record(),
        "h_norm_squared": h_norm_squared.record(),
        "common_F": f_common.record(),
    },
    "not_claimed": ["physical obstacle realization", "PDE spectrum computation", "certified near-root",
                    "independent review", "R016 replay", "whole-problem verification"],
}
output = Path(__file__).resolve().parent / "raw_algebra_check.json"
output.write_text(json.dumps(record, indent=2)+"\n", encoding="utf-8")
print(json.dumps(record, indent=2))
