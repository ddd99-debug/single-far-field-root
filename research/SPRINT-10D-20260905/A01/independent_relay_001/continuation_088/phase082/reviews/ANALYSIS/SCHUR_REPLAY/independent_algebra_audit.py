"""Independent rational checks of certificate endpoints and modal formulas."""
from fractions import Fraction as Q
from math import factorial, prod
from pathlib import Path
import json

data = json.loads(Path(__file__).with_name('RESONANT_SCHUR_EXACT.json').read_text())

def atan_bounds(n, terms):
    partial = sum((Q((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(terms)), Q(0))
    next_term = Q((-1)**terms, (2*terms+1)*n**(2*terms+1))
    return min(partial, partial+next_term), max(partial, partial+next_term)

lo5, hi5 = atan_bounds(5, 38)
lo239, hi239 = atan_bounds(239, 12)
raw_pi_lo, raw_pi_hi = 16*lo5-4*hi239, 16*hi5-4*lo239
assert Q(data['pi_bound']['lo']) <= raw_pi_lo <= raw_pi_hi <= Q(data['pi_bound']['hi'])
tan2 = (2*Q(1, 5))/(1-Q(1, 5)**2)
tan4 = (2*tan2)/(1-tan2**2)
assert tan2 == Q(5, 12) and tan4 == Q(120, 119)
assert (tan4-Q(1, 239))/(1+tan4*Q(1, 239)) == 1
assert 4*(Q(1, 5)-Q(1, 3*5**3))-Q(1, 239) > 0
assert Q(4, 5) < Q(3, 2)

endpoint_count = 0
def check_intervals(item):
    global endpoint_count
    if isinstance(item, dict):
        if 'lo' in item and 'hi' in item:
            lo, hi = Q(item['lo']), Q(item['hi'])
            assert lo <= hi
            for endpoint in [lo, hi]:
                den = endpoint.denominator
                assert den & (den-1) == 0 and den <= 2**180
            assert item['sign'] == ('+' if lo > 0 else '-' if hi < 0 else '?')
            coarse = item['coarse_unit_interval']
            if coarse is not None:
                assert coarse[0] <= lo <= hi < coarse[1]
            endpoint_count += 2
        for value in item.values():
            check_intervals(value)
    elif isinstance(item, list):
        for value in item:
            check_intervals(value)
check_intervals(data)

det_bounds = {1: (-2, -1), 2: (-7, -6), 4: (412, 413), 5: (6727, 6728), 6: (83336, 83337)}
eig_bounds = {0: (165903, 165904), 1: (-129365, -129364), 2: (55547, 55548), 3: (-9135, -9134)}
for group, bounds in [('nonresonant_low_degree_determinants_without_positive_factor', det_bounds),
                      ('normalized_degree3_eigenvalues', eig_bounds)]:
    for key, (lower, upper) in bounds.items():
        assert lower < Q(data[group][str(key)]['lo'])
        assert Q(data[group][str(key)]['hi']) < upper

# E_l=-(2l+1)(-1)^l Im S_l, independently derive each monomial.
expected_controls = {2: {1: -15}, 4: {1: -90, 3: 945},
                     6: {1: -273, 3: 16380, 5: -135135}}
for ell, expected in expected_controls.items():
    coefficients = {}
    for degree in range(1, ell+1, 2):
        imag_sign = (-1)**((degree-1)//2)
        coefficients[degree] = -(2*ell+1)*(-1)**ell*imag_sign*Q(
            factorial(ell+degree), factorial(degree)*factorial(ell-degree)*2**degree)
    assert coefficients == expected

# Independent Gaunt calculation via beta-moment recurrence, rather than
# integrating the expanded (1-t^2)^m polynomial used by the author script.
legendre = {2: {0: Q(-1, 2), 2: Q(3, 2)},
            4: {0: Q(3, 8), 2: Q(-30, 8), 4: Q(35, 8)},
            6: {0: Q(-5, 16), 2: Q(105, 16), 4: Q(-315, 16), 6: Q(231, 16)}}
derivatives = {0: {1: Q(-3, 2), 3: Q(5, 2)},
               1: {0: Q(-3, 2), 2: Q(15, 2)},
               2: {1: Q(15)}, 3: {0: Q(15)}}

def moment(power, order):
    if power % 2:
        return Q(0)
    return prod((Q(2*j+1, 2*order+2*j+3) for j in range(power//2)), start=Q(1))

for order, derivative in derivatives.items():
    den = sum((c*d*moment(i+j, order)
               for i, c in derivative.items() for j, d in derivative.items()), Q(0))
    assert den > 0
    for ell, polynomial in legendre.items():
        numerator = sum((c*d*v*moment(i+j+h, order)
                         for i, c in derivative.items() for j, d in derivative.items()
                         for h, v in polynomial.items()), Q(0))
        assert numerator/den == Q(data['normalized_Gaunt_coefficients'][str(order)][str(ell)])

print(json.dumps({'scope': 'Exact rational audit; no decimal evidence used',
                  'rational_endpoints_checked': endpoint_count,
                  'Machin_branch_and_outward_pi_enclosure': True,
                  'strict_integer_sign_enclosures': True,
                  'even_control_polynomials': True,
                  'independent_beta_moment_Gaunt_check': True}, indent=2))
