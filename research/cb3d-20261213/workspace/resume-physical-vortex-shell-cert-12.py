"""Exact rational-interval checks for one transverse meridian vortex."""

from fractions import Fraction


SCALE = 10**160


class Interval:
    def __init__(self, lo, hi=None):
        lo = Fraction(lo)
        hi = lo if hi is None else Fraction(hi)
        self.lo = Fraction(lo * SCALE // 1, SCALE)
        self.hi = Fraction(-((-hi * SCALE) // 1), SCALE)

    @staticmethod
    def cast(value):
        return value if isinstance(value, Interval) else Interval(value)

    def __add__(self, other):
        other = self.cast(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-self.cast(other))

    def __rsub__(self, other):
        return self.cast(other) - self

    def __mul__(self, other):
        other = self.cast(other)
        ends = [a * b for a in (self.lo, self.hi)
                for b in (other.lo, other.hi)]
        return Interval(min(ends), max(ends))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.cast(other)
        assert other.lo * other.hi > 0
        return self * Interval(1 / other.hi, 1 / other.lo)

    def __rtruediv__(self, other):
        return self.cast(other) / self


def arctan_inverse(q, terms):
    partial = sum(Fraction((-1)**j, (2*j+1) * q**(2*j+1))
                  for j in range(terms))
    next_term = Fraction((-1)**terms, (2*terms+1) * q**(2*terms+1))
    return Interval(min(partial, partial+next_term),
                    max(partial, partial+next_term))


pi = 16*arctan_inverse(5, 125) - 4*arctan_inverse(239, 40)
outer = 2*pi
nmax = 24


def bessel_at_pi_multiple(t, cosine):
    j = [Interval(0), -cosine/t]
    y = [-cosine/t, -cosine/(t*t)]
    for ell in range(1, nmax+1):
        j.append(((2*ell+1)/t)*j[-1] - j[-2])
        y.append(((2*ell+1)/t)*y[-1] - y[-2])
    return j, y


outer_j, outer_y = bessel_at_pi_multiple(outer, 1)
inner_j, _ = bessel_at_pi_multiple(pi, -1)
assert outer_y[nmax].hi < 0
assert (outer_y[nmax+1]/outer_y[nmax]).lo > 1

coefficients = [Interval(0)]
for ell in range(1, nmax+1):
    j, y = outer_j[ell], outer_y[ell]
    denom = outer * outer * (j*j + y*y)
    real_without_phase = -y/(j*denom)
    imag_without_phase = -1/denom
    imag = (imag_without_phase, real_without_phase,
            -imag_without_phase, -real_without_phase)[ell % 4]
    coefficients.append((2*ell+1)*inner_j[ell]*imag)


def partial_at(u):
    p0, p, dp0, dp = Interval(0), Interval(1), Interval(0), Interval(0)
    value = derivative = Interval(0)
    for ell, coeff in enumerate(coefficients):
        value += coeff*p
        derivative += coeff*dp
        p0, p, dp0, dp = (
            p, ((2*ell+1)*u*p-ell*p0)/(ell+1),
            dp, ((2*ell+1)*(p+u*dp)-ell*dp0)/(ell+1)
        )
    return value, derivative


# For n >= 25, (2*n+1)^2*(1+n*n)*pi^n/(2*n+1)!!/(2*pi)
# dominates the sum of the absolute value and derivative contributions.
# Consecutive majorants have ratio at most 1/8, as bounded below.
first = nmax+1
ratio_bound = ((Fraction(2*first+3, 2*first+1)**2)
               * Fraction((first+1)**2, first**2)
               * Fraction(22, 7*(2*first+3)))
assert ratio_bound < Fraction(1, 8)
dfact = 1
for j in range(1, 2*first+2, 2):
    dfact *= j
tail = (Fraction(8, 7) * (2*first+1)**2*(1+first*first)
        * Fraction(22, 7)**first / (6*dfact))
assert tail < Fraction(1, 10**12)
uncertainty = Interval(-tail, tail)

left, right = Fraction(-31, 100), Fraction(-29, 100)
left_value = partial_at(Interval(left))[0] + uncertainty
right_value = partial_at(Interval(right))[0] + uncertainty
derivative = partial_at(Interval(left, right))[1] + uncertainty

assert left_value.lo > Fraction(3, 100)
assert right_value.hi < Fraction(-2, 100)
assert derivative.hi < -3
for label, bound in (("left", left_value), ("right", right_value),
                     ("derivative", derivative)):
    print(label, float(bound.lo), float(bound.hi))
