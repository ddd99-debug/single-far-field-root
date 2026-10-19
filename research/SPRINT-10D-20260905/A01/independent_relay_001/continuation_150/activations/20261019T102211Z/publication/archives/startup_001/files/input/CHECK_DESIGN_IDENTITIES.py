#!/usr/bin/env python3
"""Exact C150 polynomial identities. Standard library only; no PDE/root certificate."""
import json
import platform
import sys
from fractions import Fraction as Q
from pathlib import Path

class Poly:
    """Sparse rational polynomials, with i^2=-1 and j^2=2."""
    def __init__(self, value=0):
        if isinstance(value, Poly):
            self.c = dict(value.c)
        elif isinstance(value, dict):
            self.c = {m: Q(c) for m, c in value.items() if c}
        else:
            self.c = {(): Q(value)} if value else {}

    @staticmethod
    def var(name):
        return Poly({((name, 1),): 1})

    def __add__(self, other):
        out = dict(self.c)
        for m, c in Poly(other).c.items():
            out[m] = out.get(m, Q(0)) + c
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({m: -c for m, c in self.c.items()})

    def __sub__(self, other):
        return self + (-Poly(other))

    def __rsub__(self, other):
        return Poly(other) - self

    def __mul__(self, other):
        out = {}
        for ma, ca in self.c.items():
            for mb, cb in Poly(other).c.items():
                powers = dict(ma)
                for k, e in mb:
                    powers[k] = powers.get(k, 0) + e
                factor = Q(1)
                for k, square in [("i", -1), ("j", 2)]:
                    e = powers.pop(k, 0)
                    factor *= square ** (e // 2)
                    if e % 2:
                        powers[k] = 1
                monomial = tuple(sorted(powers.items()))
                out[monomial] = out.get(monomial, Q(0)) + ca * cb * factor
        return Poly(out)

    __rmul__ = __mul__

    def __truediv__(self, scalar):
        return self * (Q(1) / Q(scalar))

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        out = Poly(1)
        for _ in range(exponent):
            out = out * self
        return out

    def subs(self, mapping):
        out = Poly()
        for m, c in self.c.items():
            term = Poly(c)
            for k, e in m:
                term = term * Poly(mapping.get(k, Poly.var(k))) ** e
            out = out + term
        return out

    def diff(self, name):
        out = {}
        for m, c in self.c.items():
            powers = dict(m)
            exponent = powers.pop(name, 0)
            if not exponent:
                continue
            if exponent > 1:
                powers[name] = exponent - 1
            mm = tuple(sorted(powers.items()))
            out[mm] = out.get(mm, Q(0)) + c * exponent
        return Poly(out)

def variables(names):
    return [Poly.var(n) for n in names.split()]

checks = []

def check(name, value, scope="Polynomial identity only"):
    assert not Poly(value).c, (name, Poly(value).c)
    checks.append({"identity": name, "exact_zero": True, "scope": scope})

r, s2, s3, t2, t3, tau, h, y, i, j = variables(
    "r s2 s3 t2 t3 tau h y i j")
f = lambda z: z**4 + z**2
F = f(r+h) + f(s2+i*tau*h*t2) + f(s3+i*tau*h*t3) - 1
P0 = f(r)+f(s2)+f(s3)-1
Dr = 4*r**3+2*r
Ls = (4*s2**3+2*s2)*t2+(4*s3**3+2*s3)*t3
Cs = s2*t2**3+s3*t3**3
m2 = s2**2*t2**2+s3**2*t3**2
c4 = t2**4+t3**4
S1 = P0+(Dr+i*tau*Ls)*h+(6*r**2+1-tau**2*(6*m2+1))*h**2
S1 += (4*r-4*i*tau**3*Cs)*h**3+(1+tau**4*c4)*h**4
check("S1 expansion modulo t2^2+t3^2=1",
      F-S1+tau**2*h**2*(t2**2+t3**2-1),
      "Unit real t; remainder is explicitly the unit relation")
Fiy = F.subs({"h": i*y})
imag = (Fiy-Fiy.subs({"i": -i}))*(-i)/2
check("S2 imaginary-axis imaginary part", imag-(Dr*y-4*r*y**3))
Dh = F.diff("h").subs({"h": i*y})
real_dh = (Dh+Dh.subs({"i": -i}))/2
check("S4 derivative before axis substitution",
      real_dh-(Dr-12*r*y**2))
check("S4 at y^2=r^2+1/2", Dr-12*r*(r**2+Q(1,2))+2*Dr)

At, Bt, At0, Bt0, a, b, ss, a0, b0, ss0, Ad, Bd = variables(
    "At Bt At0 Bt0 a b ss a0 b0 ss0 Ad Bd")
q0 = (At0-a0)*(Bt0-b0)+ss0**2
den_a = b0-Bt
num_a = At*den_a+(a0-At0)*(b0-Bt0)
check("C1 fixed b,s preserves q after clearing denominator",
      (At*den_a-num_a)*(Bt-b0)+(ss0**2-q0)*den_a,
      "b0-Bt != 0")
check("C2 exact a displacement after clearing denominator",
      num_a-a0*den_a-(At-At0)*den_a-(a0-At0)*(Bt-Bt0))
den_b = a0-At
num_b = Bt*den_b+(a0-At0)*(b0-Bt0)
check("C3 fixed a,s preserves q after clearing denominator",
      (At-a0)*(Bt*den_b-num_b)+(ss0**2-q0)*den_b,
      "a0-At != 0")
qB = Ad*(Bt-b)+(At-a)*Bd
check("C5-C6 a chart, denominator cleared",
      qB*(Bt-b)-(Bt-b)*(Ad*(Bt-b)+(At-a)*Bd), "Bt-b != 0")
check("C5-C6 b chart, denominator cleared",
      qB*(At-a)-(At-a)*(Bd*(At-a)+(Bt-b)*Ad), "At-a != 0")
check("C5-C6 s chart, denominator cleared",
      qB*(2*ss)-(2*ss)*(Ad*(Bt-b)+(At-a)*Bd), "ss != 0")

v, x, yy = variables("v x yy")
fp = lambda z: 4*z**3+2*z
Fy = fp(x)-i*j*fp(yy)
check("Symmetric F' factor",
      Fy.subs({"yy": -i*v*x*j/2})-2*x*((2+v**3)*x**2+1-v))
den = v**3+2
wnum = v-1
polynomial = 3*v**6-3*v**4+14*v**3-6*v**2+10
check("Symmetric sextic eliminant, denominator cleared",
      wnum**2*(2+v**4)+2*wnum*den*(1-v**2)-2*den**2+polynomial,
      "v^3+2 != 0")
check("Symmetric characteristic factorization",
      fp(x)**2+2*fp(yy)**2-(fp(x)-i*j*fp(yy))*(fp(x)+i*j*fp(yy)))

report = {
    "status": "EXACT_SYMBOLIC_IDENTITIES_ONLY",
    "python": platform.python_version(),
    "arithmetic": "fractions.Fraction; sparse rational polynomials; i^2=-1, j^2=2",
    "checks": checks,
    "root_existence_or_enclosure_proved": False,
    "physical_branch_or_source_domain_proved": False,
    "native_verification_performed": False,
    "lean_proof": False,
    "mathematical_acceptance_added": False,
}
target = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name(
    "DESIGN_SYMBOLIC_CHECK.json")
target.write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n")
print(json.dumps({"checks":len(checks),"all_exact":True,"status":report["status"]}))
