from fractions import Fraction as F
from pathlib import Path
import math,json,hashlib
O=Path(__file__).resolve().parent
tau=F(1,20);hr=F(1,200);hk=F(141,25600);M=F(10000);alpha=F(750001,1000000)
assert F(393,500)*(1/F(77,100)-alpha)>F(2,5)
assert F(787,1000)*tau/(F(76,100)*(F(76,100)-tau))<F(73,1000)
assert F(2,5)**2/2-F(73,1000)**2>F(27,100)**2
def exp_upper(x,n=30):
 return sum((x**j/F(math.factorial(j)) for j in range(n)),F(0))+x**n/F(math.factorial(n))/(1-x/F(n+1))
assert exp_upper(13*F(73,1000))<3
assert 1+2500*3/(12*F(27,100))<2500
assert 1+tau/F(177,1000)<F(13,10)
assert 2500*F(13,10)**5<9300
assert F(787,1000)/F(76,100)+alpha*F(89,100)<F(1704,1000)
assert exp_upper(tau*F(1704,1000))<F(11,10)
assert 1+9300*F(11,10)/(12*F(2,5))<2500
E=lambda h:2*tau/(tau-h)*M*(h/(2*(tau-h)))**16
total=E(hk)+3*E(hr)
assert total<F(1,10**13)
r={'status':'EXACT_PARAMETER_DOMAIN_AND_INTERPOLATION_CHECK','conditional_input_requirements':['degree<=5','exact source inclusion in alphaK','sum of coefficient complex moduli <2500'], 'domain':'rho [.76,.77], kappa[304/25,1001/80]','node_count':8192,'tail_upper':[total.numerator,total.denominator],'tail_diagnostic':float(total),'node_error_to_coefficient_l1_norm':961,'positive_physical_margin':'NOT_YET','script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(O/'FULL_BOX_POINT_DOMAIN_CHECK_007.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r))
