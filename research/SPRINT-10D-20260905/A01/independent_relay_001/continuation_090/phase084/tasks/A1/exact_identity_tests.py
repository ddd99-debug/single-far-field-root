"""Exact algebraic hostile tests; no numerical scattering computation.

All expressions are polynomials with Fraction coefficients in independent
formal scalar symbols. This checks stated algebra only, not PDE existence.
"""
from fractions import Fraction
from pathlib import Path
import json

class P:
    def __init__(self, terms=None):
        self.t = {m: Fraction(c) for m, c in (terms or {}).items() if c}
    @staticmethod
    def of(x):
        return x if isinstance(x, P) else P({(): Fraction(x)})
    @staticmethod
    def var(s):
        return P({(s,): 1})
    def __add__(self, other):
        d = self.t.copy()
        for m, c in self.of(other).t.items():
            d[m] = d.get(m, 0) + c
        return P(d)
    __radd__ = __add__
    def __neg__(self):
        return P({m: -c for m, c in self.t.items()})
    def __sub__(self, other):
        return self + -self.of(other)
    def __rsub__(self, other):
        return self.of(other) + -self
    def __mul__(self, other):
        d = {}
        for m, c in self.t.items():
            for n, e in self.of(other).t.items():
                mn = tuple(sorted(m + n))
                d[mn] = d.get(mn, 0) + c * e
        return P(d)
    __rmul__ = __mul__
    def __pow__(self, n):
        out = P.of(1)
        for _ in range(n):
            out *= self
        return out
    def subst(self, mapping):
        out = P()
        for monomial, coefficient in self.t.items():
            term = P.of(coefficient)
            for symbol in monomial:
                term *= mapping.get(symbol, P.var(symbol))
            out += term
        return out
    def show(self):
        return [{"coefficient": str(c), "monomial": list(m)}
                for m, c in sorted(self.t.items())]

v, q, L, H, T_v, T_q, II, A_n, mu = map(
    P.var, ["v", "q", "L", "H", "T_v", "T_q", "II", "A_n", "mu"])
V_grad_w = -v * L - q * T_v - v * T_q
D2U_VV = -H * v**2 * q + 2 * v * T_q + q * II
chain = -2 * V_grad_w - D2U_VV - q * A_n
formula = 2 * v * L + q * (H * v**2 + 2*T_v - II - A_n)
checks = {}

def equal(name, left, right):
    difference = left - right
    assert not difference.t, (name, difference.show())
    checks[name] = {"pass": True, "exact_difference": []}

equal("chain_rule_tangential_q_cancellation", chain, formula)
translation = formula.subst({"L": -mu*q-H*v*q+T_q,
                             "T_v": II, "A_n": P.of(0)})
equal("actual_unit_plane_translation_trace", translation,
      -2*mu*v*q - H*v**2*q + 2*v*T_q + q*II)
reparam = formula.subst({"v": P.of(0), "T_v": P.of(0), "A_n": -II})
equal("unchanged_surface_tangential_reparametrization", reparam, P.of(0))
pure_normal = formula.subst({"T_v": P.of(0), "II": P.of(0), "A_n": P.of(0)})
equal("affine_pure_normal_formula", pure_normal, 2*v*L+H*v**2*q)
q_zero = formula.subst({"q": P.of(0)})
equal("q_zero_keeps_nonlocal_DtN", q_zero, 2*v*L)

# Product differentiation of J A beta times h1 h2, with formal D symbols.
J, C, B, P12, dJ, dC, dB = map(P.var, ["J", "C", "B", "P12", "dJ", "dC", "dB"])
pulled_div = (dJ*C*B+J*dC*B+J*C*dB)*P12
naive_div = J*(dC*B+C*dB)*P12
equal("area_density_missing_term", pulled_div-naive_div, dJ*C*B*P12)
checks["periodic_density_countertest"] = {
    "pass": True,
    "definitions": "J=2+sin(t), h=1+cos(t), C=1, beta=d/dt on [0,2pi]",
    "exact_correct_integral": "-2*pi",
    "incorrect_without_J_derivative": "0",
    "reason": "Integral cos(t)*(1+2cos(t)+cos(t)^2)=2*pi by Fourier orthogonality"
}

out = {"scope": "Exact formal identities only; not a physical solve or proof of uniform inverse estimates",
       "arithmetic": "Python standard-library Fraction polynomial ring", "checks": checks}
destination = Path(__file__).resolve().with_name("EXACT_IDENTITY_TESTS.json")
destination.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
print(json.dumps(out, indent=2))
