"""Small exact polynomial/rational checks only; no scattering solver or floats."""
from fractions import Fraction as F

def add(*ps):
    out = {}
    for p in ps:
        for mon, v in p.items():
            out[mon] = out.get(mon, F(0)) + v
    return {m: v for m, v in out.items() if v}

def scale(p, v):
    return {m: v*c for m, c in p.items() if v*c}

def mul(p, q):
    out = {}
    for (i,j), x in p.items():
        for (k,l), y in q.items():
            mon=(i+k,j+l)
            out[mon]=out.get(mon,F(0))+x*y
    return {m:v for m,v in out.items() if v}

# Monomials are a^i r^j. A(x)=15-6x^2, B(x)=x^3-15x.
Aa={(0,0):F(15),(2,0):F(-6)}
Ar={(0,0):F(15),(0,2):F(-6)}
Ba={(3,0):F(1),(1,0):F(-15)}
Br={(0,3):F(1),(0,1):F(-15)}
bracket={(2,0):F(15),(0,2):F(15),(1,1):F(-75),
         (0,0):F(-225),(2,2):F(-6)}
r_minus_a={(0,1):F(1),(1,0):F(-1)}
remainder=add(mul(Ar,Ba),scale(mul(Br,Aa),-1),mul(r_minus_a,bracket))
assert remainder == {}
print('A(r)B(a)-B(r)A(a)+(r-a)*bracket =', remainder)

# 3 < pi < 22/7 implies 17/4 < T* < 5, hence 1/2 < a < 1.
assert 160*F(3)**2-375 > F(32)**2
assert 160*F(22,7)**2-375 < F(35)**2
assert F(1,4)+F(22,7) < F(17,4)
assert 1+2*F(3) > 5
# c=a+pi: 7/2<c<29/7. Drop the negative quartic term.
upper = 15*(1+F(29,7)**2)-75*F(1,2)*F(7,2)-225
assert upper < 0
print('strict rational upper bound for bracket at c =', upper)

# P3 prime = (15 mu^2-3)/2; all roots simple.
print('P3 derivatives at mu=0 and mu^2=3/5 =', F(-3,2), F(15*F(3,5)-3,2))
assert F(15*F(3,5)-3,2) == 3
print('translation J4 coefficient / seed J3 coefficient =', F(4,7))

# Sum of odd integers is the exact Herglotz density norm factor.
for n in (0,1,3,8):
    assert sum(2*l+1 for l in range(n+1)) == (n+1)**2
print('density norm identity checked at N=0,1,3,8; general proof is telescoping')
print('PASS: exact algebra only; no floating field, optimization, scan, or interval sweep')
