from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def ipow(n):return [(F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1))][n%4]
out=[]
for n in range(9):
 a,b=ipow(n+1);c=(F(1)-F(3**n,3))/factorial(n)
 out.append({'n':n,'real':str(a*c),'imag':str(b*c)})
assert out[0]['imag']=='2/3' and out[1]['real']=='0' and out[1]['imag']=='0'
assert out[2]['imag']=='1' and out[3]['real']=='-4/3'
v=(F(0),F(1));w=(F(-4,3),F(0));det=v[0]*w[1]-v[1]*w[0]
assert det==F(4,3)
r={'status':'EXACT_FINITE_DIAGNOSTIC_NOT_PHYSICAL_EXISTENCE','phi':'w+s*w^3/3; evaluated at s=1,w=i*exp(i*t)','coefficients':out,'cusp_second_third_direction_determinant':str(det),'inner_Q':'1/2','inner_chord_factor_lower':'3/4','outer_derivative_at_i':'1-s','proof_of_all_s_bounds':'Contained in P; not inferred from this finite Taylor computation.','no_physical_pair_assumed':True}
(p/'cusp.json').write_bytes(json.dumps(r,indent=2).encode())
print(json.dumps(r))
