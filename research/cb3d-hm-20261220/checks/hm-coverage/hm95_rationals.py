"""Exact-rational checks of the finite Taylor sums in hm95-disk.md.
Uses only integer and Fraction arithmetic. No sampling or angular truncation.
"""
from fractions import Fraction as Q
from math import factorial

N = 18
a = Q("2.4048256")
k = Q("5.5200781")
e = Q(1, 10**7)
A = a*a
K = k*k

def add(*args):
    return [sum(row[j] for row in args if j<len(row))
            for j in range(max(map(len,args)))]

def scale(c, row):
    return [c*y for y in row]

def mul(p,q):
    y = [Q(0)]*(len(p)+len(q)-1)
    for i,b in enumerate(p):
        for j,c in enumerate(q):
            y[i+j] += b*c
    return y

def moment(row,r):
    """Integral of row(t^2) dt on (0,r)."""
    return sum(b*Q(r**(2*i+1),2*i+1) for i,b in enumerate(row))

def coeff(j):
    return Q((-1)**j, 4**j * factorial(j)**2)

def g(x):
    return sum(coeff(j)*x**j for j in range(N+1))

def secant(c,V):
    """Polynomial [g_N(V)-g_N(c)]/(V-c), where V is polynomial in t^2."""
    v=[Q(0)]
    for j in range(N,0,-1):
        h = sum(coeff(i)*c**(i-j) for i in range(j,N+1))
        v = add([h],mul(V,v))
    return v

def show(name,x):
    """Outward rational enclosure in units 10^-9."""
    z=10**9*x
    print(name, z.numerator//z.denominator,
          -((-z.numerator)//z.denominator), "times 10^-9")

assert abs(coeff(N+1))*68**(N+1)<Q(2,10**11)
assert abs(coeff(N+1))*(N+1)*68**N<Q(5,10**12)
for x,sgn in [(a-e,1),(a+e,-1),(k-e,-1),(k+e,1)]:
    y=g(x*x)
    show(str(x),y)
    assert sgn*y>Q(1,10**8)

T = secant(K,[K,1])
V = mul(T,T)
u = moment(mul([0,0,55,-1],V),6)
v = moment(mul([0,1],V),6)
show("U_0",u)
show("V_0",v)
assert Q("8.8")<u<Q("8.9")
assert Q("0.0182")<v<Q("0.0184")

G = secant(A,[K,-K])
D = [A-K,K]
E = [k*(K-A),(3*a-k)*K]
W = scale(2*k,mul(E,mul(D,mul(G,G))))
i0 = moment(W,1)
j0 = moment(mul(D,W),1)
show("I_0",i0)
show("J_0",j0)
assert Q("2.45")<i0<Q("2.47")
assert 140<j0<141

lower=60*(Q("8.5")/320-Q(".019"))
upper=Q(64,3)*(Q(2,17)**3+Q(2,17)**2/6)
show("real lower",lower)
show("tail upper",upper)
assert lower>Q(".45")
assert upper<Q(".09")
assert (Q(3,5)*Q(".45")-Q(".09"))/12==Q(".015")
print("All rational inequalities verified.")
