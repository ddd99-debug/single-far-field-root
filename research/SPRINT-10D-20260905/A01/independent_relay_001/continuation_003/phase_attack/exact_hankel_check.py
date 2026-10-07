"""Exact rational checks of the finite Hankel modulus coefficients.

This is an algebraic cross-check of a proved identity, not a scattering-root
certificate and not a replacement for the fresh proof verifier.
"""
from fractions import Fraction
from math import factorial
from pathlib import Path
import json


def check_degree(ell):
    # h_l(z)=(-i)^(l+1)e^(iz)/z * sum c_m (i/z)^m.
    c = [Fraction(factorial(ell+m), factorial(m)*factorial(ell-m)*2**m)
         for m in range(ell+1)]
    checks = []
    for power in range(2*ell+1):
        alternating = sum(
            ((-1)**q)*c[power-q]*c[q]
            for q in range(max(0,power-ell), min(ell,power)+1)
        )
        if power % 2:
            assert alternating == 0
        else:
            j = power//2
            product_coefficient = ((-1)**j)*alternating
            formula = Fraction(factorial(ell+j)*factorial(2*j),
                               factorial(ell-j)*2**(2*j)*factorial(j)**2)
            assert product_coefficient == formula
            assert formula > 0
            checks.append(str(formula))
    return {'ell':ell,'positive_Q_coefficients':checks}


def main():
    result = {
        'status':'EXACT_RATIONAL_ALGEBRA_CHECK',
        'scope':'finite Hankel modulus polynomial only',
        'degrees':[check_degree(ell) for ell in range(13)],
        'physical_vortex_certified_by_this_program':False,
        'native_verifier_run':False,
    }
    path=Path(__file__).with_name('exact_hankel_check.json')
    path.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print('Exact rational product identity and positive coefficients passed for l=0,...,12.')


if __name__=='__main__':main()
