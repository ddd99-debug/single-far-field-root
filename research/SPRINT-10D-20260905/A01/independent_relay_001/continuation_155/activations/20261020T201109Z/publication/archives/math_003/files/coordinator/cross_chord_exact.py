from fractions import Fraction as F
import json
r=F(25,28)
D=F(640634375,3252759552)
L=F(50,39)+F(2,3)*r**3*F(50,39)**2
e=D*L
assert e<F(41,100)
assert 2*F(41,100)+F(41,100)**2<1
print(json.dumps({'epsilon_upper':str(e),'epsilon_below_41_over_100':e<F(41,100),'real_chord_coefficient_lower':str(1-2*F(41,100)-F(41,100)**2),'scope':'exact rational arithmetic only; no physical verdict'}))
