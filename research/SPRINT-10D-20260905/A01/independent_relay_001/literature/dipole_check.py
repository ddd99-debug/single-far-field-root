"""Numerical sanity check of the explicit analytic witness in PUBLIC_SOURCE_CHECK.md.
Stdlib only. This is a counterexample to an inference, not an obstacle counterexample.
"""
from cmath import exp
from math import pi, sqrt

k = 1.0

def f(y):
    r = sqrt(sum(t*t for t in y))
    return y[0] * exp(1j*k*r) * (1j*k*r-1) / (4*pi*r**3)

print('d=(0,0,1), p=(1,0,0), nu=p, k=1')
for tau in (10, 100, 1000):
    y = (1, 0, -tau)
    r = sqrt(1+tau*tau)
    print(f'tau={tau}: |f|={abs(f(y)):.12g}; r^2|f|={r*r*abs(f(y)):.12g}')
print(f'Predicted nonzero ray-scaled limit k/(4*pi): {k/(4*pi):.12g}')
print(f'Predicted positive whole-sphere L2 limit k^2/(12*pi): {k*k/(12*pi):.12g}')
assert f((0,0,-10)) == 0
assert abs(f((1,0,-10))) > 0
