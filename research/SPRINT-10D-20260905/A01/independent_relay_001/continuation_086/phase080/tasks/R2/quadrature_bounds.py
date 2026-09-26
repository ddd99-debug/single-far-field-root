from fractions import Fraction
from math import factorial
import json
value = 2*Fraction(7**41, factorial(41))
grad = 4*Fraction(7**40, factorial(40))
derivative_margin = Fraction(199,1300)-Fraction(10,841)
endpoint_margin = Fraction(599,39000)
assert value < Fraction(1,10**12)
assert grad < Fraction(1,10**12)
assert derivative_margin > Fraction(7,50)
assert endpoint_margin > Fraction(3,200)
print(json.dumps({'value_error_exact':str(value),'value_error_decimal':float(value),'radial_derivative_error_exact':str(grad),'radial_derivative_error_decimal':float(grad),'derivative_margin_exact':str(derivative_margin),'derivative_margin_decimal':float(derivative_margin),'endpoint_margin_exact':str(endpoint_margin),'endpoint_margin_decimal':float(endpoint_margin),'assertions':'PASS; rational inequalities exact; decimals display only'},indent=2))
