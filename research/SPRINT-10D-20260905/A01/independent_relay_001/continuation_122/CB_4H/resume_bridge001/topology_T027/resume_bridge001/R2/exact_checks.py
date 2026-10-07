"""Fixed exact audit checks; no scattering solve, sampling, scan or optimization.

Only rational polynomial arithmetic is used. The all-even-n integral proof and
the analytic/PDE/topological arguments are in INITIAL_REPORT.md. These checks
are corroboration, not an independent proof service or formal verification.
"""
from fractions import Fraction as Q


def add(*polys):
    out = {}
    for poly in polys:
        for monomial, coefficient in poly.items():
            out[monomial] = out.get(monomial, Q(0)) + coefficient
    return {key: value for key, value in out.items() if value}


def scale(poly, coefficient):
    return {key: coefficient * value for key, value in poly.items() if coefficient * value}


def mul(left, right, degree=2):
    out = {}
    for (i, j), a in left.items():
        for (h, k), b in right.items():
            monomial = (i + h, j + k)
            if sum(monomial) <= degree:
                out[monomial] = out.get(monomial, Q(0)) + a * b
    return {key: value for key, value in out.items() if value}


one = {(0, 0): Q(1)}
# ((1-x)^2+(1-y)^2)/2 = 1+q. Expand (1+q)^(-3) to total degree 2.
q = {(1, 0): Q(-1), (0, 1): Q(-1), (2, 0): Q(1, 2), (0, 2): Q(1, 2)}
mass_over_K = scale(add(one, scale(q, Q(-3)), scale(mul(q, q), Q(6))), Q(2))
mass_expected = {(0, 0): Q(2), (1, 0): Q(6), (0, 1): Q(6),
                 (2, 0): Q(9), (1, 1): Q(24), (0, 2): Q(9)}
assert mass_over_K == mass_expected
print('MASS_JET_EXACT:', sorted(mass_over_K.items()))

angular = {(0, 0): Q(2), (1, 0): Q(2), (0, 1): Q(2), (2, 0): Q(3), (0, 2): Q(3)}
print('ANGULAR_DPHI2_JET_EXACT:', sorted(angular.items()))
print('ANGULAR_ZERO_ORDER_JET_EXACT:', sorted(scale(angular, Q(1, 4)).items()))

# g(a)=a^(-1/2): the W_a coefficient is 2*(-1/2)+1 and
# the scalar coefficient in g''+a^-1*g' is (-1/2)*(-3/2)+(-1/2).
assert 2 * Q(-1, 2) + 1 == 0
assert Q(-1, 2) * Q(-3, 2) + Q(-1, 2) == Q(1, 4)
print('GAUGE_EXACT: first derivative cancels; scalar coefficient=1/4')

# Generic polynomial in the indeterminate n, coefficient order ascending.
# Four times I_n is -1/3+1/((n+1)(n+3)); its numerator over
# 12*(n+1)*(n+3) is -((n+1)*(n+3))+3 = -n*(n+4).
denominator_polynomial = [Q(3), Q(4), Q(1)]
numerator_polynomial = [-value for value in denominator_polynomial]
numerator_polynomial[0] += 3
assert numerator_polynomial == [Q(0), Q(-4), Q(-1)]
print('GENERIC_N_IDENTITY_EXACT: I_n=-n*(n+4)/(12*(n+1)*(n+3))')
print('PARITY_SCOPE: trigonometric endpoint evaluation requires n even >=2; proved in report')

epsilon, c, wmax = Q(1, 20), Q(21, 20), Q(1, 1000)
eta_bound = Q(1, 2) * (2 * wmax / (1 - wmax)) ** 2
assert eta_bound == Q(2, 998001) and eta_bound < 1
radial_lower, radial_upper = 1 - epsilon - c * wmax, c + c * wmax
assert radial_lower > Q(9, 10)
assert radial_upper < Q(11, 10)
assert c * wmax < epsilon
assert c * wmax / 4 < 2 * epsilon
assert 1 - c / 100 > 0
assert 15 * radial_upper < Q(33, 2) < 30
print('ETA_BOUND_FOR_ALL_ABS_MU_LE_W:', eta_bound)
print('RADIAL_LOWER:', radial_lower, 'RADIAL_UPPER:', radial_upper)
print('RADIAL_DERIVATIVE_STRICT_LOWER:', 1 - c / 100)
print('MAX_PHYSICAL_RADIUS_IN_PI_OVER_K_UNITS:', 15 * radial_upper)

# In the Euclidean outward-normal frame set alpha=sqrt(2)*R_c*a2,
# beta=R_c^2*a3. The exact quadratic/cubic equations are rational.
alpha, beta = Q(-3, 4), Q(1, 16)
assert alpha + Q(3, 4) == 0
assert 2 * beta + alpha / 2 + Q(1, 4) == 0
print('PRIOR_COMPARISON_JETS_EXACT: sqrt(2)*R_c*a2=-3/4; R_c^2*a3=1/16')
print('ALL_FIXED_EXACT_CHECKS_PASSED')
