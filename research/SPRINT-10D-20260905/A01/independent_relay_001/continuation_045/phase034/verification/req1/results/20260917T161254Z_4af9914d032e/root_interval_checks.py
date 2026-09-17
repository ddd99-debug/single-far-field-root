from fractions import Fraction as F
from pathlib import Path
import json

root = Path(__file__).resolve().parent
data = json.loads((root / 'replay' / 'cert3_80.json').read_text())
delta = F(data['root_square_delta'])
degree = F(data['degree_total'])
ratio = data['ratio_at_root']
exact_lower = F(ratio['center'][1]) - F(ratio['radius'])
derivative = data['alpha_mu_at_root']
derivative_margin = sum(abs(F(x)) for x in derivative['center']) - F(derivative['radius'])
rho = F(11, 25)
exact_tail = 2 * 10**9 * rho**80 / (1-rho)
checks = {
    'source': 'Fresh replay of verbatim user supplied certificate source',
    'method': 'Exact Fraction comparisons of stored decimal endpoints; no decimal subtraction rounding',
    'degree_total_lt_delta': degree < delta,
    'degree_margin_exact': str(delta-degree),
    'ratio_imaginary_lower_gt_3_87': exact_lower > F(387,100),
    'ratio_margin_over_3_87_exact': str(exact_lower-F(387,100)),
    'alpha_mu_ball_excludes_zero': derivative_margin > 0,
    'tail_operator_encloses_exact_majorant': F(data['tail_operator']) >= exact_tail,
}
assert all(checks[k] for k in ['degree_total_lt_delta','ratio_imaginary_lower_gt_3_87','alpha_mu_ball_excludes_zero','tail_operator_encloses_exact_majorant'])
output = json.dumps(checks, indent=2)
(root / 'root_interval_checks.json').write_text(output+'\n', encoding='utf-8')
print(output)
