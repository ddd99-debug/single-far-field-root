# Finite formal boundary recurrence for the symmetric spheres.
# Run with sympy on the module search path.
import sympy as s
from functools import lru_cache
from math import gcd
L,D,N=s.symbols('L D N')
def obstruction(m,p,n):
    x=s.cos(s.pi*p/(2*m))
    def tr(b):
        a=s.chebyshevu(abs(b)-1,x) if b else 0
        return a if b>0 else -a
    a={(0,0):s.S.One}
    for j in range(1,2*m+1):
        b=0
        for r in range(1,j):
            c=0
            for t in range(r):
                for u in range(j-r):
                    if (u,t) in a:
                        c += a[(u,t)]*(L*(r-t)*(j-r-u)+(D*(r-t) if r-t==j-r-u else 0))
            a[j-r,r]=s.expand(-c/(r*(n+j-r)))
            b+=tr(j-2*r)*a[j-r,r]
        if j<2*m:
            a[j,0]=s.expand(-b/tr(j))
    return s.factor(s.expand(b))
if __name__=='__main__':
    for m in (2,3,4,5,6):
        for p in range(1,m,2):
            if gcd(p,m)!=1:continue
            for n in (m,3*m):
                a=obstruction(m,p,n)
                print(m,p,n,s.factor(a) if m<=4 else s.N(s.expand(a),5),flush=True)
