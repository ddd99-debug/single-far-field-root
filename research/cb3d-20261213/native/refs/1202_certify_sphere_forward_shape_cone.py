"""Exact rational certificate for the forward shape derivative at kR = 4."""
from fractions import Fraction as F

def add(a, b):
    return a[0] + b[0], a[1] + b[1]

def scale(t, a):
    return t * a[0], t * a[1]

def product(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]

def reciprocal(a):
    norm = a[0]**2+a[1]**2
    return a[0]/norm, -a[1]/norm

def truncated_conormal(t):
    hankel = (F(0), -F(1,4))
    next_hankel = (-F(1,4), -F(1,16))
    legendre, next_legendre = F(1), t
    phase = (F(0), F(-1))
    result = (F(0), F(0))
    for n in range(25):
        term = product(phase,reciprocal(hankel))
        result = add(result,scale(F(2*n+1,16)*legendre,term))
        hankel, next_hankel = next_hankel, add(scale(F(2*n+3,4),next_hankel),scale(-1,hankel))
        legendre, next_legendre = next_legendre, ((2*n+3)*t*next_legendre-(n+1)*legendre)/(n+2)
        phase = (-phase[1],phase[0])
    assert hankel[0] > 10**16 and next_hankel[0] > 2*hankel[0]
    assert result[0]**2+result[1]**2 < 16
    return result

def certify():
    # The true conormal differs by < 10^-14 in modulus from the sum.
    # Its product therefore differs from the two truncated products by < 10^-12.
    margin = F(1,10**12)
    rows = [(F(0),(539,540),(51,52)),(F(11,12),(-133,-132),(148,149)),
            (F(1),(-298,-297),(-140,-139))]
    for t, real, imag in rows:
        value = product(truncated_conormal(t),truncated_conormal(-t))
        for coordinate, bounds in zip(value,(real,imag)):
            assert F(bounds[0],1000)+margin < coordinate < F(bounds[1],1000)-margin
        print(t, real, imag)
    # Cross products of all possible consecutive rows, bounds in 10^-6 units.
    for number in range(3):
        _, (ax,bx), (ay,by) = rows[number]
        _, (cx,dx), (cy,dy) = rows[(number+1)%3]
        lower = min(x*y for x in (ax,bx) for y in (cy,dy))
        lower -= max(x*y for x in (ay,by) for y in (cx,dx))
        assert lower > 0
        print("cross lower",lower)

if __name__ == "__main__":
    certify()

