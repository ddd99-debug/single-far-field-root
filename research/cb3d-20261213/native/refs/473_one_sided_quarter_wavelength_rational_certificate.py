"""Exact rational estimates used in the one-sided Dirichlet obstacle theorem."""
from fractions import Fraction as F
from math import factorial, prod

a, R, t = F(33,20), F(112,25), F(11,10)
L = 14

def cos_sin(x, odd):
    b = [(-1)**n * x**(2*n+odd) / factorial(2*n+odd) for n in range(31)]
    u, v = sum(b[:-1]), sum(b)
    return min(u,v), max(u,v)

def j_interval(ell):
    term = a**ell / prod(range(1,2*ell+2,2))
    total = term
    for n in range(1,23):
        term *= -a*a / (2*n*(2*ell+2*n+1))
        prev, total = total, total+term
    return min(prev,total), max(prev,total)

def hankel_squared(ell):
    c = F(1)
    total = c
    for m in range(ell):
        c *= F((2*m+1)*(ell*(ell+1)-m*(m+1)),2*(m+1))
        total += c/R**(2*m+2)
    return total/R**2

def scale(I,s):
    return min(s*I[0], s*I[1]), max(s*I[0], s*I[1])

def plus(I,J):
    return I[0]+J[0],I[1]+J[1]

# Y_l = -a^(l+1)y_l(a)/(2l-1)!!.
C, S = cos_sin(a,0),cos_sin(a,1)
Y = [C,plus(C,scale(S,a))]
for ell in range(1,L+1):
    beta = -a**2/((2*ell-1)*(2*ell+1))
    Y.append(plus(Y[-1],scale(Y[-2],beta)))
B = max(Y[L-1][1],Y[L][1])
assert Y[L-1][0] > 0 and Y[L][0]-B*a**2/(2*(2*L-1)) > F(4,5)
part_S = part_V = F(0)
for ell in range(L+1):
    jl,jh = j_interval(ell)
    assert jl > 0
    yh = -Y[ell][0] * prod(range(1,2*ell,2))/a**(ell+1)
    ratio_upper = yh/(jl if yh>=0 else jh)
    assert t > ratio_upper
    weight = (2*ell+1)/(t-ratio_upper)
    part_S += weight
    part_V += weight*hankel_squared(ell)
n = L+1
D = prod(range(1,2*n,2))
S_tail = F(5,4)*a**(2*n+1)/D**2/(1-a*a/(2*n+1)**2)
# R < 9/2, exp(R) < 100, since e < 11/4 and (11/4)^9 < 10000.
assert R < F(9,2) and F(11,4)**9 < 10000
V_tail = F(5,4)*a/R**2 * 10000*(a/R)**(2*n)/(1-(a/R)**2)
s_bound, v_bound = part_S+S_tail, part_V+V_tail
assert s_bound < F(719,250) and v_bound < F(769,5000)
assert (1+t*t)*s_bound*v_bound < F(49,50)
sR,cR = cos_sin(R,1),cos_sin(R,0)
assert sR[0]-R*cR[1] > F(1,25)
print("S,V upper, output amplitude squared upper (decimal displays only)")
for x in (s_bound,v_bound,(1+t*t)*s_bound*v_bound):
    print(float(x))
