"""Exact algebra checks for the stream-average identities.

Only rational/integer arithmetic is used. These finite checks are reproducibility
checks; the all-degree proofs are in RESULT.md. No scattering evaluation,
floating-point parameter search, or numerical sign claim occurs here.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json


def add(a, b):
    c = [Q(0)] * max(len(a), len(b))
    for j, x in enumerate(a):
        c[j] += x
    for j, x in enumerate(b):
        c[j] += x
    while len(c) > 1 and not c[-1]:
        c.pop()
    return c


def scale(a, c):
    return [c*x for x in a]


def mul(a, b):
    c = [Q(0)] * (len(a)+len(b)-1)
    for j, x in enumerate(a):
        for k, y in enumerate(b):
            c[j+k] += x*y
    return c


def deriv(a):
    return [j*a[j] for j in range(1, len(a))] or [Q(0)]


def integral(a):
    return sum((2*x/Q(j+1) for j, x in enumerate(a) if not j % 2), Q(0))


def legendre(n):
    p = [[Q(1)], [Q(0), Q(1)]]
    for l in range(1, n):
        p.append(scale(add(scale([Q(0)]+p[l], 2*l+1),
                           scale(p[l-1], -l)), Q(1, l+1)))
    return p[:n+1]


def h_poly(l):
    # Q_l(i*x) in h_l(t)=(-i)^(l+1)e^(it)t^-1 Q_l(i/t).
    # Complex numbers are pairs of exact rational polynomials.
    re, im = [Q(0)]*(l+1), [Q(0)]*(l+1)
    for m in range(l+1):
        c = Q(factorial(l+m), factorial(m)*factorial(l-m)*2**m)
        if m % 2:
            im[m] = (-1)**((m-1)//2)*c
        else:
            re[m] = (-1)**(m//2)*c
    return re, im


def am(l, m):
    return Q(factorial(2*m)*factorial(l+m),
             4**m*factorial(m)**2*factorial(l-m))


def equal_poly(a, b):
    n = max(len(a), len(b))
    return all((a[j] if j < len(a) else 0) ==
               (b[j] if j < len(b) else 0) for j in range(n))


def run(n=16):
    p = legendre(n)
    moment_checks = 0
    for l in range(n):
        for m in range(l+1, n+1):
            wronskian = add(mul(p[l], deriv(p[m])),
                            scale(mul(deriv(p[l]), p[m]), -1))
            value = integral(mul([Q(1), Q(0), Q(-1)], wronskian))
            wanted = Q(4*(l+1)**2, (2*l+1)*(2*l+3)) if m == l+1 else Q(0)
            assert value == wanted, (l, m, value, wanted)
            moment_checks += 1
    modulus_checks = 0
    cross_checks = 0
    for l in range(n+1):
        re, im = h_poly(l)
        modulus = add(mul(re, re), mul(im, im))
        target = [Q(0)]*(2*l+1)
        for m in range(l+1):
            target[2*m] = am(l, m)
            assert target[2*m] > 0
            if m:
                assert am(l, m) == Q((2*m-1)*(l*(l+1)-m*(m-1)), 2*m)*am(l, m-1)
        assert equal_poly(modulus, target), l
        modulus_checks += 1
        rn, inn = h_poly(l+1)
        # Re(i Q_l(i*x) conjugate(Q_(l+1)(i*x))).
        cross = add(mul(re, inn), scale(mul(im, rn), -1))
        target_cross = [Q(0)]*(2*l+2)
        for m in range(l+1):
            target_cross[2*m+1] = (l+m+1)*am(l, m)
        assert equal_poly(cross, target_cross), l
        cross_checks += 1
    return {
        "status": "all_exact_algebra_checks_passed",
        "max_legendre_degree": n,
        "angular_pair_checks": moment_checks,
        "hankel_modulus_checks": modulus_checks,
        "adjacent_hankel_real_product_checks": cross_checks,
        "arithmetic": "fractions.Fraction; no floating point",
        "scope": "finite algebra checks only; the all-degree derivations are in RESULT.md",
        "parameter_search": False,
        "scattering_values_computed": False,
    }


if __name__ == "__main__":
    report = run()
    destination = Path(__file__).resolve().parent
    data = json.dumps(report, indent=2) + "\n"
    (destination / "identity_checks.json").write_text(data, encoding="utf-8")
    print(data, end="")
