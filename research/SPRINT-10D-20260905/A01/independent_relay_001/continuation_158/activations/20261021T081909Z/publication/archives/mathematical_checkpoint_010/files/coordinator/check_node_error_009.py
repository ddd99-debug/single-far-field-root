from fractions import Fraction as F
from pathlib import Path
import json
u=F(1,2**53);eta=F(1,2**1074);epi=F(1,2**51)
et=epi+u*(F(22,7)+epi)*(2+u)+10*eta
assert et<F(1,2**49)
en=(F(1,2**40)+F(1,2**49))/16+u*(1+F(1,2**40))/16+u*(1+(F(1,2**40)+F(1,2**49))/16+u*(1+F(1,2**40))/16)+10*eta
bound=F(1,2**44)+F(1,2**51)
assert en<bound
def hx(x):return [hex(x.numerator),hex(x.denominator)]
j=dict(status='EXACT_RATIONAL_ARITHMETIC_CHECK_AUTHOR_SIDE',angle_margin_hex=hx(F(1,2**49)-et),node_margin_hex=hx(bound-en),node_input_bound_hex=hx(bound),node_input_bound_diagnostic=float(bound),physical_certificate=False)
p=Path(__file__).with_name('NODE_ERROR_CHECK_009.json');assert not p.exists();p.write_text(json.dumps(j,indent=2)+'\n',encoding='utf8')
print(json.dumps({k:v for k,v in j.items() if not k.endswith('_hex')}))
