"""C091 A2 exact finite diagnostics; no numerical scattering and no floating arithmetic."""
from fractions import Fraction as F
from math import factorial

def mul(z,w):
    return (z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0])
def scale(z,c):
    return (z[0]*c,z[1]*c)
def ipow(n):
    return ((F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1)))[n%4]
def df(l):
    out=1
    for j in range(1,2*l,2): out*=j
    return out

checks=0
for l in range(1,41):
    for a in range(l+1):
        p=F(1)
        for b in range(a):
            p*=F(2*(l-b),2*l-b)
        # finite radial coefficient at z^(a-l-1)
        j=l-a
        radial=scale(ipow(j-l-1), F(factorial(l+j),2**j*factorial(j)*factorial(l-j)))
        bform=scale(mul(ipow(-1),ipow(-a)), F(df(l),factorial(a))*p)
        assert radial==bform,(l,a,radial,bform)
        assert F(0)<=1-p<=F(a*(a-1),2*l)
        checks+=1
    for a in range(l+1,l+12):
        assert F(1)<=F(a*(a-1),2*l)

# Exact beta integral I_n=integral_0^pi sin^(2n+1)t dt:
I=F(2)
for n in range(1,41):
    I*=F(2*n,2*n+1)
    target=F(2**(2*n+1)*factorial(n)**2,factorial(2*n+1))
    assert I==target
    # The proposed N_n^2 times a^2*pi*I_n equals one symbolically.
    inverse_factor=F(factorial(2*n+1),2**(2*n+1)*factorial(n)**2)
    assert inverse_factor*I==1

chi=F(1,64)
bracket=1-chi-chi*(1+chi)/2
assert bracket>F(1,2)
print("Exact coefficient comparisons:",checks)
print("Hankel radial coefficients and B_l product agree for l=1,...,40.")
print("Product-deficit bounds checked for all finite coefficients in those orders.")
print("Tail comparison checked for eleven exact integer tail indices per order.")
print("Exact sphere-harmonic normalization recurrence checked n=1,...,40.")
print("Nonstationarity bracket at chi=1/64:",str(bracket),"> 1/2.")
print("All arithmetic uses integers and Fraction pairs; no scattering computation, floats or optimizer.")
print("Finite checks are diagnostics only; general proofs are in PROOF.md sections 2,3,5.")

