"""Rational bounds in example.md, Lemma 2. Standard library, no quadrature."""
from fractions import Fraction as F
from math import factorial as fact

if not __debug__:
    raise RuntimeError("Run without -O so every inequality is checked.")


def atan_inv(n, N):
    return sum((-1)**j * F(1, (2*j+1)*n**(2*j+1)) for j in range(N+1))


pl, ph = F("3.14159"), F("3.14160")
assert pl < 16*atan_inv(5, 9)-4*atan_inv(239, 10)
assert ph > 16*atan_inv(5, 10)-4*atan_inv(239, 9)


def bessel(lo, hi, ell=0):
    def term(x, j):
        return (x/2)**(2*j+ell)/(fact(j)*fact(j+ell))
    # Tail is alternating and decreasing from the first omitted term.
    assert (hi/2)**2 < 22*(22+ell)
    u = sum((-1)**j*term(hi if j % 2 else lo, j) for j in range(21))
    v = sum((-1)**j*term(lo if j % 2 else hi, j) for j in range(21))
    e = term(hi, 21)
    return u-e, v+e


al, ah, bl, bh = map(F, ("2.40482", "2.40483", "5.52007", "5.52009"))
assert bessel(al, al)[0] > 0 > bessel(ah, ah)[1]
assert bessel(bl, bl)[1] < 0 < bessel(bh, bh)[0]
for l, h, u, v in [(al, ah, ".518", ".520"), (bl, bh, "-.342", "-.338")]:
    low, high = bessel(l, h, 1)
    assert F(u) < low < high < F(v)
assert bessel(al**2/bh, ah**2/bl)[0] > F(".740")
print("Bessel signs and interval bounds verified")

rl, rh = F("6.22"), F("6.23")
r2l, r2h = (4*bl**2-ah**2)/3, (4*bh**2-al**2)/3
assert rl**2 < r2l < r2h < rh**2
xl, xh = F("2.70"), F("2.72")
assert xl < rl*al/bh < rh*ah/bl < xh
hl, hh = F("6.81"), F("6.82")
assert hl**2 < pl**2*r2l*3/(bh**2-al**2)
assert hh**2 > ph**2*r2h*3/(bl**2-ah**2)
assert rh**2-xl**2 < F("5.65")**2 and rh+xh < 9
assert ph*rh**2*(F(".520")/F(".740"))**2 < F("7.8")**2
assert (ph*rh/(hl*bl*F(".518")))**2 * ph*rh**2 * F(".342")**2 < F("7.8")**2
print("Cylinder and two pressure norm bounds verified")


def g_upper(h, y):
    u = (h-1)/(h+1)
    log_upper = 2*sum(u**(2*j+1)/(2*j+1) for j in range(15))
    log_upper += 2*u**31/(31*(1-u*u))
    return (F(3, 2)*log_upper+2*(1/h-1)
            + (1+y**(-2))*(1-h**(-2))/4 + (1-h**(-4))/(8*y**2))


y = F("3.4")
for r, h, upper in [("5.65", "1.94", ".236"), ("9", "2.83", ".517")]:
    assert 1+(F(r)/y)**2 < F(h)**2
    assert g_upper(F(h), y) < F(upper)
bound = F("7.8")**2*F(".753")/(16*pl)
assert bound < F(".96")**2
print("Squared derivative norm <=", bound, "< (.96)^2")
