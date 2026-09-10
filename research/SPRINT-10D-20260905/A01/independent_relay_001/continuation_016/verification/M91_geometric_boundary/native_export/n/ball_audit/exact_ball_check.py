from fractions import Fraction as F
from math import factorial
import sys

x = F(9, 14)
r = F(7, 25) * x
tail = F(5, 3) * x*x / (1-r)
leading_squared = 1 / (1+x*x)
delta = F(1, 1000)
margin = leading_squared - (tail+delta)**2
assert 0 < r < 1
assert tail == F(3375, 4018)
assert leading_squared == F(196, 277)
assert margin == F(391812880563, 1117994437000000)
assert margin > 0
print('EXACT_RATIONAL_CHECK_PASS')
print('x endpoint =', x)
print('tail ratio =', r)
print('infinite tail bound =', tail)
print('squared leading lower bound =', leading_squared)
print('margin =', margin)

# Finite exact consistency tests of the all-order coefficient recurrence.
# The arbitrary-degree proof is the analytic argument in BALL_AUDIT.md;
# finite tests alone do not certify an all-degree identity.
for ell in range(101):
    current = F(1)
    for n in range(ell+1):
        formula = F(factorial(2*n)*factorial(ell+n),
                    4**n*factorial(n)**2*factorial(ell-n))
        assert current == formula
        if n < ell:
            current *= F((2*n+1)*(ell-n)*(ell+n+1), 2*(n+1))
print('EXACT_COEFFICIENT_RECURRENCE_CHECK_PASS: ell=0..100')
print('Python:', sys.version)
print('Executable:', sys.executable)
print('These are exact scalar/finite checks, not a formal theorem verifier.')
