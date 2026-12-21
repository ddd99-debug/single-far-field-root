"""Independent angular-frequency diagonalization around the two straight rays."""
from functools import lru_cache
from math import comb
from fractions import Fraction as F
import sympy as S
I=S.I
q=S.Rational
h={2:q(1,2),3:-q(1,48)}
def times(A,B):
    C={}
    for u,a in A.items():
        for v,b in B.items():
            if u+v<=5:C[u+v]=C.get(u+v,0)+a*b
    return C
hp=[{0:1}]
for r in range(3):hp.append(times(h,hp[-1]))
dh={p:(p+1)*x for p,x in h.items()}
metric={0:1,**times(dh,dh)}
@lru_cache(None)
def plane(n,l,r,der):
    # Expand (1+iH)^((n+l)/2) (1-iH)^((n-l)/2).
    assert (n+l)%2==0
    a,b=(n+l)//2,(n-l)//2
    return sum(hp[u].get(r,0)*(u+1 if der else 1)*sum(S.binomial(a,j)*S.binomial(b,u+der-j)*I**j*(-I)**(u+der-j) for j in range(u+der+1)) for u in range(3))
@lru_cache(None)
def jet(n0,k):
    m=abs(n0)
    tau=(-1)**(m//2+1)
    t={0:{m:-I/2,-m:I/2}}
    def face(r,der):
        return S.expand(sum(c*plane(n0+j,l,r-j,der) for j,d in t.items() if r>=j for l,c in d.items()))
    for r in range(1,6):
        n=n0+r
        if r==4 and n0 < -6: continue # relative 4 does not enter 5
        src={}
        for j in range(r-1):
            a=r-j-2
            V=-2*(q(1,4)-k**2)*(-1)**a*(a+1)
            for u in range(a+1):
                fac=comb(a,u)*((1-I)/2)**u*((1+I)/2)**(a-u)
                for l,c in t.get(j,{}).items():
                    key=l+2*u-a
                    src[key]=src.get(key,0)+c*V*fac
        A=t[r]={}
        for l,v in src.items():
            v=S.expand(v)
            if v==0:continue
            assert n*n!=l*l
            A[l]=v/(n*n-l*l)
        defect=face(r,0)
        if n%2==0 and (-1)**(n//2)!=tau:
            assert not defect, (n0,k,n,defect)
        elif defect:
            y=0 if n%2==0 else tau*S.Integer(-1)**((n-1)//2)
            A[n]=-defect*(1-I*y)/2
            A[-n]=-defect*(1+I*y)/2
        assert face(r,0)==0, (n0,k,r,defect,face(r,0),A)
    return {r:face(r,1) for r in range(6)}
def density(k,l,m):
    return times(metric,times(jet(2,k),jet(-m,l)))
s=density(0,3,6)[5]
ab=[S.expand(density(1,l,6)[5]-s) for l in (2,4)]
assert ab==[q(14,15),-q(472,15)],ab
assert ab[0]+q(5,4)*ab[1]==-q(192,5)
print('J.15 and projected period:',ab,ab[0]+q(5,4)*ab[1],flush=True)
k,l=S.symbols("k l")
for m in range(8,25,2):
    F5=density(k,l,m)
    p=S.Poly(S.expand(F5[5]),k,l)
    assert p.coeff_monomial(l**4)==-q(m,(m-3)*(m-1))
    assert p.coeff_monomial(k**2*l**2)==q(2*m,3*(m-1))
    assert not S.expand(F5[2]*2+F5[3]).has(k,l)
    print('m',m,'highest test, mixed coefficients',p.coeff_monomial(l**4),p.coeff_monomial(k**2*l**2),flush=True)
