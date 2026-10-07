"""Independent exact finite checks; the all-degree proof is in the review."""
from fractions import Fraction
from math import factorial, prod
import json

def add(a, b):
    n = max(len(a), len(b))
    return [tuple((a[j][q] if j < len(a) else 0) +
                  (b[j][q] if j < len(b) else 0) for q in (0, 1))
            for j in range(n)]

def negative(a):
    return [(-x, -y) for x, y in a]

def multiply(a, b):
    out = [(0, 0) for _ in range(len(a) + len(b) - 1)]
    for j, (x, y) in enumerate(a):
        for h, (v, w) in enumerate(b):
            old_re, old_im = out[j+h]
            out[j+h] = (old_re + x*v-y*w, old_im + x*w+y*v)
    return out

# H_l(z)=exp(iz)/z P_l(1/z), exact Gaussian-integer polynomials.
polys = [[(0, -1)], [(-1, 0), (0, -1)]]
for ell in range(1, 20):
    shifted = [(0, 0)] + [((2*ell+1)*x, (2*ell+1)*y)
                           for x, y in polys[ell]]
    polys.append(add(shifted, negative(polys[ell-1])))

for ell, poly in enumerate(polys):
    modulus = multiply(poly, [(x, -y) for x, y in poly])
    for degree, (real, imag) in enumerate(modulus):
        assert imag == 0
        if degree % 2:
            assert real == 0
        else:
            j = degree // 2
            expected = Fraction(factorial(ell+j)*factorial(2*j),
                                factorial(ell-j)*factorial(j)**2*2**(2*j))
            assert real == expected > 0
            if j < ell:
                nxt = Fraction(factorial(ell+j+1)*factorial(2*j+2),
                               factorial(ell-j-1)*factorial(j+1)**2*2**(2*j+2))
                assert nxt == expected*Fraction((2*j+1)*(ell-j)*(ell+j+1),
                                                 2*(j+1))
    double_factorial = prod(range(1, 2*ell, 2))
    assert modulus[2*ell] == (double_factorial**2, 0)

gammas = [Fraction(2, 3)+Fraction(1, 1000), Fraction(1), Fraction(2), Fraction(10)]
exponents = []
for gamma in gammas:
    powers = [gamma-Fraction(2, 3), 2*gamma-Fraction(4, 3), gamma-Fraction(1, 3)]
    assert all(p > 0 for p in powers)
    exponents.append({'gamma': str(gamma), 'powers': [str(p) for p in powers]})

assert Fraction(1, 6)-Fraction(1, 45) > Fraction(1, 8)
assert Fraction(299, 42)**2 < 56
print(json.dumps({'scope': 'Exact finite algebra checks; not numerical PDE certification',
                  'modulus_polynomial_degrees_checked': list(range(len(polys))),
                  'positive_recurrence_and_last_coefficient': True,
                  'rate_exponents': exponents}, indent=2))
