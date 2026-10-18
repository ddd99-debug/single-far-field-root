"""Exact algebra checks for C147 author front calculations.
No numerical scattering, floating computation, optimization, or scan.
Standard-library rational multivariate polynomial arithmetic only.
"""
from fractions import Fraction as F

N=5  # x, b, m2, c4, tau
def const(v):
    return {(0,)*N:F(v)} if v else {}
def var(i):
    k=[0]*N
    k[i]=1
    return {tuple(k):F(1)}
def add(*ps):
    q={}
    for p in ps:
        for k,v in p.items():
            q[k]=q.get(k,F(0))+v
    return {k:v for k,v in q.items() if v}
def mul(a,b):
    q={}
    for ka,va in a.items():
        for kb,vb in b.items():
            k=tuple(i+j for i,j in zip(ka,kb))
            q[k]=q.get(k,F(0))+va*vb
    return {k:v for k,v in q.items() if v}
def scale(p,c):
    return {k:v*F(c) for k,v in p.items() if v*c}
def power(p,n):
    q=const(1)
    for _ in range(n):
        q=mul(q,p)
    return q
def neg(p):
    return scale(p,-1)
def diff(p,i):
    q={}
    for k,v in p.items():
        if k[i]:
            j=list(k)
            j[i]-=1
            q[tuple(j)]=v*k[i]
    return q
def equal(label,a,b):
    assert add(a,neg(b))=={},label
    print(label+": exact identity PASS")

x,b,m,c,tau=[var(i) for i in range(N)]
def f(z):
    return add(power(z,4),power(z,2))
def g(z):
    return add(mul(c,power(z,4)),
               neg(mul(add(scale(m,6),const(1)),power(z,2))))
Px=add(scale(power(x,3),4),scale(x,2))
NN=add(mul(add(scale(m,12),const(2)),b),
       neg(scale(mul(c,power(b,3)),4)))
J=add(neg(add(Px,NN)),
      scale(mul(add(power(x,2),neg(m),mul(c,power(b,2))),tau),6),
      scale(mul(add(mul(c,b),neg(x)),power(tau,2)),4),
      mul(add(const(1),c),power(tau,3)))
lhs=add(f(add(x,neg(tau))),g(add(b,tau)),neg(f(x)),neg(g(b)))
equal("Negative radial-null factorization",lhs,mul(tau,J))

# Substitute r=x-b into the derivative lower-bound identity.
r=add(x,neg(b))
lower=add(scale(add(power(r,2),neg(m)),6),scale(mul(r,b),4),
          mul(add(const(-2),scale(c,14)),power(b,2)))
remainder=add(scale(mul(add(r,mul(add(const(1),neg(c)),b)),
                             add(b,neg(tau))),8),
              scale(mul(add(const(1),c),power(tau,2)),3))
equal("J derivative minus stated lower bound",add(diff(J,4),neg(lower)),remainder)

bb=F(4,5)
ss=F(769,625)
upper=F(7,8)
assert bb**4+bb**2<ss<upper**4+upper**2
nval=2*bb-4*bb**3
assert nval==F(-56,125)
jhalf_bound=-4*upper**3+3*upper**2-3*upper+F(1709,500)
assert jhalf_bound==F(6563,16000)>0
assert 2*F(1,2)**2<bb**2
print("Finite hostile geometry: exact root bracket 4/5 < x_* < 7/8 PASS")
print("Finite hostile geometry: N =",nval)
print("J(1/2) > J_lower =",jhalf_bound,"> 0 PASS")
print("sqrt(2) tau_n < B_* follows from 2(1/2)^2 < (4/5)^2 PASS")

# Normalize the slice margin by R^2 and multiply by 256 Lambda^4:
# 2h-h^2-3r^2, h=1/(16 Lambda^2), r=1/(8 Lambda).
l=var(0)
margin_scaled=add(scale(power(l,2),32),const(-1),scale(power(l,2),-12))
equal("Complete closed-slice scaled margin",margin_scaled,add(scale(power(l,2),20),const(-1)))

print("Scope: exact author algebra only; no independent acceptance, no old-atlas separation, no middle arrival.")

