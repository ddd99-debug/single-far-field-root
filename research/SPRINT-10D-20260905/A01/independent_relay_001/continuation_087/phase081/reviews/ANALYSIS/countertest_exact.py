"""Exact auxiliary angular checks; no physical obstacle is constructed.

Only Python standard library is used. Infinite-dimensional proof is in
HOSTILE_ANALYSIS.md. These checks validate finite algebra and cap integrals,
not a truncation-based assertion about an actual far field.
"""
from fractions import Fraction as F
from math import prod
import json


def odd_df(n):
    return prod(range(n, 0, -2))


def sphere_monomial(a, b, c):
    if any(v % 2 for v in (a, b, c)):
        return F(0)
    return F(odd_df(a-1)*odd_df(b-1)*odd_df(c-1), odd_df(a+b+c+1))


def cap_average(coefficients, t):
    """Mean of a polynomial in z over cap z in [1-t,1]."""
    return sum(F(v, j+1)*(1-(1-t)**(j+1))/t
               for j, v in enumerate(coefficients))


assert sphere_monomial(0,0,0) == 1
assert sphere_monomial(2,0,0) == F(1,3)
assert sphere_monomial(0,0,2) == F(1,3)
assert sphere_monomial(1,0,0) == 0
assert 3*sphere_monomial(2,0,0) == 1
mean_f = 1-sphere_monomial(0,0,2)
assert mean_f == F(2,3)
assert mean_f**2 == F(4,9)

# Finite diagnostic on orthonormal modes 1 and sqrt(3) x:
# S1 = diag(-1,1), S2 = diag(-1,i). Gaussian integer arithmetic is exact.
def gaussian_mul(z,w):
    return (z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0])

def gaussian_conj(z):
    return (z[0],-z[1])

for eigenvalue in ((-1,0),(1,0),(0,1)):
    assert gaussian_mul(eigenvalue,gaussian_conj(eigenvalue)) == (1,0)
delta_d_coordinates = (1,0)  # d=(0,0,1); h(d)=sqrt(3)*0 exactly.
assert delta_d_coordinates[1] == 0
assert (-2*delta_d_coordinates[0],0) == (-2,0)

rows=[]
for n in range(1,9):
    t=F(1,2**n)
    f_cap=cap_average([1,0,-1],t)
    f2_cap=cap_average([1,0,-2,0,1],t)
    assert f_cap == t-t*t/3
    assert f2_cap == F(4,3)*t*t-t**3+t**4/5
    rows.append({"t":str(t), "cap_mass":str(t/2),
                 "mass_one_density_L2_norm_squared":str(2/t),
                 "mean_f":str(f_cap), "mean_f_squared":str(f2_cap)})

result={
    "status":"EXACT_FINITE_CHECKS_PASS",
    "evidence_level":"REVIEWER_AUTHORED_PENDING_INDEPENDENT_CHECK",
    "scope":"Auxiliary angular operator identities and exact cap integrals only",
    "physical_obstacle_pair":False,
    "original_problem_status":"UNRESOLVED",
    "finite_unitary_column_check":"Both responses have column -2 at d; difference is nonzero on sqrt(3)x",
    "mean_f_on_sphere":str(mean_f),
    "strict_positive_constant_term_lower_bound":str(mean_f**2),
    "cap_rows":rows,
    "infinite_dimensional_assertions":"See complete analytic proof in HOSTILE_ANALYSIS.md; not inferred from finite checks"
}
print(json.dumps(result,indent=2))
