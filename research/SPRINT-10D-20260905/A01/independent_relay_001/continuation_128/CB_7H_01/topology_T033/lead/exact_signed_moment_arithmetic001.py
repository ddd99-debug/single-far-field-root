from fractions import Fraction as F
checks = {}
checks["whole_tail_telescoping"] = F(8,3)*F(1,3)-F(2,3)*F(1,4)==F(13,18)
checks["correct_l1_replacement"] = F(13,18)-F(9,20)==F(49,180)
checks["tail_constant"] = F(3,10)+F(49,180)*F(5,7)==F(89,180)
small_tail = F(2,1701)/(1-F(1,625))
checks["small_z_l2_infinite_tail"] = small_tail < F(1,350)
checks["small_z_budget"] = F(3,20)+F(1,350)==F(107,700)
sin2lower=F(2)-F(8,6)+F(32,120)-F(128,5040)
checks["sin2_lower"] = sin2lower>F(9,10)
checks["sin1_lower_square"] = F(8)*F(25,324)>F(89,180)
checks["middle_V_lower"] = F(81,100)*(F(1,9)+F(3,125))>F(1,10)
checks["middle_difference"] = F(4,5)-F(89,180)==F(11,36)
checks["upper_middle_difference"] = F(72,100)-F(89,180)==F(203,900)
checks["large_z_difference"] = F(8,9)*(1-F(19,60))-F(89,180)==F(61,540)
checks["large_endpoint"] = F(1,3)-3*F(61,540)==-F(1,180)
checks["sqrt10_upper"] = F(19,60)**2>F(1,10)
checks["sqrt2_upper"] = F(5,7)**2>F(1,2)
checks["phase_at2_lower"] = F(59,24)>F(3,4)*F(22,7)
atan49lower=F(4,9)-F(4,9)**3/3
checks["phase_at9_4_lower"] = F(9,4)+atan49lower>F(5,6)*F(22,7)
for k,v in checks.items():
    print(k, v)
print("small_tail_exact",small_tail)
print("sin2lower_exact",sin2lower)
assert all(checks.values())

