"""Check the scalar modulation algebra by rational arithmetic. No PDE solver."""
from fractions import Fraction as F
from collections import defaultdict

def cosine_product(i, j):
    # signed Fourier frequencies before polynomial approximation
    q = defaultdict(F)
    for a in (i, -i):
        for b in (j, -j):
            q[a+b] += F(1, 4)
    return q

N = 6
for i in range(1, N+1):
    for j in range(1, N+1):
        assert 2 * cosine_product(i, j)[0] == int(i == j)
print("2 times the mean of products of cosines: identity for indices 1..6")
K = 17
for R in (F(3,2), F(2), F(37), F(10**8)):
    M = K*R
    for y in (F(1), (1+R)/2, R):
        r, u = 1/y, y/M
        # R = exp(S), y = exp(s); r' = -r and u' = u
        assert r*M*u == 1 and r*M*u*u == u
        assert (-r)*M*u+r*M*u == 0
        assert r + (1-r) == 1 and -r+r == 0
        assert u <= F(1, K)
    assert (R-1)/M == (1-1/R)/K < F(1,K)
    print("exp(S) =", R, "terminal scaled amplitude =", M/R,
          "integral of u =", (R-1)/M)
# Common translation by length h adds k h (1-mu) to the phase.
# Remove v T from the scaled shape speed and translate by h' = -r v.
for k in (F(1), F(9,2)):
    for mu in (F(-1), F(0), F(1,3), F(1)):
        v = F(3,5)
        dh = -r*v
        assert -v*k*r*(mu-1)+k*dh*(1-mu) == 0
print("Translation compensation sign OK. No existence or spectral certification.")
