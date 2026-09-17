from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
out=[]
for n in range(8):
 a,b=[(1,0),(0,1),(-1,0),(0,-1)][n%4]
 c=(F(1)+F((-2)**n,2))/factorial(n)
 out.append({'n':n,'real':str(a*c),'imag':str(b*c)})
assert out[0]['real']=='3/2' and out[1]['imag']=='0'
assert out[2]['real']=='-3/2' and out[3]['imag']=='1/2'
d={'status':'EXACT_FINITE_TAYLOR_DIAGNOSTIC_ONLY','normalized_series':'exp(i*t)+(1/2)*exp(-2i*t)','coefficients':out,'cusp_direction_determinant':'-3/4','Q':'1/2','uniform_outer_chord_lower_over_L':'7/8','inner_derivative_at_Q_over_L':'1-s','actual_physical_field':'Defined by the full outgoing variational problem in B.md, not by this computation.','no_second_zero_wall_claimed':True}
(p/'inner_check.json').write_bytes(json.dumps(d,indent=2).encode());print(json.dumps(d))
