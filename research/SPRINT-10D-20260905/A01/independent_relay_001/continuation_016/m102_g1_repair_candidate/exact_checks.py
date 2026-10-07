"""Finite rational checks only; the infinite assertions are proved in PROOF.md."""
from fractions import Fraction as F
from math import factorial, comb
import json

rows = []
exp4_lower = sum((F(4) ** k / factorial(k) for k in range(5)), F(0))
assert exp4_lower == F(103, 3) and exp4_lower > 32
rows.append({'claim': 'first five exp(4) terms exceed 32',
             'exact': str(exp4_lower), 'margin': str(exp4_lower - 32)})
assert F(1, 4) - F(1, 16) == F(3, 16) > 0
assert F(16, 4) + 2 <= F(16, 2)
assert F(3, 2 * 16) < F(1, 2)
rows.append({'claim': 'v>=16 monotonicity and interval endpoint constants',
             'derivative_lower': '3/16', 'endpoint': '3/32'})
count = 0
for n in range(1, 81):
    for delta in (F(1, 100), F(1, 3), F(2, 5)):
        falling = 1
        value = F(0)
        for j in range(n + 1):
            if j:
                falling *= n - j + 1
            assert F(falling, factorial(j)) == comb(n, j)
            value += F(falling, factorial(j)) * delta ** j
        assert value == (1 + delta) ** n
        count += 1
rows.append({'claim': 'finite falling-factorial/Tonelli inner identity',
             'exact_cases': count})
print(json.dumps({'status': 'EXACT_FINITE_CHECKS_ONLY',
                  'not_an_infinite_certificate': True, 'checks': rows}, indent=2))
