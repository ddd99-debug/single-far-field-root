"""Independent exact rational reproduction; no physical field approximation."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json

root = Path(__file__).resolve().parent
unit = [(F(1), F(0)), (F(0), F(1)), (F(-1), F(0)), (F(0), F(-1))]

def coefficients(kind, count):
    result = []
    for n in range(count):
        if kind == 'outer':
            a, b = unit[(n + 1) % 4]
            c = (F(1) - F(3 ** n, 3)) / factorial(n)
        else:
            a, b = unit[n % 4]
            c = (F(1) + F((-2) ** n, 2)) / factorial(n)
        result.append({'n': n, 'real': str(a * c), 'imag': str(b * c)})
    return result

expected_outer = [('0','2/3'),('0','0'),('0','1'),('-4/3','0'),('0','-13/12'),('2/3','0'),('0','121/360'),('-13/90','0'),('0','-1093/20160')]
expected_inner = [('3/2','0'),('0','0'),('-3/2','0'),('0','1/2'),('3/8','0'),('0','-1/8'),('-11/240','0'),('0','1/80')]

for kind, expected in [('outer', expected_outer), ('inner', expected_inner)]:
    actual = coefficients(kind, len(expected))
    assert [(r['real'], r['imag']) for r in actual] == expected
    v = tuple(F(actual[2][key]) for key in ['real', 'imag'])
    w = tuple(F(actual[3][key]) for key in ['real', 'imag'])
    determinant = v[0] * w[1] - v[1] * w[0]
    assert determinant == (F(4, 3) if kind == 'outer' else F(-3, 4))
    result = {'status':'EXACT_FINITE_DIAGNOSTIC_ONLY', 'kind':kind,
              'all_displayed_coefficients_match':True, 'coefficients':actual,
              'quadratic_cubic_determinant':str(determinant),
              'physical_field_computed':False, 'physical_existence_asserted':False}
    (root / (kind + '_diagnostic.json')).write_text(json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(result))

print('PASS: all 17 displayed Taylor coefficients and both determinants match exactly.')
