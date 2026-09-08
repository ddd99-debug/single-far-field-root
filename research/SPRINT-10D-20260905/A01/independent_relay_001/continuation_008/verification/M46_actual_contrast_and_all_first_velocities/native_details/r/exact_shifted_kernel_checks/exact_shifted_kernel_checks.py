"""Exact finite checks of independently derived kernel coefficients.

These do not test the actual infinite solution, a reflected asymptotic,
or noncancellation. All infinite error estimates are in the full proof.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import hashlib
import json


def rising(x, n):
    value = Q(1)
    for j in range(n):
        value *= x + j
    return value


def odd_double_factorial(n):
    value = 1
    for j in range(1, n + 1, 2):
        value *= j
    return value


def main():
    leading_checks = 0
    beta_kernel_checks = 0
    for n in range(2, 49):
        d = Q(n * (n - 1), 2 * (2 * n + 1))
        angular = Q(factorial(2 * n + 4), 2 ** (n + 2) * factorial(n + 2) * factorial(n))
        df = odd_double_factorial(2*n-3) * odd_double_factorial(2*n-1) * odd_double_factorial(2*n+1)
        original = d * angular / df
        reduced = Q(n*(n-1)*(2*n-1)*(2*n+3), 2 * 4**n * factorial(n))
        reduced /= rising(Q(1, 2), n) * rising(Q(3, 2), n)
        assert original == reduced
        leading_checks += 1
        p7 = Q(n*(n-1)*(2*n-1)*(n+1)*(n+2)*(n+3)*(n+4), 48)
        original = d * (2*n-1) * rising(Q(5), n) / rising(Q(1, 2), n)
        reduced = p7 * rising(Q(1), n) / rising(Q(3, 2), n)
        assert original == reduced
        beta_kernel_checks += 1

    gegenbauer_checks = 0
    for r in range(41):
        left = rising(Q(5), 2*r) * rising(Q(1, 2), r)
        left /= factorial(2*r) * rising(Q(3), r)
        right = rising(Q(5, 2), r) / factorial(r)
        assert left == right
        gegenbauer_checks += 1

    triplication_checks = 0
    for n in range(49):
        assert factorial(3*n) == 3**(3*n) * factorial(n) * rising(Q(1, 3), n) * rising(Q(2, 3), n)
        triplication_checks += 1

    script = Path(__file__)
    result = {
        "status": "ALL_EXACT_FINITE_KERNEL_IDENTITIES_PASSED",
        "arithmetic": "Python standard-library integers and Fraction only",
        "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
        "actual_main_angular_weight_checks": leading_checks,
        "seven_degree_beta_kernel_factor_checks": beta_kernel_checks,
        "lambda_five_halves_gegenbauer_checks": gegenbauer_checks,
        "three_root_exponential_coefficient_checks": triplication_checks,
        "total": leading_checks + beta_kernel_checks + gegenbauer_checks + triplication_checks,
        "scope": "Finite exact normalization checks only. The full actual A5/A7 bootstrap, infinite-tail forward growth and reflected countertest are proved in the text. No actual-N numerical probe, fit, truncation, interval solver or native verifier was run."
    }
    script.with_suffix('.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()

