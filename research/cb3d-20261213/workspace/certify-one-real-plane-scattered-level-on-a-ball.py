"""Rational certificate for a unit plane on the sound-soft ball of radius 3/k."""
from fractions import Fraction as F
from math import factorial, prod

degree = 18
zero = (F(0), F(0))
one = (F(1), F(0))
powers_i = (one, (F(0), F(1)), (F(-1), F(0)), (F(0), F(-1)))


def add(p, q):
    return (p[0] + q[0], p[1] + q[1])


def scale(p, a):
    return (a * p[0], a * p[1])


def times(p, q):
    return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])


def size_squared(p):
    return p[0] ** 2 + p[1] ** 2


def abs_upper(p):
    return abs(p[0]) + abs(p[1])


def coefficient(ell, m):
    scalar = F(factorial(ell + m), 2 ** m * factorial(m) * factorial(ell - m))
    return scale(powers_i[(m - ell - 1) % 4], scalar)


def poly(coeffs, u):
    value = zero
    for c in reversed(coeffs):
        value = add(c, scale(value, u))
    return value


phase = zero
for m in range(81):
    phase = add(phase, scale(powers_i[(-m) % 4], F(6**m, factorial(m))))
phase_error = F(6**81, factorial(81))
coeffs = [zero] * (degree + 2)
phase_weights = [zero] * len(coeffs)
for ell in range(degree + 1):
    hankel = [zero] + [coefficient(ell, m) for m in range(ell + 1)]
    b = poly(hankel, F(1, 3))
    bc = (b[0], -b[1])
    ratio = scale(times(bc, bc), 1 / size_squared(b))
    factor = scale(powers_i[ell % 4], F(-(2 * ell + 1), 2))
    for j in range(1, len(hankel)):
        a = times(factor, hankel[j])
        weight = times(a, ratio)
        coeffs[j] = add(coeffs[j], add(a, times(phase, weight)))
        phase_weights[j] = add(phase_weights[j], weight)

# Both the field and its axial derivative are controlled on t >= 3.
first_missing = degree + 1
def tail_majorant(ell):
    return F(3**ell, prod(range(1, 2 * ell, 2)))

# For the normalized outgoing radial mode the first derivative costs <= ell+3.
# The ratio of consecutive bounds (ell+3)*3**ell/(2*ell-1)!! is <= 1/10 for ell >= 19.
assert F(3 * (first_missing + 4), (2 * first_missing + 1) * (first_missing + 3)) < F(1, 10)
tail = F(10, 9) * (first_missing + 3) * tail_majorant(first_missing)
coefficient_error = phase_error * sum(
    (j + 1) * abs_upper(c) / 3**j for j, c in enumerate(phase_weights)
)
error = coefficient_error + tail
assert error < F(1, 10**9)

def real_interval(scalar, lo, hi):
    return (min(scalar * lo, scalar * hi), max(scalar * lo, scalar * hi))


def interval_component(t_lo, t_hi, coord, derivative):
    lo, hi = -error, error
    for j, a in enumerate(coeffs):
        power = j + int(derivative)
        c = (-j if derivative else 1) * a[coord]
        v, w = real_interval(c, 1 / t_hi**power, 1 / t_lo**power)
        lo, hi = lo + v, hi + w
    return (lo, hi)


def bounds(t_lo, t_hi, derivative=False):
    return tuple(interval_component(t_lo, t_hi, i, derivative) for i in range(2))


def product(p, q):
    candidates = [a * b for a in p for b in q]
    return (min(candidates), max(candidates))


def modulus_bounds(t):
    re, im = bounds(t, t)
    a, b = product(re, re), product(im, im)
    return (a[0] + b[0], a[1] + b[1])


left, right = F(24, 5), F(49, 10)
assert modulus_bounds(F(4))[0] > F(11, 10)
assert modulus_bounds(left)[0] > F(1009, 1000)
assert modulus_bounds(right)[1] < F(995, 1000)
for i in range(100):
    t_lo = left + (right - left) * i / 100
    t_hi = left + (right - left) * (i + 1) / 100
    re, im = bounds(t_lo, t_hi)
    dre, dim = bounds(t_lo, t_hi, True)
    assert im[0] > F(27, 100)
    assert product(re, dre)[1] + product(im, dim)[1] < -F(7, 100)
print("All rational inequalities and the uniform infinite tails verified.")

