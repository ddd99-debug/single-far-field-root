"""Reproducible arithmetic diagnostic, NOT a physical-obstacle certificate.

Auxiliary square cross-section (0, pi)^2, k=sqrt(3), depths 5 and 5+pi.
The sole propagating (1,1) channel repeats exactly by cot(x+pi)=cot(x).
All other channels have exact positive mismatch given in RESULT.md.
Decimal evaluations illustrate size; the positivity and complete tail bound
are analytical. No third-party package is used.
"""
from decimal import Decimal, localcontext
from pathlib import Path
import json

OUT = Path(__file__).resolve().parent
PI = Decimal('3.1415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679')


def mismatch(alpha, l1, delta):
    x = (-2 * alpha * l1).exp()
    y = (-2 * alpha * delta).exp()
    return 2 * alpha * x * (1 - y) / ((1 - x) * (1 - x * y))


with localcontext() as ctx:
    ctx.prec = 90
    rows = []
    for n in [2, 3, 5, 10, 20, 40, 80]:
        alpha = Decimal(n * n - 2).sqrt()
        gap = mismatch(alpha, Decimal(5), PI)
        rows.append({'mode': [1, n], 'alpha': str(alpha),
                     'positive_gap': str(gap),
                     'inverse_gap': str(1 / gap),
                     'log10_inverse_gap': str(-(gap.ln() / Decimal(10).ln()))})
    tail_bounds = []
    for n in [2, 5, 10, 20, 40]:
        a = Decimal((n + 1) ** 2 - 2).sqrt()
        x = (-10 * a).exp()
        upper = 2 * a * x / (1 - x) ** 2
        tail_bounds.append({'retained_square_modes': n,
                            'omitted_modes': 'max(m,n)>N',
                            'complete_L2_operator_tail_upper_bound_evaluation': str(upper)})
    report = {
        'status': 'ARITHMETIC_DIAGNOSTIC_NOT_CERTIFIED_NUMERIC',
        'geometry': 'auxiliary square straight tube with flat caps; not C-infinity',
        'incident_loading': 'none prescribed; operator diagnostic, not physical trace',
        'k_squared': 3,
        'depths': ['5', '5+pi'],
        'propagating_mode': [1, 1],
        'propagating_gap': 'exactly zero by cot periodicity',
        'all_other_modes_gap': 'strictly positive analytically',
        'decimal_precision': 90,
        'pi_input': str(PI),
        'pi_status': 'rounded decimal, not an interval certificate',
        'rows': rows,
        'complete_tail_bounds': tail_bounds,
    }
    target = OUT / 'channel_tail_output.json'
    target.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, indent=2))
