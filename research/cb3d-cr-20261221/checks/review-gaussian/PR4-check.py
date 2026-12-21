"""Exact rational certificate for the radius-12 cap and its outward equatorial ray.
Part I adapts FIX/authors/body-check.py. Run in ordinary Python without -O.
"""
from fractions import Fraction as Q
from math import comb, factorial, prod
if not __debug__:
    raise RuntimeError("Run without -O")
B, N = 12, 48
x,y = Q(0),Q(1)
def rot(a,n):
    u,v=a
    for _ in range(n%4): u,v=-v,u
    return u,v
def sq(a): return sum(q*q for q in a)
def mul(a,b):
    u,v=a
    x,y=b
    return u*x-v*y,u*y+v*x
def scale(q,a): return tuple(q*x for x in a)
def plus(a,b): return tuple(x+y for x,y in zip(a,b))
def conj(a): return a[0],-a[1]
z=[(x,-y),(-y,-y/B)]
for n in range(1,N):
    z.append(plus(scale(Q(2*n+1,B),z[-1]),scale(-1,z[-2])))
assert sq(z[N])>9*sq(z[N-1])>0 and Q(2*N+1,B)-Q(1,3)>3
assert Q(2*N+3,3*(2*N+1))<Q(1,2)
c=[scale(Q(2*n+1,B)/sq(w),rot(conj(w),n)) for n,w in enumerate(z)]
tail=Q(1,10**16)
assert sq(c[N])<tail**2
def elevation(n,j):
    return Q(sum((-1)**(n-p)*comb(n,p)**2*comb(N-n,j-p)
                 for p in range(max(0,j-N+n),min(n,j)+1)),comb(N,j))
rows=[[sum(elevation(n,j)*c[n][d] for n in range(N+1))
       for j in range(N+1)] for d in range(2)]
def split(row):
    l,r=[],[]
    while row:
        l.append(row[0])
        r.append(row[-1])
        row=[(a+b)/2 for a,b in zip(row,row[1:])]
    return l,r[::-1]
cut=Q(1,256)
def certify(rows,depth=0):
    if any(min(r)>cut or max(r)<-cut for r in rows):return 1,depth
    assert depth<24
    a,b=split(rows[0])
    c,d=split(rows[1])
    p,i=certify([a,c],depth+1)
    q,j=certify([b,d],depth+1)
    return p+q,max(i,j)
print("Pressure",B,N,tail,cut,certify(rows),flush=True)
# Ray. All exponentials evaluated at integer multiples of 1/L, with
# Taylor polynomials of degree 640 or repeated interval-free powering.
M=640
D,L=10**90,8192
assert Q(128**(M+1),factorial(M+1))<Q(1,D)
def expq(u):
    t=Q(1)
    a=(t,0)
    for m in range(1,M+1):
        t=t*u/m
        a=plus(a,rot((t,0),m))
    return tuple(int(k*D) for k in a)
def times(a,b):return tuple(v//D for v in mul(a,b))
A=[expq(Q(1,L))]
for i in range(21): A.append(times(A[-1],A[-1]))
def expi(j):
    assert 0<=j<=128*L
    v=(D,0)
    for i,z0 in enumerate(A):
        if (j>>i)&1:v=times(v,z0)
    return v
e=tuple(Q(k,D) for k in expq(Q(-2*B)))
P=[Q(1),Q(0)]
for n in range(1,N):P.append(-n*P[-2]/(n+1))
assert sum((2*n+1)*P[n]**2 for n in range(N+1))<36
n=N+1
assert 2*(2*n+1)*(2+Q(n+1,B))**2*Q(B**n,prod(range(1,2*n+2,2)))<Q(1,10**20)
v=[(0,0)]*(N+2)
for n,w in enumerate(z):
    b=scale(-(2*n+1)*P[n]/2,rot(plus((1,0),scale(1/sq(w),mul(e,mul(conj(w),conj(w))))),n))
    t=1
    for m in range(n+1):
        v[m+1]=plus(v[m+1],scale(t,rot(b,m-n-1)))
        if m<n:t=t*(n-m)*(n+m+1)//(2*m+2)
    assert sum(Q(factorial(n+m),2**m*factorial(m)*factorial(n-m)*B**m) for m in range(n+1))<10**40
# D times coefficients rounded toward zero, and their formal derivative.
v=[tuple(int(k*D) for k in a) for a in v]
assert sum(Q(abs(x)+abs(y),B**j) for j,(x,y) in enumerate(v))<D*10**42
der=[plus(rot(u,1),scale(1-j,v[j-1]) if j else (0,0)) for j,u in enumerate(v+[(0,0)])]
def evaluate(j,co):
    # D times real part. Horner floor after each L/j multiplication.
    x=y=0
    for a,b in reversed(co): x,y=a+L*x//j,b+L*y//j
    return times(expi(j),(x,y))[0]
def positive(l,r,gradient=False):
    j=(l+r)//2
    assert 2*j==l+r
    val=evaluate(j,der if gradient else v)+(0 if gradient else D)
    lip=6*(1+N*(N+1)//B**2+2) + 2 if gradient else 32
    if (val-D//10**12)*L>lip*D*(j-l):return 1,r-l
    assert j-l>=2,(l,r,j,val)
    p,u=positive(l,j,gradient)
    q,w=positive(j,r,gradient)
    return p+q,min(u,w)
for i in range(B,128):
    if i==B:
        print('Derivative',positive(i*L,i*L+L//4,True))
        t=[positive(i*L+L//4,i*L+L//2),positive(i*L+L//2,(i+1)*L)]
    else:t.append(positive(i*L,(i+1)*L))
print('Real total',sum(n for n,_ in t),min(u for _,u in t),'step units 1/',L)
assert 6*B<128
print('All checks passed')
