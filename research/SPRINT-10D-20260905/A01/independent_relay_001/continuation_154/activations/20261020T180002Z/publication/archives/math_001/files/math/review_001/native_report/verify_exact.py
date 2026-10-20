"""Independent exact-algebra supplements to the textual proof audit.

Run with Python and SymPy. No numerical result supplies a proof premise.
"""

import hashlib
from pathlib import Path

import sympy as s


def zero(label, expression):
    answer = s.simplify(s.expand(expression))
    assert answer == 0, (label, answer)
    print("PASS:", label)


a, b, u, v, w, t, y = s.symbols("a b u v w t y", real=True)
x1, x2, x3 = s.symbols("xi1 xi2 xi3", real=True)
path_polynomial = 2 * (a**4 - 6 * a**2 * b**2 + b**4) + 2 * (a**2 - b**2) - 1
discriminant = 32 * b**4 - 8 * b**2 + 3
zero("D(b) = 32(b^2-1/8)^2+5/2",
     discriminant - (32 * (b**2 - s.Rational(1, 8))**2 + s.Rational(5, 2)))
zero("D(b)-(1-4b^2)^2=16b^4+2",
     discriminant - (1 - 4 * b**2)**2 - (16 * b**4 + 2))
larger_root = (6 * b**2 - 1 + s.sqrt(discriminant)) / 2
zero("selected a(b)^2 solves the quartic path equation",
     2 * larger_root**2 + (2 - 12 * b**2) * larger_root + 2 * b**4 - 2 * b**2 - 1)
quartic_uv = -u**4 / 2 + 3 * u**2 * v**2 - v**4 / 2 + 2 * u * v - 1
zero("u=a+b,v=a-b conversion",
     path_polynomial.subs({a: (u + v) / 2, b: (u - v) / 2}) - quartic_uv)
zero("stationarity equation",
     s.diff(quartic_uv, u) + 2 * (u**3 - 3 * u * v**2 - v))
G = 2 * t**3 - 15 * t**2 + 24 * t + 1
at_stationarity = -(w**4 - 6 * w**2 + 1) * y**2 / 2 + 2 * w * y - 1
zero("stationary substitution gives exactly -G(w^2)",
     at_stationarity.subs(y, 1 / (w * (w**2 - 3))) * 2 * w**2 * (w**2 - 3)**2
     + G.subs(t, w**2))
zero("G derivative", s.diff(G, t) - 6 * (t - 1) * (t - 4))
for argument, expected in [
    (3, -8), (4, -15), (5, -4), (s.Rational(129, 25), s.Rational(3628, 15625))
]:
    zero(f"G({argument})={expected}", G.subs(t, argument) - expected)
assert s.Poly(G, t).count_roots(5, s.Rational(129, 25)) == 1
assert s.Poly(G, t).count_roots(3, s.oo) == 1
print("PASS: exact Sturm counts give one root in (5,129/25) and one in (3,infinity)")
c = s.Rational(9, 20)
f = 8 * b**4 + s.Rational(36, 5) * b**3 - s.Rational(2529, 1000) * b + s.Rational(41039, 80000)
certificate = ((b - s.Rational(23, 80))**2
               * (8 * b**2 + s.Rational(59, 5) * b + s.Rational(4899, 800))
               + s.Rational(269, 16000) * b + s.Rational(1397, 204800))
zero("a=b+9/20 gives -f(b)", path_polynomial.subs(a, b + c) + f)
zero("positive rational certificate for f(b)", f - certificate)
q2 = (s.sqrt(3) - 1) / 2
rmin2 = (s.sqrt(5) - 1) / 2
rmax2 = (s.sqrt(21) - 3) / 2
zero("starting point q solves the actual wall equation", 2 * q2**2 + 2 * q2 - 1)
zero("axis radius solves actual radial equation", rmin2**2 + rmin2 - 1)
zero("body-diagonal radius solves actual radial equation", rmax2**2 / 3 + rmax2 - 1)
radicand = (a + s.I * b - x1)**2 + (a - s.I * b - x2)**2 + x3**2
zero("source radicand expansion (9)",
     radicand - (2 * (a**2 - b**2) - 2 * a * (x1 + x2)
                 + x1**2 + x2**2 + x3**2 - 2 * s.I * b * (x1 - x2)))
zero("real-source-plane specialization (10)",
     radicand.subs({x1: t, x2: t}) - (2 * (a - t)**2 + x3**2 - 2 * b**2))
alpha = 1 + s.sqrt(2)
zero("positive leading radius s0^2",
     (alpha + s.I)**2 + (alpha - s.I)**2 - 4 * (1 + s.sqrt(2)))
zero("leading path coefficient solves the homogeneous quartic",
     2 * (alpha**4 - 6 * alpha**2 + 1))
assert q2 < s.Rational(25, 64)
assert rmin2 > s.Rational(9, 16)
assert rmax2 < 1
print("PASS: exact comparisons q<5/8, r_*>3/4, Rmax<1")
prompt = Path(__file__).with_name("prompt.md")
print("Input prompt SHA256:", hashlib.sha256(prompt.read_bytes()).hexdigest())
print("All exact supplementary checks passed.")
