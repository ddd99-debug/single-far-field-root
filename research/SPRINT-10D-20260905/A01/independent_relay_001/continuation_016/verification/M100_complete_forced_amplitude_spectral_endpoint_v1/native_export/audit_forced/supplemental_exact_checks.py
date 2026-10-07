from fractions import Fraction
from math import factorial
import json
checks={
"complex_order_B_1023_rational_bound":
4*3**6*1023*(16*3**6)**1023*2**6500 < (1023**2)**1023,
"complex_order_first_remainder":
2*Fraction(32,1023)**128/factorial(128) < Fraction(1,2**511),
"complex_order_uniform_one_sixteenth":
Fraction(32,991)+Fraction(1,2**511)+Fraction(10,2**6500) < Fraction(1,16),
"quarter_disk_cot_bound":
Fraction(1,1)+Fraction(1,1)/Fraction(4,25)-2 < 9,
"complex_order_shifted_quotient":
Fraction(9,25)*Fraction(17,15)**2 < Fraction(1,2)
}
assert all(checks.values())
print(json.dumps({"arithmetic":"Python standard-library exact integers and fractions","checks":checks,"scope":"Finite rational constants only; complete disk and asymptotic arguments are checked in SUPPLEMENTAL.md."},indent=2))

