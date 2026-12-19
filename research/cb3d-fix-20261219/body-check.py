"""Rational Bernstein certificate, unit frequency, radius 8 sphere.
No floating-point estimates, external packages, or PDE solver.
"""
from fractions import Fraction as Q
from math import comb

if not __debug__:
    raise RuntimeError("Run without -O")

N = 32
z = [(Q(0), Q(-1)), (Q(-1), Q(-1,8))]
for n in range(1,N):
    z.append(tuple(Q(2*n+1,8)*a-b for a,b in zip(z[-1],z[-2])))

def norm2(u):
    return u[0]**2 + u[1]**2

assert norm2(z[N]) >= 9*norm2(z[N-1]) > 0
assert Q(2*N+1,8)-Q(1,3) >= 3
assert Q(2*N+3,3*(2*N+1)) < Q(1,2)

def coeff(n):
    a,b = z[n]
    u,v = a,-b
    for j in range(n%4):
        u,v = -v,u
    factor = Q(2*n+1,8)/norm2(z[n])
    return u*factor,v*factor

c = [coeff(n) for n in range(N+1)]
tail = Q(1,10**14)
assert norm2(c[N]) < tail**2

def elevation(n,j):
    return Q(sum((-1)**(n-p)*comb(n,p)**2*comb(N-n,j-p)
                 for p in range(max(0,j-N+n),min(n,j)+1)),comb(N,j))

rows = [[sum(elevation(n,j)*c[n][d] for n in range(N+1))
         for j in range(N+1)] for d in range(2)]
x,y=[r[0] for r in rows]
u,v=[r[-1] for r in rows]
assert x*x+y*y<9 and u*u+v*v<1
assert v*x-u*y < -Q(21,200)
assert -Q(21,200) + 4*tail+tail**2 < -Q(1,10)

def split(row):
    l,r=[],[]
    while row:
        l.append(row[0])
        r.append(row[-1])
        row=[(a+b)/2 for a,b in zip(row,row[1:])]
    return l,r[::-1]

cut = Q(1,64)
def certify(rows,depth):
    if any(min(r)>cut or max(r)<-cut for r in rows):
        return 1,depth
    assert depth<25
    a,b=split(rows[0])
    c,d=split(rows[1])
    p,i=certify([a,c],depth+1)
    q,j=certify([b,d],depth+1)
    return p+q,max(i,j)

leaves,depth = certify(rows,0)
assert cut-tail>Q(3,200)
print("Truncation degree",N)
print("Uniform tail <",tail)
print("Dyadic Bernstein leaves",leaves,"max depth",depth)
print("Sphere inf |q| > 3/200 and Im(q(+d)conj(q(-d))) < -1/10")
print("Only the reference sphere checked numerically. No exact second wall inferred.")
