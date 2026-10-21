"""Elementary certificate Lambda_16<3, without importing Markov's inequality."""
import json
from fractions import Fraction as F
from pathlib import Path

out=Path(__file__).resolve().parent
header=json.loads((out/'SURFACE_RUN_002.jsonl').read_text().splitlines()[0])
m=F(float.fromhex(header['lebesgue']['computed_max_hex']))
n=16
# l_j=(1+2 sum_(k=1)^(n-1) T_k cos(k theta_j))/n.
# |T_k'|<=k^2; therefore sum_j |l_j'|<=2 sum k^2=2480.
lip=2*sum(k*k for k in range(1,n))
mesh_error=F(lip,10000)
# Forward error for recurrence and dot sums, with exact range |T_k|<=1.
u=F(1,2**53); eta=F(1,2**1074); ex=6*u+10*eta
errors=[F(0),ex]
for k in range(2,n):
    errors.append(2*errors[-1]+errors[-2]+2*ex*(1+errors[-1])+10*u+10*eta)
# sincos routine + theta/k construction allowance.
ec=F(1,2**39)
doterr=2*sum(errors[k]+ec+errors[k]*ec for k in range(1,n))/n
doterr+=F(1000)*(u+eta)
lambda_error=n*doterr+F(1000)*(u+eta)
assert lambda_error<F(1,10000)
upper=m+F(1,10000)+mesh_error
assert upper<3
rec=dict(status='EXACT_ELEMENTARY_BOUND',n=n,derivative_l1_bound=lip,
         computed_mesh_max=[m.numerator,m.denominator],
         recurrence_error_bound_hex=[hex(lambda_error.numerator),hex(lambda_error.denominator)],
         adopted_arithmetic_error=[1,10000],nearest_mesh_distance=[1,10000],
         uniform_lebesgue_upper=[upper.numerator,upper.denominator],bound=3,
         no_markov_theorem_used=True,absolute_underflow_included='2^-1074 per operation, coarse operation counts shown')
(out/'LEBESGUE_ELEMENTARY_003.json').write_text(json.dumps(rec,indent=2),encoding='utf8')
print(json.dumps(dict(status=rec['status'],bound=3,upper_diagnostic=float(upper),arithmetic_error_diagnostic=float(lambda_error))))
