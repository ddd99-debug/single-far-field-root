"""Exact rational hostile-test checks, no numerical scattering claim."""
from fractions import Fraction as F
from math import factorial

def term(m, t):
    return (-1)**m * (t/F(2))**(2*m+1) / (factorial(m)*factorial(m+1))

t=F(4)
N=16
partial=sum((term(m,t) for m in range(N+1)),F(0))
next_term=term(N+1,t)
# For the tail starting at m=N+1, the absolute ratio is 4/((m+1)(m+2))<1.
assert all(F(4,(m+1)*(m+2))<1 for m in range(N+1,N+5))
lo=min(partial,partial+next_term)
hi=max(partial,partial+next_term)
assert hi<0
print('J1(4) exact lower bound:',lo)
print('J1(4) exact upper bound:',hi)
print('J1(4) < 0:',hi<0)
# Coefficients c_m in B(t)=sum c_m t^(2m+1).
# t²B''+tB'-B+t²B=0 reduces to 4m(m+1)c_m+c_(m-1)=0.
for m in range(1,25):
    cm=F((-1)**m,2**(2*m+1)*factorial(m)*factorial(m+1))
    cp=F((-1)**(m-1),2**(2*m-1)*factorial(m-1)*factorial(m))
    assert 4*m*(m+1)*cm+cp==0
print('Bessel coefficient recurrence exact for m=1,...,24: PASS')
print('General recurrence follows algebraically from the displayed factorial formula.')
print('For 0<t<=1, B(t)>=t/2-t^3/16>=7t/16>0 by alternating terms.')
print('Hence the first positive root alpha exists in (1,4); no fitted root was used.')
print('Scope: exact auxiliary analytic Helmholtz model, NOT an actual physical field.')
