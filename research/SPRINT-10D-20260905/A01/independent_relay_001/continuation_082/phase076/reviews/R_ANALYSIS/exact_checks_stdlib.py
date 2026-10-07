"""Exact rational Laurent/trigonometric algebra; Python standard library only.

The radius variable below is the dimensionless t=k*r. Positive k scaling
returns the displayed Helmholtz identities. No numerical approximation.
"""
from fractions import Fraction as F

def clean(a):
    return {key:F(value) for key,value in a.items() if value}

def add(*args):
    out={}
    for arg in args:
        for key,value in arg.items():
            out[key]=out.get(key,F(0))+value
    return clean(out)

def scale(arg,c=1,shift=0):
    return clean({(p+shift,trig):F(c)*v for (p,trig),v in arg.items()})

def derivative(arg):
    out={}
    for (p,trig),v in arg.items():
        if p:
            key=(p-1,trig)
            out[key]=out.get(key,F(0))+p*v
        key=(p,"C" if trig=="S" else "S")
        out[key]=out.get(key,F(0))+(v if trig=="S" else -v)
    return clean(out)

j0={(-1,"S"):F(1)}
j1={(-2,"S"):F(1),(-1,"C"):F(-1)}
ode=add(derivative(derivative(j1)),scale(derivative(j1),2,-1),j1,scale(j1,-2,-2))
assert not ode
print("degree-one radial Helmholtz ODE residual:",ode)

incoming_real=add(derivative(j0),scale(j0,1,-1),{(-1,"C"):F(-1)})
incoming_imag=add(scale(j0,-1),{(-1,"S"):F(1)})
assert not incoming_real and not incoming_imag
print("monopole incoming identity real residual:",incoming_real)
print("monopole incoming identity imaginary residual:",incoming_imag)

cube_multiplier=-2**2-1**2-1**2+6
assert cube_multiplier==0
print("cube eigenfunction PDE multiplier:",cube_multiplier)

# Integral sin(y) sin(2y) dy = 2 integral_0^1 t^2 dt = 2/3.
# Integral_0^pi sin(z)^2 dz = pi/2, from (1-cos(2z))/2.
sheet_coefficient=F(2)*F(2,3)*F(1,2)
assert sheet_coefficient==F(2,3)
print("separate right-sheet conormal pairing / pi:",sheet_coefficient)
print("All standard-library exact checks passed. No physical counterpair asserted.")
