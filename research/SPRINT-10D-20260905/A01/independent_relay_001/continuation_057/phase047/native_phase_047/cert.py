from fractions import Fraction as F
from pathlib import Path
import json

tau=F(1,1000)
radial_upper=2*F(22,7)+F(1,10)
perturb=tau*(1+F(32,5))
derivative_perturb=tau*(F(1,10)+1+F(32,5))
sin_lower=F(1,10)-F(1,10)**3/6
derivative_lower=1-F(1,10)**2/2-derivative_perturb
L=F(10000)
average_error=2*(1+tau)/(tau*(L-7))+1/L
out={
 'scope':'Exact rational margins only; no numerical PDE or original pair certificate',
 'radial_upper':str(radial_upper),
 'radial_upper_lt_32_over_5':radial_upper<F(32,5),
 'perturb':str(perturb),
 'sin_lower':str(sin_lower),
 'opposite_endpoint_margin':str(sin_lower-perturb),
 'derivative_perturb':str(derivative_perturb),
 'derivative_lower':str(derivative_lower),
 'average_error_at_L10000':str(average_error),
 'whole_ball_error_lt_half':average_error<F(1,2),
 'whole_trace_lower':str(1-average_error)
}
assert radial_upper<F(32,5)
assert sin_lower>perturb and derivative_lower==F(79,80)
assert average_error==F(20029993,99930000) and average_error<F(1,2)
print(json.dumps(out,indent=2))
Path(__file__).with_name('CERT.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
