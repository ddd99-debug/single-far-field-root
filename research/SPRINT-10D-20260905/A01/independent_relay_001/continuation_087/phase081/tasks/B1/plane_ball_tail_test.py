"""Exact rational all-mode tail inequality for an ACTUAL unit-plane ball.

See ACTUAL_PLANE_SIGN_TEST.md for the complete analytic proof behind the
majorants. The script checks the decisive rational inequality, not a sample
of the field. Standard library only.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json

z=F(1,100)
B=F(5,3)*z*z/(1-F(7,25)*z)
C=5*z*z/(1-F(14,25)*z)
a1_im=3*z/(1+z*z)
error=(1+3*z)*C+3*z*B+B*C
lower=a1_im-error
threshold=F(29,1000)
assert lower>threshold

# Algebraic coefficient audit; the all-l recurrence proof is in the markdown.
for ell in range(101):
    coeff=F(1)
    for m in range(ell+1):
        closed=F(factorial(ell+m)*factorial(2*m),
                 factorial(ell-m)*factorial(m)**2*2**(2*m))
        assert coeff==closed
        if m<ell:
            coeff*=F(2*m+1,2*m+2)*(ell+m+1)*(ell-m)

out={
  "scope":"actual original unit-plane incidence; D=B_(1/(100k))(0)",
  "proof_level":"exact rational inequality using proved infinite-tail majorants",
  "z":str(z),
  "uniform_tail_bound_B":str(B),
  "uniform_derivative_tail_bound_C":str(C),
  "imag_a1":str(a1_im),
  "total_error_bound":str(error),
  "uniform_lower_bound_Im_Qbar_Qprime":str(lower),
  "strict_threshold":str(threshold),
  "exact_positive_margin":str(lower-threshold),
  "all_modes_retained":True,
  "pointwise_covariance_density_at_mu_plus_half":"< -10875*k^3",
  "pointwise_covariance_density_at_mu_minus_half":"> 10875*k^3",
  "transverse_direction":"e=e1, d=e3, omega=(sqrt(3)/2,0,mu)",
  "coefficient_audit_orders":"0 through 100 (checks only; all-l proof in markdown)",
  "terminal_effect":"refutes pointwise nonnegative flux-density premise; not an original counterpair"
}
Path(__file__).with_name("plane_ball_tail_output.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
print(json.dumps(out,indent=2))
