"""Verifier supplement: compare submitted endpoints and record denominator guards.
This does not alter the submitted certificate source or coefficient inputs.
Run using the already installed interpreter with assertions enabled.
"""
import ast
import json
import pathlib
import platform
import sys
from fractions import Fraction
import exact_trace as certificate

BASE = pathlib.Path(__file__).resolve().parent
# Endpoints and decimal displays transcribed from the user's submitted output.
EXPECTED = {
    'pa2': {
        'radius': (
            '981858725733169197330817914518432516662171452817042717867036432670428655529211',
            '981858725733169197330817914518432516662171452817042717867036432670428655529564',
            '8.479497452721', '8.479497452722'),
        'real_trace': (
            '1421079957049871404633136886479251180411915973092715103176340989935547154454',
            '1421079957049871404633136886479251180411915973510063092298317264553905414060',
            '0.012272686039', '0.012272686040'),
        'imag_trace': (
            '-196312192288778347148820093999871443527794277346247608155794760467715276281245',
            '-196312192288778347148820093999871443527794277346040370359081506864330444634356',
            '-1.695385182027', '-1.695385182026'),
    },
    'pb3': {
        'radius': (
            '1286916252287974964782556340198206292060827963456746279895961901781969971950573',
            '1286916252287974964782556340198206292060827963456746279895961901781969971950800',
            '11.114025671049', '11.114025671050'),
        'real_trace': (
            '-118464120258058661456211591286852509911330050021198100521254753534259419596568',
            '-118464120258058661456211591286852509911330050014672911638723939637740068025630',
            '-1.023076110280', '-1.023076110279'),
        'imag_trace': (
            '181985785135727628736769556531121012835095006104039460933071313783690046084788',
            '181985785135727628736769556531121012835095006105630373097988399750529231858981',
            '1.571659915063', '1.571659915064'),
    },
}
COARSE = {
    'pa2': {'real_trace': ('0.012', '0.013'), 'imag_trace': ('-1.696', '-1.695')},
    'pb3': {'real_trace': ('-1.024', '-1.023'), 'imag_trace': ('1.571', '1.572')},
}

def main():
    assert __debug__, 'Assertions must be enabled.'
    source = (BASE / 'exact_trace.py').read_text(encoding='utf8')
    tree = ast.parse(source)
    assert not any(isinstance(n, ast.Constant) and isinstance(n.value, (float, complex))
                   for n in ast.walk(tree))
    data = json.loads((BASE / 'candidate_inputs.json').read_text(encoding='utf8'))
    actual = json.loads((BASE / 'exact_trace.json').read_text(encoding='utf8'))
    expected = {
        'arithmetic': 'exact outward integer intervals', 'BITS': 256,
        'sine_cosine_terms': 101, 'positive_exp_terms': 501,
        'status': 'EXACT_REJECTION_OF_SPECIFIED_FINITE_FIELD_WALL_TRIPLES_ONLY',
        'records': [],
    }
    for case, numerator in [('pa2', -1891), ('pb3', -1913)]:
        record = {'case': case, 'mu': [numerator, 2048], 'side': 1,
                  'max_component_strictly_greater_than_half': True,
                  'all_25_normalizing_denominators_positive': True}
        for field, (lo, hi, dec_lo, dec_hi) in EXPECTED[case].items():
            record[field] = {'lo_integer': lo, 'hi_integer': hi,
                             'denominator_power_of_two': 256,
                             'decimal_lower': dec_lo, 'decimal_upper': dec_hi}
        expected['records'].append(record)
    assert actual == expected, 'Submitted certificate differs from rerun.'
    (BASE / 'submitted_certificate.json').write_text(json.dumps(expected, indent=2), encoding='utf8')
    for record in actual['records']:
        for field, (lo, hi) in COARSE[record['case']].items():
            v = record[field]
            assert Fraction(lo) < Fraction(int(v['lo_integer']), certificate.Q)
            assert Fraction(int(v['hi_integer']), certificate.Q) < Fraction(hi)

    guards = []
    for l, h in enumerate(certificate.hankel(24, certificate.I.rational(3))):
        den = h[0] * h[0] + h[1] * h[1]
        assert den.lo > 0
        guards.append({'l': l, 'squared_modulus_interval': certificate.output(den)})
    inputs = []
    for item in data['candidates']:
        assert item['M'] == 24 and item['N'] == 6 and item['side'] == 1
        assert len(item['c']) == 25 and len(item['f']) == len(item['g']) == 7
        assert all(len(z) == 2 and all(isinstance(v, str) for v in z) for z in item['c'])
        assert all(isinstance(v, str) for v in item['f'] + item['g'])
        mu = Fraction(item['mu_numerator'], item['mu_denominator'])
        assert -1 < mu < 1
        p = certificate.legendre(24, mu)
        values = {}
        for label in ['f', 'g']:
            exact = sum(Fraction(v) * p[l] for l, v in enumerate(item[label]))
            enclosure = sum((certificate.I.rational(v) * p[l]
                             for l, v in enumerate(item[label])), certificate.ZERO)
            assert Fraction(enclosure.lo, certificate.Q) <= exact <= Fraction(enclosure.hi, certificate.Q)
            values[label] = {'exact_rational': str(exact), 'enclosure': certificate.output(enclosure)}
        inputs.append({'case': item['case'], 'mu': str(mu), 'real_polynomials': values})
    evidence = {
        'interpreter': sys.executable, 'python_version': platform.python_version(),
        'assertions_enabled': __debug__, 'submitted_json_exact_match': True,
        'all_four_strict_component_enclosures_verified': True,
        'source_float_or_complex_literals': 0,
        'normalizing_denominators': guards, 'input_checks': inputs,
        'scope': 'Two fixed field/wall trials only; no new model call or floating approximation.',
    }
    (BASE / 'audit_evidence.json').write_text(json.dumps(evidence, indent=2), encoding='utf8')
    print(json.dumps(evidence, indent=2))

if __name__ == '__main__':
    main()
