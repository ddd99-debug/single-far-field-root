"""Exact finite identities only; no asymptotic or physical claim is tested."""
from fractions import Fraction as Q
from math import factorial
import json
from pathlib import Path

counts = {}
def check(name, lhs, rhs):
    assert lhs == rhs, (name, lhs, rhs)
    counts[name] = counts.get(name, 0) + 1

def rise(x,n):
    ans=Q(1)
    for j in range(n): ans*=x+j
    return ans

def df(l):
    ans=1
    for j in range(1,l+1): ans*=2*j-1
    return ans

def d(n): return Q(n*(n-1),2*(2*n+1))

def leg(l,n,der=0):
    m=n+der
    if m>l or (l-m)%2: return Q(0)
    r=(l-m)//2
    base=Q((-1)**r*factorial(2*l-2*r),
           2**l*factorial(r)*factorial(l-r)*factorial(m))
    return base*Q(factorial(m),factorial(n))

def gid(l): return d(l-2)/Q(df(l-3)*df(l-2)*df(l-1))

for n in range(2,38):
    f=1/(Q(factorial(n))*rise(Q(1,2),n)*rise(Q(3,2),n))
    A=2*n**4-Q(7,2)*n*n+Q(3,2)*n
    B=4*n**4-4*n**3-n*n+n
    check('W_principal_polynomial',gid(n+2)*leg(n+2,n,2),A*f/4**n)
    check('Q_principal_polynomial',
          Q(n*(n-1),df(n-1)*df(n)**2)*leg(n,n),B*f/4**n)
    check('plane_radiation_polynomial',
          Q(2*n+1,df(n+1)*df(n)**2)*leg(n,n),(2*n+1)*f/4**n)
    for r in range(0,13):
        check('Psecond_conversion',leg(n+2+2*r,n,2)/leg(n+2,n,2),
              (-1)**r*rise(Q(n)+Q(5,2),r)/factorial(r))
        check('P_conversion',leg(n+2*r,n)/leg(n,n),
              (-1)**r*rise(Q(n)+Q(1,2),r)/factorial(r))
        if r:
            ratio=Q(1,64**r)*d(n+2*r)/d(n)
            ratio/=rise(Q(n)-Q(1,2),2*r)*rise(Q(n)+Q(1,2),2*r)*rise(Q(n)+Q(3,2),2*r)
            check('triple_factorial_shift',gid(n+2+2*r)/gid(n+2),ratio)
            factor=(1+Q(2*r,n))*(1+Q(2*r,n-1))*(1-Q(2*r,Q(n+2*r)+Q(1,2)))
            check('d_ratio_factored',d(n+2*r)/d(n),factor)
    for h in range(0,8):
        l=n+2*h+2
        for s in range(h+1):
            j=n+2*s
            # The arbitrary diagonal mu_j=j^2+3j+1 checks the exact D basis map.
            delta=(j*j+3*j+1)-(l*l+3*l+1)
            direct=(-1)**h*2*(2*j+1)*delta*leg(j,n)*gid(l)
            direct/=leg(n+2,n,2)*gid(n+2)
            displayed=(-1)**(h+s)*Q(2*(2*n+4*s+1)*delta,(2*n+1)*(2*n+3))
            displayed*=rise(Q(n)+Q(1,2),s)/factorial(s)*gid(l)/gid(n+2)
            check('D_double_index_formula',direct,displayed)

for l in range(2,39):
    for n in range(0,l+1):
        lhs=leg(l,n,2)-(leg(l,n-2,2) if n>=2 else 0)
        rhs=-l*(l-1)*leg(l,n)
        rhs+=sum(2*(2*j+1)*leg(j,n) for j in range(l%2,l,2))
        check('squared_sine_Psecond_identity',lhs,rhs)

result={"arithmetic":"fractions.Fraction; exact integers and rational numbers",
        "checks":counts,"total_checks":sum(counts.values()),
        "result":"all exact identities matched",
        "scope":"Finite algebraic checks only. The analytic full-tail proofs are not numerical tests."}
out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))

