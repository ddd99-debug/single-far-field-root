"""Finite exact algebra checks for C156, using Python's standard library.

These checks certify only the displayed polynomial/constant equalities.
They neither compute a quartic eigenfunction nor verify the analytic proof.
All coefficients are fractions; no floating point or scattering scan is used.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path


class Poly:
    """Four-variable Laurent polynomials with exact rational coefficients."""
    def __init__(self, terms=None):
        self.terms = {m: F(c) for m, c in (terms or {}).items() if c}

    @staticmethod
    def coerce(p):
        return p if isinstance(p, Poly) else Poly({(0, 0, 0, 0): F(p)})

    def __add__(self, p):
        p = self.coerce(p)
        out = dict(self.terms)
        for m, c in p.terms.items():
            out[m] = out.get(m, F(0)) + c
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({m: -c for m, c in self.terms.items()})

    def __sub__(self, p):
        return self + -self.coerce(p)

    def __rsub__(self, p):
        return self.coerce(p) + -self

    def __mul__(self, p):
        p = self.coerce(p)
        out = {}
        for m, c in self.terms.items():
            for n, d in p.terms.items():
                exponent = tuple(a + b for a, b in zip(m, n))
                out[exponent] = out.get(exponent, F(0)) + c * d
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        out = self.coerce(1)
        for _ in range(power):
            out = out * self
        return out

    def diff(self, variable):
        out = {}
        for m, c in self.terms.items():
            if m[variable]:
                n = list(m)
                n[variable] -= 1
                out[tuple(n)] = c * m[variable]
        return Poly(out)

    def __eq__(self, p):
        return self.terms == self.coerce(p).terms


def variable(i, exponent=1):
    m = [0, 0, 0, 0]
    m[i] = exponent
    return Poly({tuple(m): 1})


lines = []


def check(label, proposition):
    if not proposition:
        raise AssertionError(label)
    lines.append("PASS: " + label)


x, y, z, rho = [variable(i) for i in range(4)]
s2 = x*x + y*y + z*z
s4 = x**4 + y**4 + z**4
p1 = s4 + s2 - 1
pr = s4 + rho*rho*s2 - rho**4
check("P1-Prho=(1-rho^2)(s^2-1-rho^2)",
      p1-pr == (1-rho*rho)*(s2-1-rho*rho))
lap = lambda p: sum((p.diff(i).diff(i) for i in range(3)), Poly())
check("Delta P1=12s^2+6", lap(p1) == 12*s2+6)
check("Delta Prho=12s^2+6rho^2", lap(pr) == 12*s2+6*rho*rho)
check("C1-Crho zeroth coefficient=6(1-rho^2)",
      lap(p1)-lap(pr) == 6*(1-rho*rho))
for i, coord in enumerate([x, y, z]):
    check("C1-Crho first derivative coefficient " + str(i),
          2*(p1.diff(i)-pr.diff(i)) == 4*(1-rho*rho)*coord)
check("Delta s^2=6", lap(s2) == 6)
check("rotation XP1=4xy(y^2-x^2)",
      x*p1.diff(1)-y*p1.diff(0) == 4*x*y*(y*y-x*x))

# New variable interpretation: r, k, S=sin(k(r-a)), C=cos(k(r-a)).
r, k, sn, cs = [variable(i) for i in range(4)]
rinv = variable(0, -1)
radial_derivative = lambda p: p.diff(0)+k*cs*p.diff(2)-k*sn*p.diff(3)
u = sn*rinv
up = radial_derivative(u)
upp = radial_derivative(up)
check("radial Helmholtz ODE for sin(k(r-a))/r",
      upp+2*rinv*up+k*k*u == 0)

# Exact complex rational arithmetic, with pi factors explicitly scaled out.
def cmul(a, b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])


one_plus_i = (F(1), F(1))
one_minus_i = (F(1), F(-1))
check("nonsingular sphere: (B00 sqrt(pi)) (z0/pi)=2",
      cmul(one_plus_i, one_minus_i) == (F(2), F(0)))
check("nonsingular sphere: (C pi) (z0/pi)=b=2",
      cmul(one_plus_i, one_minus_i) == (F(2), F(0)))
far = (F(1, 2), F(-1, 2))
check("nonsingular sphere: optical scalar / (4pi)=0",
      far[0]**2+far[1]**2+far[1] == 0)
check("nonsingular sphere: Im(C)*pi=k||F1||^2*pi=1",
      F(1) == 4*F(1, 2)**2)
check("nonsingular sphere: |F_z0|^2=1/2",
      far[0]**2+far[1]**2 == F(1, 2))

# Finite spot checks supplement, but do not replace, the product proof in FT.7.
for n in range(65):
    for s in range(n+1):
        ans = F(2**s*factorial(n)*factorial(2*n-s),
                factorial(s)*factorial(n-s)*factorial(2*n))
        product = F(1, factorial(s))
        for j in range(s):
            product *= F(2*(n-j), 2*n-j)
        assert ans == product and 0 < ans <= F(1, factorial(s))
lines.append("PASS: exact Hankel coefficient product and bound for 0<=n<=64")
lines.append("SCOPE: finite exact algebra only; no quartic block evaluated.")
lines.append("A156 NONZERO CERTIFICATE: NONE")
report = "\n".join(lines) + "\n"
log = Path(__file__).resolve().parent.parent / "logs" / "exact_checks.log"
log.parent.mkdir(parents=True, exist_ok=True)
log.write_text(report, encoding="utf-8", newline="\n")
print(report, end="")
