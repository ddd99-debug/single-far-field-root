"""Independent polar-mode inversion with the radial/angular eigenvalues. Fractions checked via sympy."""
import sympy as S
from functools import lru_cache
I=S.I;Q=S.Rational
T,X,Z=S.symbols('T X Z')
# Frequency r is a coefficient of exp(i*r*phi).
def add(A,f,v): A[f]=A.get(f,0)+v
@lru_cache(None)
def binomial_term(n,r,k):
    # coefficient of (Qcoord/Pcoord)^k in homogeneous degree n and angular frequency r
    return I**k*sum((-1)**(k-j)*S.binomial((n+r)//2,j)*S.binomial((n-r)//2,k-j) for j in range(k+1))
def eval_arm(A,n,h,der):
    return S.expand(sum(v*sum((k+1 if der else 1)*binomial_term(n,r,k+der)*h**k for k in range(3)) for r,v in A.items()))
def flux(m,D,sym):
    H=Q(1,2)*T**2-Q(1,48)*T**3
    a=2 if m==2 else -m
    A=[{m:1/(2*I),-m:-1/(2*I)}]
    for j in range(1,6):
        n=a+j
        rhs={}
        for r in range(j-1):
            for l,b in A[j-2-r].items():
                for i in range(r+1):
                    add(rhs,l+2*i-r,-2*(D+Q(1,4))*(-1)**r*(r+1)*S.binomial(r,i)*((1-I)/2)**i*((1+I)/2)**(r-i)*b)
        B={l:S.expand(b/(n*n-l*l)) for l,b in rhs.items() if S.expand(b)!=0}
        A.append(B)
        val=sum(eval_arm(A[r],a+r,H,False).coeff(T,j-r) for r in range(j+1)).expand()
        parity=(-1)**(m//2+1)
        if n%2:
            # cosine + parity * sin(n*pi/2) * sine
            k=parity*I**(n-1)
            add(B,n,-val*(1-I*k)/2)
            add(B,-n,-val*(1+I*k)/2)
        elif I**n==parity:
            add(B,n,-val/2);add(B,-n,-val/2)
        elif j==4:
            if m in (2,6):assert val==0
            # The relative fourth term is irrelevant to the fifth even if logarithmic.
            if m>=8:A[j]={}
        else:assert val==0
    return S.expand(sum(T**j*eval_arm(C,a+j,H,True) for j,C in enumerate(A)))
def density(m,D,E):
    return S.expand((1+(Q(3,2)*T**2-Q(1,12)*T**3)**2)*flux(2,D,True)*flux(m,E,False))
e=density(6,X,Z).coeff(T,5)
d=[(e.subs({X:-1,Z:-k*k})-e.subs({X:0,Z:-9})).expand() for k in [2,4]]
print('J.15',d,'period/ell(1)',d[0]+Q(5,4)*d[1]);assert d==[Q(14,15),-Q(472,15)]
for m in [6,8,10,12,14,16,18,20,22,24]:
    p=density(m,X,Z)
    a=p.coeff(T,5).coeff(Z,2)
    b=p.coeff(T,5).coeff(X,1).coeff(Z,1)
    k=S.expand(p.coeff(T,3)+2*p.coeff(T,2))
    print('m,a,b, residual orders 3+2x2',m,a,b,k)
    assert a==-Q(m,(m-3)*(m-1)) and b==Q(2*m,3*(m-1)) and not k.has(X,Z)
