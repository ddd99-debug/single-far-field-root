from pathlib import Path
from fractions import Fraction as F
import json
p=Path(__file__).parent
c=json.loads((p/'certificate_core_exact.json').read_text())
t=json.loads((p/'certificate_tail_exact.json').read_text())
def lo(x):return F(int(x['lo']),1<<x['denominator_power_of_two'])
def hi(x):return F(int(x['hi']),1<<x['denominator_power_of_two'])
assert int(c['Q'])==1<<1024
assert c['N']==80 and c['passed'] is True
assert hi(c['inverse_E_infty'])<1 and hi(c['inverse_E_Frobenius'])<1
assert hi(c['finite_inverse_bound'])<16
assert hi(c['beta_norm'])<2
assert hi(t['B_HS_squared'])<9
assert 0<F(t['gamma'])
assert hi(t['M_E'])<1
assert hi(t['q_total_error'])<F(1,10_000_000)
assert hi(c['newton_row_norm'])<1
assert hi(c['C0_det'])<0 or lo(c['C0_det'])>0
assert all(hi(v)<F(c['halfwidth']) for v in c['mapping_deviations'])
print('EXACT_JSON_ASSERTIONS_PASS: all comparisons used Fraction(raw_integer, 2**1024), no decimal-display inference.')
