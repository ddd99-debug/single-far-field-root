"""Exact fixed-L finite-jet test of pressure-parabolic-curvature.md.

Python 3.10+, standard library only. L=1. Supply optional second argument
"physical" to prescribe b_even=t^2 cos(phi) instead of z_even=t^2 cos(phi).
Every dictionary entry is the coefficient of u^i v^j exp(i n phi).
Univariate t uses v, with i=0. The physical fields here are gauged.
This script does not test any outgoing condition.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import comb
import sys

WEIGHT = int(sys.argv[1]) if len(sys.argv) > 1 else 6
assert WEIGHT >= 2
PHYSICAL = len(sys.argv) > 2 and sys.argv[2] == "physical"
LIMIT = WEIGHT + 8
I = {(0, 0, 0): F(1)}


def put(poly, key, val):
    if val and key[0] + key[1] <= LIMIT:
        poly[key] = poly.get(key, 0) + val
        if not poly[key]:
            del poly[key]


def add(*items):
    ans = {}
    for poly in items:
        for key, val in poly.items():
            put(ans, key, val)
    return ans


def scale(poly, scalar):
    return {key: val * scalar for key, val in poly.items() if scalar}


def times(a, b):
    out = {}
    for (i, j, n), x in a.items():
        for (k, m, q), y in b.items():
            if i + j + k + m <= LIMIT:
                put(out, (i + k, j + m, n + q), x*y)
    return out


def shift(poly, amount):
    out = {}
    for (i, j, n), x in poly.items():
        assert j + amount >= 0
        put(out, (i, j + amount, n), x)
    return out


def row(poly, degree):
    return {n: x for (i, j, n), x in poly.items() if i == 0 and j == degree}


def insert(poly, degree, data):
    for n, x in data.items():
        put(poly, (0, degree, n), x)


def restrict(poly, graph):
    powers = [I]
    out = {}
    for (i, j, n), x in poly.items():
        if 2*i+j > LIMIT:
            continue
        while len(powers) <= i:
            powers.append(times(powers[-1], graph))
        for (_, k, q), y in powers[i].items():
            if k+j <= LIMIT:
                put(out, (0, k+j, q+n), x*y)
    return out


@lru_cache(None)
def potential(n, j):
    return F(comb(2, j)) + (F(1, 4)-n*n)*((-1)**j)*(j+1)


@lru_cache(None)
def direct(n, m):
    # Independent differential equation for T_n(t^m).
    a = [F(0)] * (LIMIT+1)
    a[m] = F(1)
    for j in range(max(m+1, 2), LIMIT+1):
        x = m*(m-1)*direct(n, m-2)[j-2] if m >= 2 else F(0)
        x -= sum((potential(n, q)*a[j-2-q] for q in range(j-1)), F(0))
        a[j] = x/(j*(j-1))
    return tuple(a)


@lru_cache(None)
def inverse(n, m):
    a = [F(0)] * (LIMIT+1)
    a[m] = F(1)
    for j in range(m+1, LIMIT+1):
        a[j] = -sum((a[q]*direct(n, q)[j] for q in range(m, j)), F(0))
    return tuple(a)


def apply(poly, inv=False, first=False):
    result = {}
    fn = inverse if inv else direct
    for (i, j, n), x in poly.items():
        m = i if first else j
        for q, y in enumerate(fn(n, m)):
            if y:
                put(result, (q, j, n) if first else (i, q, n), x*y)
    return result


def double(poly):
    return apply(apply(poly, first=True))


def base_axis(lam):
    a = [F(0), F(1)]
    for j in range(2, LIMIT+1):
        y = lam*a[j-2] - sum((potential(0, q)*a[j-2-q] for q in range(j-1)), F(0))
        a.append(y/(j*(j-1)))
    return {(0, j, 0): x for j, x in enumerate(a) if x}


def swap(poly):
    return {(j, i, n): x for (i, j, n), x in poly.items()}


P = base_axis(0)
H1 = times(swap(P), P)
product = times(swap(base_axis(1)), base_axis(-1))
H5 = scale(add(product, swap(product), scale(H1, -2)), 60)
A0 = {(1, 1, 0): F(1)}
B0 = {(2, 0, 0): F(-1, 2), (0, 2, 0): F(1, 2)}


def graph(z):
    numerator = shift(apply(shift(z, 1)), -1)
    # Divide by the unit P/t by coefficient recursion.
    for j in range(LIMIT+1):
        for n, x in row(numerator, j).items():
            for (_, k, _), y in P.items():
                if k > 1:
                    put(numerator, (0, j+k-1, n), -x*y)
    return numerator


def extension(trace, start):
    real, imag = {}, {}
    for (_, k, n), x in trace.items():
        m = k + start
        assert m % 4 != 2
        # exp(-i m*pi/4) / cos(m*pi/4)
        a, b = 1, [0, -1, None, 1][m % 4]
        for j in range(m+1):
            put(real, (m-j, j, n), a*x*comb(m, j))
            put(imag, (m-j, j, n), b*x*comb(m, j))
            a, b = -b, a
    return real, imag


def quadratic(a, b):
    return scale(add(times(a, a), scale(times(b, b), -3)), F(-4, 3))


def equations(z, h, w):
    b = graph(z)
    x, y = extension(h, 1)
    xa, ya = add(A0, x), add(B0, y)
    q = quadratic(xa, ya)
    coupled = add(times(xa, q), scale(times(A0, quadratic(A0, B0)), -1))
    u1 = add(H1, double(x))
    u5 = add(H5, double(add(coupled, extension(w, 5)[0])))
    raw1 = restrict(u1, b)
    raw5 = restrict(u5, b)
    first = shift(apply(raw1, inv=True), -1)
    second = shift(apply(raw5, inv=True), -5)
    G = shift(restrict(q, z), -4)
    delta = add(second, scale(times(G, first), -1))
    return first, delta, b, raw1, raw5, u1, u5


def check_pde(field):
    result = {}
    for (i, j, n), x in field.items():
        if i >= 2:
            put(result, (i-2, j, n), x*i*(i-1))
        if j >= 2:
            put(result, (i, j-2, n), x*j*(j-1))
        for k in range(LIMIT-1-i-j):
            put(result, (i+k, j, n), potential(n, k)*x)
            put(result, (i, j+k, n), potential(n, k)*x)
    assert not result, result
    assert swap(field) == field


def diag(k, n):
    assert k % 4 == 3
    return 2*potential(0, 0)/21 - 2*potential(n, 0)/((k+2)*(k+6))


def main():
    z, h, w = {}, {}, {}
    insert(z, 2, {-1: F(1, 2), 1: F(1, 2)})
    for p in range(1, WEIGHT+1):
        k = p+1
        if PHYSICAL and k > 2 and k % 2 == 0:
            insert(z, k, {n: -x for n, x in row(graph(z), k).items()})
        first, delta, *_ = equations(z, h, w)
        if k % 4 == 1:
            insert(z, k, {n: -x for n, x in row(first, k).items()})
        if k % 4 == 3:
            insert(z, k, {n: -x/diag(k, n) for n, x in row(delta, k+2).items()})
        if k % 2:
            first, delta, *_ = equations(z, h, w)
        if k % 4 != 1:
            insert(h, k, {n: -x for n, x in row(first, k).items()})
        if (k+2) % 4 != 1:
            insert(w, k+2, {n: -x for n, x in row(delta, k+2).items()})
    first, delta, b, raw1, raw5, u1, u5 = equations(z, h, w)
    check_pde(u1)
    check_pde(u5)
    for poly, degree in [(first, WEIGHT+1), (delta, WEIGHT+3),
                         (raw1, WEIGHT+2), (raw5, WEIGHT+6)]:
        assert not [(key, x) for key, x in poly.items() if key[1] <= degree]
    for poly, delay in [(z, 1), (h, 1), (w, 3)]:
        assert all(abs(n) <= j-delay for (i, j, n) in poly)
    response = (potential(0, 1)/21-potential(1, 1)/45) / diag(3, 1)
    assert row(b, 3) == {-2: F(1, 2), -1: -response/2, 0: F(1),
                         1: -response/2, 2: F(1, 2)}
    if PHYSICAL:
        assert all(not row(b, k) for k in range(4, WEIGHT+2, 2))
    print("physical" if PHYSICAL else "transformed", "weight", WEIGHT, "PDE through", LIMIT-2, "both symmetric axes",
          "raw traces through", WEIGHT+2, WEIGHT+6)
    for j in range(2, min(WEIGHT+1, 5)+1):
        print("b", j, sorted((n, str(x)) for n, x in row(b, j).items() if n >= 0))


if __name__ == "__main__":
    main()
