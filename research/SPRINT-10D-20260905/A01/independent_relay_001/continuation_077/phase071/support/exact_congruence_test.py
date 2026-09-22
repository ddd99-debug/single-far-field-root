"""Finite diagnostics only; the all-mode claim is established in RESULT.md."""
from fractions import Fraction
from math import isqrt
import json

def solutions(b, stop):
    result = []
    for n in range(3, stop + 1, 3):
        rhs = Fraction(1, 4) + b * (n + 1) * (n + 2)
        if rhs.denominator == 1:
            m = isqrt(rhs.numerator)
            if m * m == rhs.numerator:
                result.append([n, m])
    return result

test_stop = 300000
b = Fraction(7, 16)
hits = solutions(b, test_stop)
assert hits[0] == [3, 3]
assert all(m % 3 == 0 for n, m in hits)
general_family = []
for modulus in range(3, 31, 3):
    parameter = Fraction(4 * modulus * modulus - 1, 80)
    assert Fraction(1, 4) + 20 * parameter == modulus * modulus
    family_hits = solutions(parameter, 30000)
    assert all(m % 3 == 0 for n, m in family_hits)
    general_family.append({"N": modulus, "b": str(parameter), "hits": family_hits})

# Hostile test of a tempting invalid stronger claim: 3|N need not force N|m.
false_strengthenings = []
for modulus in range(6, 31, 3):
    parameter = Fraction(4 * modulus * modulus - 1, 80)
    for n, m in solutions(parameter, test_stop):
        if m % modulus:
            false_strengthenings.append({"N": modulus, "b": str(parameter), "n": n, "m": m})
            break

print(json.dumps({"arithmetic": "exact Python integers and Fraction", "b": str(b), "N": 3,
                  "n_max": test_stop, "positive_m_hits": hits,
                  "general_family_tests": general_family,
                  "false_claim_N_divides_all_m_witnesses": false_strengthenings}, indent=2))
