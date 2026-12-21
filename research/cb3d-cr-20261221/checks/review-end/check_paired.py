from sympy import I, Integer, Rational as R, binomial, expand, symbols, Poly, pi, cos, sin
from functools import cache
A,B=symbols('A B') # angular Y acting on field and test
@cache
def wall(i,j,d):
    # direct binomial on Q=P(P^2/2-P^3/48)
    if d<0:return Integer(0)
    out=0
    for l in range(d//2+1):
        r=d-2*l
        if r>l:continue
        out+=sum(binomial(i,k)*binomial(j,l-k)*I**k*(-I)**(l-k) for k in range(l+1))*binomial(l,r)*R(1,2)**(l-r)*R(-1,48)**r
    return expand(out)
def shift(h,i,j,v):h[i,j]=h.get((i,j),0)+v
@cache
def deriv(base):
    # vector of coefficients in powers of P along a graph
    T=A if base==2 else B
    V=[{(base,0):(-I if base>0 else I)/2,(0,base):(I if base>0 else -I)/2}]
    for r in range(1,6):
        n=base+r; h={}
        for l in range(r-1):
            d=r-2-l
            for (i,j),v in V[l].items():
                for k in range(d+1):
                    a=i+k+1; b=j+d-k+1
                    assert a*b!=0
                    shift(h,a,b,expand(-2*T*(-1)**d*(d+1)*v*binomial(d,k)*((1-I)/2)**k*((1+I)/2)**(d-k)/(4*a*b)))
        V.append(h)
        e=expand(sum(v*wall(i,j,r-l) for l,L in enumerate(V) for (i,j),v in L.items()))
        parity=1 if base==2 else (-1)**(abs(base)//2+1)
        # add real cosine and sine terms by solving both straight-axis traces
        c=-e
        if n%2: s=parity*c/sin(n*pi/2)
        else:
            assert expand((cos(n*pi/2)-parity)*c)==0
            s=0
        shift(h,n,0,(c-I*s)/2);shift(h,0,n,(c+I*s)/2)
    return tuple(expand(sum(I*v*(i*wall(i-1,j,r-l)-j*wall(i,j-1,r-l)) for l,L in enumerate(V[:r+1]) for (i,j),v in L.items())) for r in range(6))
def prod(m,n):
    return expand(sum(x*y*z for i,x in enumerate(deriv(2)) for j,y in enumerate(deriv(-m)) for k,z in [(0,1),(4,R(9,4)),(5,-R(1,4))] if (i+j+k==n)))
f=prod(6,5)
def evalpair(j,l):return expand(f.subs({A:R(1,4)-j**2,B:R(1,4)-l**2}))
for k in [1,3]:
    a,b=[evalpair(1,l)-evalpair(0,k) for l in [k-1,k+1]]
    print("J6",k,a,b,"ratio-weighted",a+b*(3*k+1)/(3*k-1))
print("regular factors",deriv(2))
for m in range(6,34,2):
    p=prod(m,5)
    assert expand(prod(m,3)+2*prod(m,2)).is_number
    q=Poly(p,A,B)
    a=q.coeff_monomial(B**2); b=q.coeff_monomial(A*B)
    print("order",m,"highest",a,b,"sum",4*R(m-4,6)+6+b/a)
    assert a==-R(m,(m-3)*(m-1)) and b==R(2*m,3*(m-1))
