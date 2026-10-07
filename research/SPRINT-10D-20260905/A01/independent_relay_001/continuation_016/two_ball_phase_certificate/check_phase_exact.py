from pathlib import Path
from fractions import Fraction as F
import json
p=Path(__file__).parent
c=json.loads((p/'phase_certificate_exact.json').read_text())
def lo(v):return F(int(v['lo']),1<<v['denominator_power_of_two'])
def hi(v):return F(int(v['hi']),1<<v['denominator_power_of_two'])
assert c['N']==80 and c['passed'] is True and int(c['Q'])==1<<1024
assert hi(c['inverse_bound'])<16 and hi(c['beta_norm'])<2
assert hi(c['inverse_residual_infty'])<1 and hi(c['inverse_residual_Frobenius'])<1
assert hi(c['derivative_budgets']['mu']['total'])<F(1,10000)
assert hi(c['derivative_budgets']['mumu']['total'])<F(1,10)
assert hi(c['q_mu_physical']['imag'])<-2
assert 9<lo(c['q_mu_norm_squared']) and hi(c['q_mu_norm_squared'])<10
assert 23<lo(c['phase']) and hi(c['phase'])<25
assert F(5,2)<lo(c['imag_ratio']) and hi(c['imag_ratio'])<F(27,10)
print('EXACT_PHASE_JSON_ASSERTIONS_PASS')
print('All comparisons use Fraction(raw_integer, 2**1024); no decimal-display inference.')
print('Uniform rational corollaries: 9<|q_mu|^2<10; 23<Im(q_mumu*conj(q_mu))<25; 5/2<Im(q_mumu/q_mu)<27/10.')
