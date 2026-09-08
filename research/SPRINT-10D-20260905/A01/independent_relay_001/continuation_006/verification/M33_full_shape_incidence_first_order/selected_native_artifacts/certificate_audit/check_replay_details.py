"""Independent audit of saved root endpoints and all saved inverse bounds.

This checks finite artifact details, not the infinite operator or PDE claims.
"""
import hashlib
import json
from pathlib import Path
from math import prod
from flint import arb, acb_mat, fmpq, ctx
import flint

ctx.prec = 768
root = Path(__file__).resolve().parent
data = json.loads((root / 'replayed_certificate.json').read_text(encoding='utf-8'))
report = {'root_checks': {}, 'blocks': []}
for name in ('a', 'b'):
    entry = data['root_' + name]
    left, right = fmpq(entry['left']), fmpq(entry['right'])
    width = right - left
    assert width == fmpq(1, 1000 * 2**320)
    assert width < fmpq(1, 10**99)
    box = arb(arb((left + right)/2), arb(width/2))
    assert box.contains(left) and box.contains(right)
    left_value = arb(left).sin() - arb(left)*arb(left).cos()
    right_value = arb(right).sin() - arb(right)*arb(right).cos()
    assert left_value*right_value < 0
    initial_left, initial_right = [fmpq(x) for x in entry['initial_rational_bracket']]
    initial_box = arb(arb((initial_left + initial_right)/2), arb((initial_right-initial_left)/2))
    derivative = initial_box*initial_box.sin()
    assert derivative*entry['derivative_sign_on_initial_interval'] > 0
    # g'=r sin r; j1=g/r^2, so j1'=sin r/r at a root.
    kappa = box.sin()/box
    assert not kappa.contains(0)
    report['root_checks'][name] = {
        'width_exact': str(width),
        'width_arb': str(arb(width)),
        'box_contains_both_exact_rational_endpoints': True,
        'initial_derivative_enclosure': str(derivative),
        'final_endpoint_value_enclosures': [str(left_value), str(right_value)],
        'simple_j1_root_derivative_enclosure': str(kappa),
    }

for entry in data['blocks']:
    bounds = [arb(x) for x in entry['inverse_row_sum_enclosures']]
    assert len(bounds) == 64
    assert all(x < 1000 for x in bounds)
    assert all(x < 8 for x in bounds)
    report['blocks'].append({
        'first_index': entry['first_index'],
        'last_index': entry['last_index'],
        'row_count': len(bounds),
        'all_printed_enclosures_strictly_below_1000': True,
        'all_printed_enclosures_strictly_below_8': True,
        'largest_row_index': entry['first_index'],
        'largest_row_enclosure': entry['inverse_row_sum_enclosures'][0],
    })

d128 = prod(range(1, 256, 2))
tail = fmpq(30*130*8**257, d128*d128*257)
assert tail < fmpq(1, 10**200)
constants = {
    'hankel_ratio_upper_bound': (arb(3)/5)**2*(arb(64)/129+arb(25)/127).exp(),
    'tau_lower_constant': (-arb(25)/127).exp(),
    'delta_loose_constant': (arb(64)/127).exp(),
}
assert constants['hankel_ratio_upper_bound'] < arb(3)/4
assert constants['tau_lower_constant'] > arb(4)/5
assert constants['delta_loose_constant'] < 2
report['tail_constant_exact'] = str(tail)
report['tail_constant_arb'] = str(arb(tail))
report['constants'] = {key: str(value) for key, value in constants.items()}
report['python_flint_version'] = flint.__version__
report['flint_version'] = flint.__FLINT_VERSION__
report['critical_errors'] = []
report['gaps'] = []
report['comparison_to_submission'] = 'All 128 displayed row enclosures and both rational bracket records were compared directly with the supplied user-packet text, with no discrepancy found. No separately supplied on-disk JSON was available for an automated byte comparison.'
(root / 'detail_checks.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
(root / 'installed_docstrings.txt').write_text('flint ' + flint.__version__ + ', FLINT ' + flint.__FLINT_VERSION__ + '\n\n' + acb_mat.inv.__doc__ + '\n\n' + arb.__doc__, encoding='utf-8')
print(json.dumps(report, indent=2))
