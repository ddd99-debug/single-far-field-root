from fractions import Fraction as F
import json
checks={}
def check(name,value):
    checks[name]=bool(value)
    assert value,name
points=[(F(1,2),F(79,100),F(21,100)),(F(1),F(821,1000),F(7,40)),(F(3,2),F(937,1000),F(9,100)),(F(2),F(23,20),F(3,100))]
for i,(zeta,xup,flow) in enumerate(points,1):
    check("x_upper_"+str(i),xup*xup+xup**4>1+zeta**4/8)
    n=2*xup+4*xup**3
    check("integrand_lower_"+str(i),(2+12*xup*xup)/n**3>flow)
lower=sum((v[2] for v in points),F(0))/2
check("I0_lower",lower==F(101,400) and lower>F(1,4))
check("sqrt5_lower",F(89,40)**2<5)
check("sqrt5_upper",5<F(9,4)**2)
check("n0_upper_from_sqrt5",10*(F(9,4)-1)<F(18,5)**2)
check("sqrt13_lower",F(18,5)**2<13)
check("n_star_lower",26*(F(18,5)-1)>64)
check("quadratic_coefficient",F(7,2)**2*F(178,5)/4>109)
check("linear_coefficient",F(18,5)*(4+F(18,5)/4)<18)
check("constant_coefficient",F(18,5)/8<F(1,2))
check("h33_lower",F(109,16)-F(18,4)-F(1,2)==F(29,16))
check("quadratic_monotone",218*F(1,4)-18>0)
print(json.dumps({"status":"EXACT_RATIONAL_CHECK_ONLY","checks":checks,"check_count":len(checks),"physical_continuation_proved":False,"fresh_verdict":None},indent=2))

