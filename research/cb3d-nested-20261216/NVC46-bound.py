"""Rational upper sum used only in NVC46-6. Python standard library."""
from fractions import Fraction as F
from math import factorial
def exp_lower(t):
    return sum((-2*t)**j / factorial(j) for j in range(20))
def cos_up(t):
    return sum((-8*t*t)**j / factorial(2*j) for j in range(13))
def cosh_lower(t):
    return sum((2*t)**(2*j)/factorial(2*j) for j in range(13))
def cosh_upper(t):
    return cosh_lower(t)+2*(2*t)**26/factorial(26)
def up(t):
    return 1/(1-cos_up(t))-1/(2*(cosh_upper(t)-1))
def low(t):
    return 3/(2*(cosh_lower(t)-1)) if t else F(10)
def trace(t):
    z=exp_lower(t)
    assert 0<z<1
    return (t+F(139,100))*(1-z/4-7*z*z/64)**2
a=F(3,2)
b=F(1,20)
total=9*b*b/(1-b)**4*((a+F(139,100))/4+F(1,16))
for j in range(1,151):
    t=F(j,100)
    d=min(up(t),low(t-F(1,100)))
    assert d>0
    total += d*d*trace(t)/100
print(float(total))
assert total < F(245,1000)
