from fractions import Fraction as F
from pathlib import Path
from datetime import datetime,timezone
import math,json,hashlib
O=Path(__file__).resolve().parent
a=F(169,10000);b=F(8,5)
assert F(393,500)**4+F(393,500)**2<1
assert F(89,100)**4/3+F(89,100)**2>1
assert F(393,500)/F(77,100)>F(51,50)
assert F(89,100)**3/F(393,500)<F(9,10)
assert 2*F(51,50)*F(393,500)>b
x=F(53,10);es=sum((x**j/F(math.factorial(j)) for j in range(30)),F(0))
assert es>(a+2*b)/a
I2=2*F(22,7)*F(9,10)/b*x
I4=4*F(22,7)*F(9,10)/(a*(a+2*b))
assert I2<19 and I4<210
assert F(22,5)**2>19 and F(29,2)**2>210
assert F(22,5)/12==F(11,30)
assert (13*F(22,5)+F(29,2))/12<6
assert 6+31*F(11,30)<F(35,2)
assert F(17,5)*F(11,30)<F(5,4)
r={'status':'EXACT_RATIONAL_GEOMETRY_AND_KERNEL_BUDGET_CHECK','at':datetime.now(timezone.utc).isoformat(),'I2_upper':[I2.numerator,I2.denominator],'I4_upper':[I4.numerator,I4.denominator],'log_upper':[53,10],'exp_positive_taylor_terms':30,'observation_error_bound':'(35/2)G+(5/4)T','uniformity':'original rho in [.76,.77], k in[16,16.25], d=e1, x0=r_*e2','code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'independent_review':'NONE','physical_nonzero_claim':'NONE until actual G,T and point data paid'}
(O/'PHYSICAL_POINT_KERNEL_CHECK_006.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r))
