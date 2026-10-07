"""Exact finite algebra checks; not a numerical test of actual N growth.

Python standard library only. The complete all-index bounds are in the proof.
All arithmetic below is Fraction/integer. No spherical mode truncation is
used to infer nonrange or noncancellation.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import hashlib
import json


def rising(x, n):
    out = Q(1)
    for j in range(n):
        out *= x + j
    return out


def mul(a, b, degree):
    out = [Q(0)] * (degree + 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            if i + j <= degree:
                out[i + j] += ai * bj
    return out


def inverse(a, degree):
    assert a[0] == 1
    out = [Q(1)] + [Q(0)] * degree
    for n in range(1, degree + 1):
        out[n] = -sum(a[j] * out[n - j] for j in range(1, n + 1))
    return out


def rho_series(A, degree):
    exp_half = [Q(1, 2**n * factorial(n)) for n in range(degree + 1)]
    exp_minus_one = [Q(0)] + [Q(1, factorial(n)) for n in range(1, degree + 1)]
    power = [Q(1)] + [Q(0)] * degree
    acc = [Q(0)] * (degree + 1)
    for j in range(degree + 1):
        factor = Q(A ** (j + 1), factorial(j) * factorial(j + 1))
        acc = [v + factor * p for v, p in zip(acc, power)]
        power = mul(power, exp_minus_one, degree)
    return mul(exp_half, acc, degree)


def u_inverse_degree_series(A, degree):
    # Exact formal expansion of sum_m A^m/(m! product_{r<m}(l-r-1/2)).
    out = [Q(1)] + [Q(0)] * degree
    for m in range(1, degree + 1):
        term = [Q(1)] + [Q(0)] * (degree - m)
        for r in range(m):
            geom = [Q(2 * r + 1, 2) ** j for j in range(degree - m + 1)]
            term = mul(term, geom, degree - m)
        for n, c in enumerate(term):
            out[n + m] += Q(A**m, factorial(m)) * c
    return out


def resolvent(ra, rb, degree):
    # Taylor coefficients of m+ra*m=rb-ra. Convolution of y^i and y^j
    # is i!j!/(i+j+1)! times y^(i+j+1).
    out = [Q(0)] * (degree + 1)
    for n in range(degree + 1):
        lower = sum(
            ra[i] * out[n - 1 - i] * Q(factorial(i) * factorial(n - 1 - i), factorial(n))
            for i in range(n)
        )
        out[n] = rb[n] - ra[n] - lower
    return out


def run():
    beta_count = 0
    for ell in range(1, 41):
        for m in range(1, ell + 1):
            hypergeom = Q((-1) ** m, factorial(m)) / rising(Q(1, 2) - ell, m)
            integrated_density = Q(1, factorial(m)) / rising(Q(ell - m, 1) + Q(1, 2), m)
            assert hypergeom == integrated_density
            beta_count += 1

    angular_count = 0
    for r in range(41):
        lhs = rising(Q(3), 2 * r) * rising(Q(1, 2), r)
        lhs /= factorial(2 * r) * rising(Q(2), r)
        rhs = rising(Q(3, 2), r) / factorial(r)
        assert lhs == rhs
        angular_count += 1

    degree = 8
    rhos = {A: rho_series(A, degree - 1) for A in range(degree + 1)}
    us = {A: u_inverse_degree_series(A, degree) for A in range(degree + 1)}
    rho_checks = 0
    for A in range(degree + 1):
        for n in range(degree):
            assert factorial(n) * rhos[A][n] == us[A][n + 1]
            rho_checks += 1

    quotient_checks = 0
    for A in range(degree + 1):
        for B in range(degree + 1):
            m = resolvent(rhos[A], rhos[B], degree - 1)
            quotient = mul(us[B], inverse(us[A], degree), degree)
            for n in range(degree):
                assert factorial(n) * m[n] == quotient[n + 1]
                quotient_checks += 1
            delta = Q(B - A)
            assert m[0] == delta
            assert m[1] == delta / 2 + delta * delta / 2
            # ell=n+1 shift: delta/ell +(delta/2+delta^2/2)/ell^2.
            shifted_second = -m[0] + m[1]
            assert shifted_second == delta * delta / 2 - delta / 2

    script = Path(__file__)
    result = {
        "status": "ALL_EXACT_FINITE_ALGEBRA_CHECKS_PASSED",
        "arithmetic": "Python standard-library integer and Fraction only",
        "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
        "beta_integral_coefficients": beta_count,
        "gegenbauer_integral_coefficients": angular_count,
        "rho_vs_normalized_y_formal_coefficients": rho_checks,
        "volterra_vs_quotient_formal_coefficients": quotient_checks,
        "maximum_inverse_degree_order": degree,
        "formal_parameter_grid": "A=R_a^2/4, B=R_b^2/4 independently 0,...,8",
        "grid_scope": "Each checked coefficient is polynomial of degree at most 8 separately in A and B; the 9x9 rational grid also certifies the corresponding finite polynomial identities.",
        "density_endpoint": {
            "rho_R(0)": "R^2/4",
            "rho_R_prime(0)": "R^2/8+R^4/32",
            "m(0)": "(b^2-a^2)/4",
            "m_prime(0)": "(b^2-a^2)/8+(b^2-a^2)^2/32",
            "shifted_l=n+1_second": "(b^2-a^2)^2/32-(b^2-a^2)/8"
        },
        "not_tested": "No actual-N asymptotic, noncancellation, interval quadrature, high-mode truncation or native verifier. Infinite-tail and growth claims require the written proof."
    }
    output = script.with_suffix('.json')
    output.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    run()

