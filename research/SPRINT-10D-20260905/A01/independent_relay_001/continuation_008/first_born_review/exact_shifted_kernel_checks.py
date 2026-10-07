"""Independent finite exact checks for the new shifted angular kernel.

The all-index identities and growth estimates are proved in AUDIT.md.
This replay checks their finite algebra and is not an asymptotic certificate.
Only Python integers and Fraction are used; no imports of author code.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import hashlib
import json


def rising(a, n):
    result = Q(1)
    for j in range(n):
        result *= a + j
    return result


def double_factorial_odd(n):
    assert n >= -1 and n % 2 == 1
    result = 1
    for j in range(1, n + 1, 2):
        result *= j
    return result


def p7(n):
    return Q(n * (n - 1) * (2 * n - 1) * (n + 1) *
             (n + 2) * (n + 3) * (n + 4), 48)


def derivative_legendre(n):
    # Coefficients of P_(n+2)'' in ascending powers of t.
    ell = n + 2
    result = [Q(0)] * (n + 1)
    for r in range(ell // 2 + 1):
        power = ell - 2 * r
        if power < 2:
            continue
        value = Q((-1) ** r * factorial(2 * ell - 2 * r),
                  2 ** ell * factorial(r) * factorial(ell - r) *
                  factorial(power))
        result[power - 2] += value * power * (power - 1)
    return result


def angular_moment_polynomial(n):
    # E[(t+u sqrt(t^2-1))^n] for E[u^(2r)]=(1/2)_r/(3)_r.
    result = [Q(0)] * (n + 1)
    for r in range(n // 2 + 1):
        outer = Q(factorial(n), factorial(2 * r) * factorial(n - 2 * r))
        outer *= rising(Q(1, 2), r) / rising(Q(3), r)
        for j in range(r + 1):
            power = n - 2 * r + 2 * j
            result[power] += outer * Q(factorial(r), factorial(j) * factorial(r - j)) * (-1) ** (r - j)
    return result


def run():
    angular_count = 0
    h_count = 0
    leading_count = 0
    beta_count = 0
    for n in range(41):
        lhs = derivative_legendre(n)
        angular = angular_moment_polynomial(n)
        factor = 3 * rising(Q(5), n) / factorial(n)
        assert lhs == [factor * x for x in angular]
        angular_count += 1

        # Three beta moments convert the cubic-root B kernel into H.
        b_n = Q(3 ** (3 * n), factorial(3 * n))
        moments = (rising(Q(1, 3), n) / rising(Q(1, 2), n) *
                   rising(Q(2, 3), n) / rising(Q(3, 2), n) *
                   rising(Q(1), n) / rising(Q(3, 2), n))
        h_n = p7(n) * b_n * moments
        if n < 2:
            assert h_n == 0
        else:
            d_n = Q(n * (n - 1), 2 * (2 * n + 1))
            prod = (double_factorial_odd(2 * n - 3) *
                    double_factorial_odd(2 * n - 1) *
                    double_factorial_odd(2 * n + 1))
            # h_n/8^n is the coefficient before -3 gamma and (-i chi^3 v)^n.
            target = d_n * rising(Q(5), n) / (factorial(n) * prod)
            assert h_n / (8 ** n) == target
            h_count += 1
            actual_leading = d_n * lhs[n] / prod
            formula = (Q(1, 4 ** n) *
                       Q(n * (n - 1) * (2 * n - 1) * (2 * n + 3), 2) /
                       (factorial(n) * rising(Q(1, 2), n) * rising(Q(3, 2), n)))
            assert actual_leading == formula
            leading_count += 1

        assert b_n == 1 / (factorial(n) * rising(Q(1, 3), n) * rising(Q(2, 3), n))
        beta_count += 1

    record = {
        "status": "ALL_EXACT_FINITE_CHECKS_PASSED",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "arithmetic": "standard-library integer and Fraction",
        "angular_full_polynomial_identities_n_0_through_40": angular_count,
        "h_kernel_factor_8_identities_n_2_through_40": h_count,
        "leading_coefficient_3_6_identities_n_2_through_40": leading_count,
        "cubic_root_filter_coefficient_identities_n_0_through_40": beta_count,
        "not_claimed": ["all-index proof from finite checks", "actual reflected asymptotic", "actual N noncancellation", "native verifier verdict"]
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    run()
