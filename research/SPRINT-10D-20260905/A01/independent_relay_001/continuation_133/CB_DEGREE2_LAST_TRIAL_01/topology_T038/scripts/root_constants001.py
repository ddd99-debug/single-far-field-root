from fractions import Fraction
from pathlib import Path
import json
R=lambda m:2**(m-1)*48**m
M1upper=16*(R(2)+117+1620*3**36)+448*R(3)+1792*R(4)+1
lower=1492992*Fraction(8,3)**108
out={'M1_upper_integer':M1upper,'M1_less_10_pow_23':M1upper<10**23,'old_a_lower_rational_num':str(lower.numerator),'old_a_lower_rational_den':str(lower.denominator),'old_a_greater_10_pow_50':lower>10**50,'green_ratio':str(Fraction(716800,8192000)),'float_calls':0}
assert out['M1_less_10_pow_23'] and out['old_a_greater_10_pow_50']
p=Path(__file__).resolve().parent.parent/'calculations'/'ROOT_CONSTANTS_001.json'
p.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out))
