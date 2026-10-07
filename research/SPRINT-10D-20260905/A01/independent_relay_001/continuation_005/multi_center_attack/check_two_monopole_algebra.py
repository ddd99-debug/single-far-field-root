"""Exact coefficient checks over a rational Laurent-polynomial ring.

Standard-library Python only. No sampling, floating point, or external CAS.
The analytic surface argument is in TWO_MONOPOLE_NO_SURFACE.md.
"""
from fractions import Fraction
import sys

NAMES = ("k", "L", "r", "s", "x1", "y1", "x2", "y2", "t", "A", "B")
ZERO_EXP = (0,) * len(NAMES)


class P:
    def __init__(self, value=0):
        if isinstance(value, P):
            self.terms = dict(value.terms)
        elif isinstance(value, dict):
            self.terms = {e: Fraction(c) for e, c in value.items() if c}
        else:
            self.terms = {} if not value else {ZERO_EXP: Fraction(value)}

    def __add__(self, other):
        other = P(other)
        out = dict(self.terms)
        for exponent, coefficient in other.terms.items():
            out[exponent] = out.get(exponent, Fraction(0)) + coefficient
        return P(out)

    __radd__ = __add__

    def __neg__(self):
        return P({e: -c for e, c in self.terms.items()})

    def __sub__(self, other):
        return self + (-P(other))

    def __rsub__(self, other):
        return P(other) - self

    def __mul__(self, other):
        other = P(other)
        out = {}
        for e, c in self.terms.items():
            for f, d in other.terms.items():
                exponent = tuple(a + b for a, b in zip(e, f))
                out[exponent] = out.get(exponent, Fraction(0)) + c * d
        return P(out)

    __rmul__ = __mul__

    def __pow__(self, power):
        if power < 0:
            if len(self.terms) != 1:
                raise ValueError("Only monomials may be inverted")
            exponent, coefficient = next(iter(self.terms.items()))
            return P({tuple(power * a for a in exponent): coefficient ** power})
        result = P(1)
        for _ in range(power):
            result = result * self
        return result

    def substitute(self, replacements):
        result = P()
        for exponent, coefficient in self.terms.items():
            term = P(coefficient)
            for name, power in zip(NAMES, exponent):
                if power:
                    term = term * replacements.get(name, variable(name)) ** power
            result = result + term
        return result


def variable(name):
    exponent = list(ZERO_EXP)
    exponent[NAMES.index(name)] = 1
    return P({tuple(exponent): 1})


def add(z, w):
    return (z[0] + w[0], z[1] + w[1])


def multiply(z, w):
    return (z[0] * w[0] - z[1] * w[1],
            z[0] * w[1] + z[1] * w[0])


def conjugate(z):
    return (z[0], -z[1])


def check(label, expression):
    count = len(expression.terms)
    print(f"{label}: residual has {count} nonzero Laurent coefficients")
    assert count == 0, label


symbols = {name: variable(name) for name in NAMES}
k, L, r, s, x1, y1, x2, y2, t, A, B = (symbols[n] for n in NAMES)
one, zero = P(1), P(0)
u1, u2 = (x1, y1), (x2, y2)

ar = (-r**-1, k * (1 - r * L**-1))
br = (zero, -k * r * L**-1)
cs = (zero, k * s * L**-1)
ds = (-s**-1, k * (1 + s * L**-1))
Ur = add(multiply(ar, u1), multiply(br, u2))
Us = add(multiply(cs, u1), multiply(ds, u2))
lhs = L * r * s * k**-1 * multiply(Ur, conjugate(Us))[1]
w = multiply(u1, conjugate(u2))
M = r**2 + s**2 + L * (s - r)
N = L * k**-1 + k * r * s * (L + s - r)
rhs = (s**2 * (x1**2 + y1**2)
       + r**2 * (x2**2 + y2**2) + M * w[0] + N * w[1])

print(f"Python {sys.version.split()[0]}")
print("Arithmetic: fractions.Fraction, exact rational Laurent coefficients")
check("Parallel rank identity", lhs - rhs)

R = Fraction(1, 2) * (1 - A * r**-2 - B * s**-2)
H = A * s**2 * r**-2 + B * r**2 * s**-2 + M * R
check("Equidistant numerator H(t,t)=t^2",
      H.substitute({"r": t, "s": t}) - t**2)
check("Equidistant denominator N(t,t)=L/k+kLt^2",
      N.substitute({"r": t, "s": t}) - (L * k**-1 + k * L * t**2))

v1numerator = (r, -k**-1)
v2numerator = (-s, k**-1)
sum_numerators = add(v1numerator, v2numerator)
check("Nonparallel ratio numerators sum to -(s-r)", sum_numerators[0] + s - r)
check("Nonparallel ratio imaginary sum", sum_numerators[1])
check("Nonparallel first real-gradient condition",
      multiply((one, (k * r)**-1), v1numerator)[1])
check("Nonparallel second real-gradient condition",
      multiply((one, (k * s)**-1), v2numerator)[1])
check("First ratio modulus numerator",
      multiply(v1numerator, conjugate(v1numerator))[0] - r**2 - k**-2)
check("Second ratio modulus numerator",
      multiply(v2numerator, conjugate(v2numerator))[0] - s**2 - k**-2)
print("All exact algebra checks passed.")
