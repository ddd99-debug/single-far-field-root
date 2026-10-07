"""Exact rational inequalities for an AUXILIARY finite-plane nodal-wall test.

No scattering solve and no floating-point computation.  The script verifies
strict analytic majorants used in ATOMIC_INCIDENCE_HOSTILE_TEST.md.
"""
from fractions import Fraction as Q
from datetime import datetime, timezone
import json

n = 10**6
pi_lower, pi_upper = Q(3), Q(22, 7)
alpha = Q(1, 10)
sqrt_majorant = Q(3, 2000)
assert Q(2, n) < sqrt_majorant**2
azimuth_majorant = Q(1, 200000)
assert (1 + pi_upper) / n < azimuth_majorant
delta_majorant = Q(1, 500)
assert sqrt_majorant + azimuth_majorant < delta_majorant
R_majorant = Q(13, 2)
assert 2*pi_upper + alpha < R_majorant
sin_lower = alpha-alpha**3/6
cos_lower = 1-alpha**2/2
endpoint_lower = sin_lower/(2*pi_upper+alpha)
value_error_upper = R_majorant*delta_majorant
assert value_error_upper < endpoint_lower
gradient_error_upper = (1+R_majorant)*delta_majorant
derivative_lower = Q(1, 8)
radial_checks = []
for m in (1, 2):
    numerator_lower=(m*pi_lower-alpha)*cos_lower-alpha
    denominator_upper=(m*pi_upper+alpha)**2
    bound=numerator_lower/denominator_upper
    assert bound > derivative_lower
    radial_checks.append({'m':m,'j0_radial_derivative_abs_lower':str(bound)})
assert gradient_error_upper < derivative_lower
print(json.dumps({
    'utc':datetime.now(timezone.utc).isoformat(),
    'scope':'EXACT_RATIONAL_AUXILIARY_BOUND_CHECK_NOT_SCATTERING_CERTIFICATE',
    'mu_nodes':n,'phi_nodes':n,'cosine_terms':n*n,
    'direction_mesh_distance_upper':str(delta_majorant),
    'uniform_value_error_upper':str(value_error_upper),
    'annulus_endpoint_absolute_value_lower':str(endpoint_lower),
    'normalized_gradient_error_upper':str(gradient_error_upper),
    'normalized_radial_derivative_abs_lower':str(derivative_lower),
    'radial_checks':radial_checks,
    'all_exact_assertions_passed':True,
},indent=2))
