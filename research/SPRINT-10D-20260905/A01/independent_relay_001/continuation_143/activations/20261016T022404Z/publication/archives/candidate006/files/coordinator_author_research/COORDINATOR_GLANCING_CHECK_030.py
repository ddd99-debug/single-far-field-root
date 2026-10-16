from fractions import Fraction as F
import json

checks = {}
def check(name, condition):
    checks[name] = bool(condition)
    assert condition, name

blo,bhi=F(133,100),F(267,200)
vlo,vhi=F(2617,100),F(1309,50)
tlo,thi=F(31,20),F(79,50)
check("b_fourth_bracket", blo**4 < F(101,32) < bhi**4)
check("sqrt_685_bracket", vlo**2 < 685 < vhi**2)
check("b_cubed_upper", bhi**3 < F(119,50))
check("t_lower", (33+vlo)/(16*F(119,50)) > tlo)
check("t_upper", (33+vhi)/(16*blo**3) < thi)
check("minus_r_lower", 2*blo*thi/(1+thi**2) > F(6,5))
check("minus_r_upper", 2*bhi*tlo/(1+tlo**2) < F(61,50))
check("minus_e_upper", bhi*(thi**2-1)/(thi**2+1) < F(29,50))
check("s_upper", 2*bhi/(1+tlo**2) < F(4,5))
pupper=F(3,10)**2+F(3,10)**4+F(4,5)**2+F(4,5)**4/2-1
check("P_source_negative", pupper == -F(571,10000))
hlo=F(27,2)*F(6,5)**2-12*F(119,50)*F(29,50)
check("H_lower_arithmetic", hlo == F(1797,625))
jup=6*F(61,50)**3+2*F(27,20)*F(29,50)**3+6*F(9,5)*F(29,50)**2+6*F(119,50)*F(29,50)+2*F(16,5)
kup=F(61,50)**4+F(29,50)**4/2+3*F(9,5)*F(29,50)**2+F(16,5)/2
check("J_upper",jup<31)
check("K4_upper",kup<6)
check("full_exterior_lower_for_h_le_001",hlo-F(31,100)-F(6,10000)>F(5,2))
print(json.dumps({"status":"EXACT_RATIONAL_CHECK_ONLY","checks":checks,"new_physical_theorem":False,"native_review":False,"floating_scattering":False},indent=2))

