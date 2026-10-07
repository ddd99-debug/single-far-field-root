"""Exact rational hostile checks for every stated tail majorant."""
from fractions import Fraction as F
from pathlib import Path
import math,json
O=Path(__file__).resolve().parent
def odd(n):
 v=1
 for j in range(1,n+1,2):v*=j
 return v
n=61
checks={
 'bernstein_complex_radial_change_lt_one_sixth': 8*F(1,64)*(1+F(2,64))**7<F(1,6),
 'complex_radial_modulus_lt_eight': F(39,5)+F(1,6)<8,
 'imag_cartesian_l1_lt_two': F(1,6)*F(33,32)+F(39,5)*F(3,16)+F(1,6)*F(65,64)+F(39,5)*F(1,64)<2,
 'root_shift_bound': F(129,4096)<F(3,16)**2,
 'root_modulus_bound': 1+F(129,4096)<F(33,32)**2,
 'complex_value_tail_lt_4piW': 2*F(8,7)*F(10**n,odd(2*n-1))<1,
 'complex_radial_tail_lt_4piW': 2*F(8,7)*F(10**n,odd(2*n-1))*(F(n,5)+1)<1,
 'complex_weighted_tail_ratio_lt_one_eighth': F(10,2*n+1)*F((n+2)**2,n*n)<F(1,8),
 'real_weighted_tail_ratio_lt_one_eighth': F(8,2*n+1)*F((n+2)**2,n*n)<F(1,8),
 'radial_tail_factor_suffices': F(8,7)*(F(n,5)+1)<F(2*(n+3),5),
 'composed_tail_factor_suffices': F(8,7)*(8*(F(n,5)+1)+F(n*(n+1),2))<2*(F(8*(n+2),5)+n*(n+1)),
}
# exp(2)<8 by exact Taylor plus geometric remaining-tail bound.
part=sum((F(2**m,math.factorial(m)) for m in range(21)),F(0))
rem=F(2**21,math.factorial(21))/(1-F(2,22))
checks['exp2_lt8']=part+rem<8
# The sequence ratios and polynomial-growth ratios decrease for n>=61;
# all checks at61 thus cover the entire infinite tails.
assert all(checks.values()),checks
data={'method':'EXACT_RATIONAL','first_omitted_degree':61,'checks':checks,'complex_value_tail_fraction_without_8piW':str(F(8,7)*F(10**n,odd(2*n-1))),'complex_radial_tail_fraction_without_8piW':str(F(8,7)*F(10**n,odd(2*n-1))*(F(n,5)+1))}
(O/'TAIL_INEQUALITIES.json').write_text(json.dumps(data,indent=2));print(json.dumps(data,indent=2))
