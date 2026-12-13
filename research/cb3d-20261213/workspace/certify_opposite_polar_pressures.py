"""Rational interval enclosure of the two true polar pressures of a sound-soft ball."""
from fractions import Fraction as F

def point(x):
    x = F(x)
    return (x, x)

def add(x, y):
    return x[0] + y[0], x[1] + y[1]

def neg(x):
    return -x[1], -x[0]

def mul(x, y):
    values = [a*b for a in x for b in y]
    return min(values), max(values)

def inv(x):
    assert x[0] > 0 or x[1] < 0
    return 1/x[1], 1/x[0]

def sq(x):
    return (F(0) if x[0] <= 0 <= x[1] else min(a*a for a in x),
            max(a*a for a in x))

def cadd(z, w):
    return add(z[0], w[0]), add(z[1], w[1])

def cneg(z):
    return neg(z[0]), neg(z[1])

def cscale(x, z):
    return mul(x, z[0]), mul(x, z[1])

def recip(z):
    return cscale(inv(add(sq(z[0]), sq(z[1]))), (z[0], neg(z[1])))

def cmul(z, w):
    return (add(mul(z[0], w[0]), neg(mul(z[1], w[1]))),
            add(mul(z[0], w[1]), mul(z[1], w[0])))

def polar_ratio(t):
    # H_l = i*t*exp(-it)*h_l^(1)(t), and R*g has common factor exp(-it).
    zero, one = point(0), point(1)
    prev, cur = (one, zero), (inv(t), point(-1))
    north = south = (zero, zero)
    power = (one, zero)
    nmax = 13
    for ell in range(nmax+1):
        hl = prev
        term = cscale(point(2*ell+1), cmul(power, recip(hl)))
        north = cadd(north, term)
        south = cadd(south, term if ell%2 == 0 else cneg(term))
        power = (neg(power[1]), power[0])
        nxt = cadd(cscale(mul(point(2*ell+3),inv(t)),cur), cneg(prev))
        prev, cur = cur, nxt
    # Re H_{nmax+1} positive; the recurrence gives at least doubling thereafter.
    assert prev[0][0] > 10**13 and cur[0][0] > 2*prev[0][1]
    tail = F(4*(nmax+1)+6,10**13)
    err = (-tail,tail)
    north, south = cadd(north,(err,err)), cadd(south,(err,err))
    return cmul(north,recip(south))

def certify():
    # Grid includes both endpoints. Bounds use only exact rational arithmetic.
    left, right = 720, 780
    for j in range(left,right):
        ratio = polar_ratio((F(j,1000),F(j+1,1000)))
        assert -F(1,2)<ratio[0][0]<=ratio[0][1]<-F(3,10)
    lo = polar_ratio(point(F(left,1000)))[1]
    hi = polar_ratio(point(F(right,1000)))[1]
    assert lo[0] > F(3,100) and hi[1] < -F(4,100)
    print("Re(g_N/g_S) in (-1/2,-3/10) throughout [18/25,39/50].")
    print("Im(g_N/g_S) > 3/100 at 18/25 and < -4/100 at 39/50.")

if __name__ == "__main__":
    certify()

