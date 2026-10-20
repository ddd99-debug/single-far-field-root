from pathlib import Path
from fractions import Fraction as F
import math,json,datetime,time
ROOT=Path(__file__).resolve().parents[1]
clock=json.loads((ROOT/'runtime/RUN_CLOCK.json').read_text())
assert time.time()<clock['hard_end_epoch']-1800
n=40
def eps(n):return F(16*(n+8)*9**n,math.factorial(n)*math.factorial(n-1))
def difference(u):return F(u,n*(n-1)*(1-F(u,n-1))**2)+F(u**n,math.factorial(n)**2)
tests={
 'regular_quotient_margin':eps(n)/4<F(1,100),
 'positive_diagonal_error':eps(n)<F(1,n),
 'S9_difference_constant17':n*n*difference(9)<17,
 'S1_difference_constant2':n*n*difference(1)<2,
 'quotient_error_difference':n*n*(eps(n)+eps(n+1))<1,
 'lower_ratio_constant7':F(8*(n-2),(n-1)**2)>=F(7,n),
 'coarse_main_constant':15833*32*25==12666400,
}
dest=ROOT/'results/coordinator_transfer_factor_015'
dest.mkdir(exist_ok=False)
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'integer_rational_checks_only':True,'base_index':n,'checks':tests,'exact_values':{'eps40':str(eps(n)),'n2_deltaS9_bound':str(n*n*difference(9)),'n2_deltaS1_bound':str(n*n*difference(1)),'n2_eps_sum':str(n*n*(eps(n)+eps(n+1))),'leading_bound_J4096':str(F(12666400,4096**2)),'leading_bound_J8192':str(F(12666400,8192**2))},'full_coercivity_estimate_proved':False,'independent_review':False}
(dest/'RATIONAL_CHECKS.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'all_pass':all(tests.values()),'checks':tests,'coercivity_proved':False}))
assert all(tests.values())
