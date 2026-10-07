"""Independent exact verification of the arithmetic supplied in this run."""
from fractions import Fraction as Q
import json

def add(a, b):
    c = dict(a)
    for j, v in b.items():
        c[j] = c.get(j, Q(0)) + v
    return {j: v for j, v in c.items() if v}

polynomials = {0: {}, 1: {1: Q(-1)}}
for degree in range(1, 5):
    shifted = {power + 1: (2 * degree + 1) * value
               for power, value in polynomials[degree].items()}
    negative_previous = {power: -value
                         for power, value in polynomials[degree - 1].items()}
    polynomials[degree + 1] = add(shifted, negative_previous)
expected = {
    1: {1: Q(-1)},
    2: {2: Q(-3)},
    3: {1: Q(1), 3: Q(-15)},
    4: {2: Q(10), 4: Q(-105)},
    5: {1: Q(-1), 3: Q(105), 5: Q(-945)},
}
assert all(polynomials[degree] == expected[degree] for degree in expected)
pi_lower = 16 * (Q(1, 5) - Q(1, 3 * 125)) - 4 * Q(1, 239)
pi_upper = 16 * Q(1, 5) - 4 * (Q(1, 239) - Q(1, 3 * 239**3))
assert 3 < pi_lower < pi_upper < Q(16, 5)
gaps = {
    'l3_numerator': Q(36) - 15,
    'l4_numerator': 10 * Q(36) - 105,
    'l5_numerator': -Q(1024, 25)**2 + 105 * Q(36) - 945,
    'l6_energy': 42 - Q(129, 20)**2,
}
assert gaps == {'l3_numerator': Q(21), 'l4_numerator': Q(255),
                'l5_numerator': Q(723299, 625), 'l6_energy': Q(159, 400)}
assert all(value > 0 for value in gaps.values())
print(json.dumps({
    'status': 'all exact arithmetic assertions passed',
    'arithmetic': 'fractions only; no numerical PDE or truncated-spectrum inference',
    'polynomials_in_inverse_z': {
        str(degree): {str(power): str(value) for power, value in terms.items()}
        for degree, terms in polynomials.items() if degree > 0},
    'pi_Machin_lower': str(pi_lower),
    'pi_Machin_upper': str(pi_upper),
    'strict_positive_gaps': {key: str(value) for key, value in gaps.items()},
}, indent=2))
