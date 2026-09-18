"""Verifier-side exact checks of the submitted certificate and input shape.
No changes to the submitted exact_trace.py. No approximate transcendental checks.
"""
import ast
import json
import pathlib
import sys
from fractions import Fraction
import exact_trace as supplied

BASE = pathlib.Path(__file__).resolve().parent
def read(name):
    return json.loads((BASE / name).read_text(encoding='utf8'))

data = read('candidate_inputs.json')
assert [v['case'] for v in data['candidates']] == ['pa2', 'pb3']
for item in data['candidates']:
    assert item['M'] == 24 and item['N'] == 6 and item['side'] == 1
    assert len(item['c']) == 25 and len(item['f']) == len(item['g']) == 7
    assert all(len(z) == 2 and all(isinstance(t, str) for t in z) for z in item['c'])
    assert all(isinstance(t, str) for t in item['f'] + item['g'])
    assert -1 < Fraction(item['mu_numerator'], item['mu_denominator']) < 1
tree = ast.parse((BASE / 'exact_trace.py').read_text(encoding='utf8'))
assert not any(isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)) for n in ast.walk(tree))

actual = read('exact_trace.json')
expected = read('expected_certificate.json')
assert actual == expected, 'Submitted certificate does not match actual reproduction'
assert read('reproduction.log') == actual, 'Raw stdout differs from written certificate'

def bounds(record):
    denominator = 1 << record['denominator_power_of_two']
    return Fraction(int(record['lo_integer']), denominator), Fraction(int(record['hi_integer']), denominator)

coarse = {
    'pa2': {'real_trace': ('0.012', '0.013'), 'imag_trace': ('-1.696', '-1.695')},
    'pb3': {'real_trace': ('-1.024', '-1.023'), 'imag_trace': ('1.571', '1.572')}
}
for record in actual['records']:
    for field in ('radius', 'real_trace', 'imag_trace'):
        entry = record[field]
        low, high = bounds(entry)
        assert Fraction(entry['decimal_lower']) <= low <= high <= Fraction(entry['decimal_upper'])
        if field != 'radius':
            strict_low, strict_high = map(Fraction, coarse[record['case']][field])
            assert strict_low < low <= high < strict_high

# Record each executed complex-denominator guard, rather than trusting output flags.
guards = []
original_cdiv = supplied.cdiv
def observed_cdiv(a, b):
    den = b[0] * b[0] + b[1] * b[1]
    assert den.lo > 0
    guards.append({'lo_integer': str(den.lo), 'hi_integer': str(den.hi), 'denominator_power_of_two': supplied.BITS})
    return original_cdiv(a, b)
supplied.cdiv = observed_cdiv

sigmoid_calls = []
original_sigmoid = supplied.sigmoid
def observed_sigmoid(x):
    branch = 'positive_bound' if x.lo >= 100 * supplied.Q else 'negative_bound' if x.hi <= -100 * supplied.Q else 'full_exponential'
    sigmoid_calls.append({'argument': supplied.output(x), 'branch': branch})
    return original_sigmoid(x)
supplied.sigmoid = observed_sigmoid
assert supplied.run(data) == actual
assert len(guards) == 50
assert guards[:25] == guards[25:]

result = {
    'interpreter': sys.executable,
    'python_version': sys.version,
    'assertions_enabled': __debug__,
    'input_source': 'Complete candidate JSON supplied in current user proof; whitespace compacted, decimal strings retained.',
    'expected_source': 'Complete actual-certificate JSON supplied in current user proof; whitespace compacted.',
    'full_certificate_object_equal': True,
    'all_12_raw_integer_endpoints_equal': True,
    'all_outward_decimal_displays_valid': True,
    'all_four_strict_component_enclosures_valid': True,
    'executed_complex_divisions': len(guards),
    'normalizing_denominator_intervals_by_l': guards[:25],
    'sigmoid_calls_in_f_g_order': sigmoid_calls,
    'scope': 'Exact specified-field certificate only; no optimizer or actual Dirichlet far-field conclusion.'
}
(BASE / 'reproduction_audit.json').write_text(json.dumps(result, indent=2), encoding='utf8')
print(json.dumps({k: v for k, v in result.items() if k not in ('normalizing_denominator_intervals_by_l', 'sigmoid_calls_in_f_g_order')}, indent=2))
