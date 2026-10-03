"""R1 independent exact rational checks. No numerical scattering or imports of project code."""
from fractions import Fraction as F

def add(a, b):
    c = dict(a)
    for k, v in b.items():
        c[k] = c.get(k, F(0)) + v
    return {k: v for k, v in c.items() if v}

def scale(a, q):
    return {k: q*v for k, v in a.items() if q*v}

def mul(a, b):
    c = {}
    for (s, p), x in a.items():
        for (t, q), y in b.items():
            k = (s+t, p+q)
            c[k] = c.get(k, F(0)) + x*y
    return {k: v for k, v in c.items() if v}

def power(a, n):
    ans = {(0, 0): F(1)}
    for _ in range(n):
        ans = mul(ans, a)
    return ans

one, zero = {(0, 0): F(1)}, {}
s, p = {(1, 0): F(1)}, {(0, 1): F(1)}
def pairadd(a, b):
    return add(a[0], b[0]), add(a[1], b[1])

def pairscale(a, q):
    return scale(a[0], q), scale(a[1], q)

def times_r(a):
    # r^2=s*r-p, with s=a+b and p=a*b.
    return scale(mul(p, a[1]), -1), add(a[0], mul(s, a[1]))

A = [(one, zero), (one, zero)]
B = [(zero, zero), (zero, scale(one, -1))]
for l in range(1, 6):
    A.append(pairadd(pairscale(A[l], 2*l+1), pairscale(times_r(times_r(A[l-1])), -1)))
    B.append(pairadd(pairscale(B[l], 2*l+1), pairscale(times_r(times_r(B[l-1])), -1)))

s_squared = {(0, 2): F(2, 5), (0, 1): F(7), (0, 0): F(15)}
expected = [
    {}, {0:F(1)}, {0:F(9),1:F(3)}, {},
    {0:F(-4725),1:F(-3150),2:F(-600),3:F(-32)},
    {0:F(-382725),1:F(-255150),2:F(-48195),3:F(-2457),4:F(-9,5)},
    {0:F(-39293100),1:F(-23856525),2:F(-3206385),3:F(163863),4:F(189126,5),5:F(5901,5)},
]
for l in range(7):
    q = add(mul(A[l][1], B[l][0]), scale(mul(B[l][1], A[l][0]), -1))
    reduced = {}
    for (ns, np), value in q.items():
        assert ns % 2 == 0, (l, ns, np)
        reduced = add(reduced, scale(mul(power(s_squared, ns//2), {(0,np):F(1)}), value))
    got = {np:v for (ns,np),v in reduced.items()}
    assert all(ns == 0 for ns,np in reduced)
    assert got == expected[l], (l, got, expected[l])
    print('Q_%d coefficients by p-power:' % l, {k:str(v) for k,v in sorted(got.items())})

pi_lower = 4*sum((F((-1)**j, 2*j+1) for j in range(8)), F(0))
assert pi_lower > 3
print('Rational lower bound for pi:', pi_lower, '>3')
assert F(22,7)**2 < 10
assert F(22,7)**2 + 5 == F(27,7)**2
print('b<7 endpoint: pi^2<(22/7)^2; T<5; (22/7)^2+5=(27/7)^2')
q6_positive = 163863*5 + F(189126,5)*25 + F(5901,5)*125
assert q6_positive == 1912470 and q6_positive < 3206385
print('Q6 positive-part bound divided by p^2:', q6_positive)
e3_bound = F(5,36)**3 * F(279*6,65)
assert e3_bound == F(775,11232) and e3_bound < 1
print('|E3|/(a/b) strict rational upper bound:', e3_bound)

# Exact polynomial division for integral x^4(1-x)^4/(1+x^2).
poly = [F(0)]*4 + [F(1),F(-4),F(6),F(-4),F(1)]
quot = [F(0)]*7
for deg in range(8,1,-1):
    c = poly[deg]
    quot[deg-2] = c
    poly[deg] -= c
    poly[deg-2] -= c
assert all(v == 0 for v in poly[2:])
assert poly[:2] == [F(-4),F(0)]
quot_integral = sum((v/F(i+1) for i,v in enumerate(quot)), F(0))
assert quot_integral == F(22,7)
print('pi upper-bound integral: polynomial integral =', quot_integral, '; remainder = -4/(1+x^2)')
print('ALL EXACT CHECKS PASSED. No floating-point values, scans, or model/service calls.')
