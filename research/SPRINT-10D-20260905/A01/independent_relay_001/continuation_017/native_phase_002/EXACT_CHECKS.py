"""Exact rational checks for resume_003. No numerical PDE claims or packages."""
from fractions import Fraction as Q
import json
from pathlib import Path

tau=Q(1,100)
sin_quarter_lower=Q(1,4)-Q(1,4)**3/6
value_error=Q(1,50)+tau*Q(4,11)
derivative_error=tau*(Q(4,11)+Q(16,121))
assert sin_quarter_lower/7>Q(1,32)>value_error
assert derivative_error<Q(1,200)<Q(2,25)
# A=[[2,2],[0,1]], K=diag(2,0), W=span(e1).
# A^{-1}W=span(e1), so e2 is in its orthogonal complement.
Af=(Q(2),Q(1))
bad_form=-Af[0]**2+Af[1]**2
assert bad_form==-3
# Correct adjoint pullback A^T W=span((2,2)); e2 pairs to 2.
correct_pairing=Q(2)
assert correct_pairing!=0
# l=0 two-sphere normalization. Divide both sides by shell width L.
# (1/i) d_k[e^{2ikL}] at kL=pi is 2L.
# k^2/(4pi^2) times [8pi^2 L/k^2] also equals 2L.
crossing_lhs_coefficient=Q(2)
crossing_rhs_coefficient=Q(8,4)
assert crossing_lhs_coefficient==crossing_rhs_coefficient
out={
 'kind':'exact_rational_checks_only',
 'tau':str(tau),
 'sin_quarter_lower':str(sin_quarter_lower),
 'endpoint_lower':str(sin_quarter_lower/7),
 'perturbed_value_error_upper':str(value_error),
 'perturbed_derivative_error_upper':str(derivative_error),
 'wrong_preimage_quadratic_form':str(bad_form),
 'correct_exception_pairing':str(correct_pairing),
 'crossing_lhs_per_shell_width':str(crossing_lhs_coefficient),
 'crossing_rhs_per_shell_width':str(crossing_rhs_coefficient),
 'scope':'Checks displayed rational constants and finite-dimensional algebra; does not certify an original counterpair or a PDE theorem.'
}
target=Path(__file__).with_name('EXACT_CHECKS.json')
target.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
