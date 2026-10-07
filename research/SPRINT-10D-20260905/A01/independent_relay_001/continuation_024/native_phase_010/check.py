from pathlib import Path
from fractions import Fraction as Q
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
h=Q(1,10); tmax=Q(1,1000); radius_upper=Q(9)
sin_lower=h-h**3/6
value_error=tmax*(1+radius_upper)
cos_lower=1-h*h/2
derivative_error=tmax*(2+radius_upper)
assert sin_lower>Q(9,100)>value_error
assert cos_lower-derivative_error==Q(123,125)>0
rows=[]
for n in [1,2,10,100,1000]:
    direct=sum(4*m+1 for m in range(1,n+1))
    exact=2*n*n+3*n
    assert direct==exact
    rows.append({'N':n,'angular_sum_times_4pi_over_t2':exact})
out={'arithmetic':'exact fractions and integers; no sampled zero-wall certificate','parameter_abs_max':str(tmax),'sin_endpoint_lower':str(sin_lower),'perturbation_upper':str(value_error),'radial_derivative_abs_lower':str(cos_lower-derivative_error),'all_N_identity':'sum_{m=1}^N(4m+1)=2N^2+3N','identity_checks':rows,'original_counterpair':False}
(p/'check.json').write_bytes(json.dumps(out,indent=2).encode())
print(json.dumps(out,indent=2))
