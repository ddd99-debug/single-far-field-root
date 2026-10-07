"""Independent exact-rational checks of the replayed numerical conclusions."""
from fractions import Fraction as F
from pathlib import Path
import json

p = Path(__file__).resolve().parent
out = json.loads((p / 'cert3_80.json').read_text(encoding='utf-8'))
ratio = out['ratio_at_root']
exact_lower = F(ratio['center'][1]) - F(ratio['radius'])
am = out['alpha_mu_at_root']
exact_am_l1 = abs(F(am['center'][0])) + abs(F(am['center'][1]))
checks = {
    'N_is_80': out['N'] == 80,
    'degree_total_below_delta': F(out['degree_total']) < F('1e-13'),
    'alpha_mu_ball_excludes_zero': exact_am_l1 > F(am['radius']),
    'ratio_imaginary_exact_lower_above_3_87': exact_lower > F(387, 100),
    'Jacobian_determinant_negative': F(out['Jacobian_determinant']) < 0,
    'tail_operator_below_1_07e_minus19': F(out['tail_operator']) < F('1.07e-19'),
    'full_alpha_bound_below_2675': F(out['full_alpha_holomorphic_bound']) < 2675,
}
assert all(checks.values()), checks
report = {
    'checks': checks,
    'ratio_imaginary_exact_lower': str(exact_lower),
    'ratio_margin_above_3_87': str(exact_lower - F(387, 100)),
    'comment': 'Fractions interpret every stored decimal exactly. This removes any directed-rounding ambiguity in the final scalar subtraction; rigorous validity of the input enclosures is separately audited.'
}
(p / 'exact_output_checks.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
print(json.dumps(report, indent=2))
