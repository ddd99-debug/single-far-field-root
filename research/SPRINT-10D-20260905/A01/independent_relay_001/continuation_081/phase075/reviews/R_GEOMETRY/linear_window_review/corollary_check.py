"""Direct author-reviewed terminal-remainder consequence, outside req1.

Conditional on a zero on the actual b path: t*>3/10 by the width screen;
R(t*)=-(Delta0+t*Ab), so ||R(t*)||>||Delta0||>14.95 (normalized).
The recorded t=1 remainder <4.25 is not a uniform path bound.
"""
from pathlib import Path
from fractions import Fraction as Q
import json,hashlib
base=Path(__file__).resolve().parent
raw=(base/'inputs/physical.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='2df8e21c773fbfefd56fa22f10d663cf36b942a670ccde57ba99c902587e5bdf'
data=json.loads(raw)['actual']
lo=lambda x:Q(int(x['lo_num']),1<<x['denominator_power_two'])
hi=lambda x:Q(int(x['hi_num']),1<<x['denominator_power_two'])
assert lo(data['current_norm'])>Q(299,20)
assert hi(data['nonlinear_remainder_norm'])<Q(17,4)
assert lo(data['derivative_norm'])>Q(207,25)
assert lo(data['J_prime'])>-19
out={'scope':__doc__,'outside_req1':True,'native_verifier_acceptance':False,
     'current_norm_lower_exact':str(lo(data['current_norm'])),
     'endpoint_remainder_upper_exact':str(hi(data['nonlinear_remainder_norm'])),
     'current_norm_gt14_95':True,'endpoint_remainder_lt4_25':True,
     'hypothetical_zero_remainder_norm':'strictly greater than current norm, hence >14.95/k',
     'uniform_path_remainder_bound_claimed':False}
(base/'COROLLARY_CHECK.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
