"""Exact arithmetic for the bounded-source auxiliary countertest."""
from fractions import Fraction as F
from math import factorial
import json

ball_second=F(3,5)*F(1,3)
assert ball_second == F(1,5)
h_lower=1-4*ball_second/2
assert h_lower == F(3,5)
mean_f=F(2,3)
mean_f2=1-F(2,3)+F(1,5)
assert mean_f2 == F(8,15)
c_lower=h_lower*mean_f**2
assert c_lower == F(4,15)
measure_tv_upper=1+mean_f**2/c_lower
assert measure_tv_upper == F(8,3)
coeff=[]
for n in range(8):
    from_ball=F(3*(-1)**n,(2*n+3)*factorial(2*n+1))
    from_sin_cos=3*((-1)**(n+1)*F(1,factorial(2*n+3))
                   -(-1)**(n+1)*F(1,factorial(2*n+2)))
    assert from_ball == from_sin_cos
    coeff.append(str(from_ball))
print(json.dumps({
    "status":"EXACT_FINITE_CHECKS_PASS",
    "evidence_level":"REVIEWER_AUTHORED_PENDING_INDEPENDENT_CHECK",
    "scope":"bounded-spatial-source auxiliary angular construction",
    "actual_obstacle_pair":False,
    "ball_second_moment":str(ball_second),
    "h_lower_on_real_product_sphere":str(h_lower),
    "c_lower":str(c_lower),
    "b1_total_variation_upper":str(measure_tv_upper),
    "h_even_taylor_coefficients_n_0_to_7":coeff,
    "infinite_dimensional_proof":"HOSTILE_SUPPORT_EXTENSION.md",
    "original_problem_status":"UNRESOLVED"
},indent=2))
