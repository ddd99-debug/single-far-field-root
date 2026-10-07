"""Exact C1 nodal-wall and whole-shell spectral-gap checks; auxiliary incidence."""
from fractions import Fraction as Q
from datetime import datetime, timezone
import json

n=10**10
alpha=Q(1,1000)
pi_lower,pi_upper=Q(3),Q(22,7)
sqrt_majorant=Q(3,200000)
assert Q(2,n)<sqrt_majorant**2
small_majorant=Q(1,2*10**9)
assert (1+pi_upper)/n<small_majorant
delta_majorant=Q(1,60000)
assert sqrt_majorant+small_majorant<delta_majorant
radius_upper=Q(13,2)
assert 2*pi_upper+alpha<radius_upper
sin_lower=alpha-alpha**3/6
cos_lower=1-alpha**2/2
endpoint_lower=sin_lower/(2*pi_upper+alpha)
value_error_upper=radius_upper*delta_majorant
assert value_error_upper<endpoint_lower
gradient_error_upper=(1+radius_upper)*delta_majorant
for m in (1,2):
    derivative_lower=((m*pi_lower-alpha)*cos_lower-alpha)/(m*pi_upper+alpha)**2
    assert derivative_lower>Q(1,8)
assert gradient_error_upper<Q(1,8)

# (1+x)^(-2)>1-2x for x>0, hence fundamental radial term
# pi^2/(pi+2alpha)^2 >1-4alpha/3. Angular mean-zero adds
# 2/(2pi+alpha)^2 >2/(13/2)^2. Both estimates are conservative.
radial_lower=1-4*alpha/pi_lower
angular_gap_lower=2/radius_upper**2
second_eigenvalue_lower=min(4*radial_lower,radial_lower+angular_gap_lower)
assert second_eigenvalue_lower>1
print(json.dumps({
    'utc':datetime.now(timezone.utc).isoformat(),
    'scope':'EXACT_RATIONAL_AUXILIARY_SHELL_RETURN_TEST',
    'n':n,'cosine_terms':n*n,'normalized_radial_halfwidth':str(alpha),
    'mesh_distance_upper':str(delta_majorant),
    'value_error_upper':str(value_error_upper),
    'annulus_endpoint_abs_lower':str(endpoint_lower),
    'normalized_gradient_error_upper':str(gradient_error_upper),
    'normalized_radial_derivative_lower':'1/8',
    'normalized_annulus_second_eigenvalue_lower':str(second_eigenvalue_lower),
    'all_exact_assertions_passed':True,
},indent=2))
