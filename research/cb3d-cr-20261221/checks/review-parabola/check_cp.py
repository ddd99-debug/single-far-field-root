"""Independent exact checks of the formulas in CP3-CP5, using SymPy."""
import sympy as sp
from sympy import I, re, im, binomial, cancel, expand, factorial, prod, simplify, symbols, factor
j,L,N,A,B,a,c,d,h,V0,V1,V2,V3,alpha,mu=symbols(
    'j L N A B a c d h V0 V1 V2 V3 alpha mu',real=True)
def verify(label, difference):
    result=cancel(expand(difference))
    assert result==0, (label,result)
    print(label, 'OK')

C=(-1+I)*alpha
T=(1-I)/2
K=B*d+A*(d-2*alpha-sp.Rational(1,2))
verify('CP3 pure quadratic',2*((B+A)*3*I*d+A*(3*T**2-6*T*C))-6*I*K)
verify('CP4 trace',-6*K/(4*(j+3))+6*K/(12*(j+1))+j*mu-j*(mu-K/((j+1)*(j+3))))

# Explicit normalized operator multipliers from ordered words.
r,m=symbols('r m',integer=True,positive=True)
def one_insertion(l,m=m):
    return factor(sp.summation(prod(2*r-i for i in range(l)),(r,0,m-1)))
den=lambda k:prod(N-i for i in range(k))
D2=V0/(2*(N-1))
D3=V1/(4*(N-1))
D5=((N-2)*V3+V0*V1)/(8*(N-3)*(N-1))
verify('D2',V0*one_insertion(0).subs(m,N/2)/den(2)-D2)
verify('D3',V1*one_insertion(1).subs(m,N/2)/den(3)-D3)
verify('D5',(V3*one_insertion(3)+V0*V1*m*one_insertion(1).subs(m,m-1)).subs(m,N/2)/den(5)-D5)

# Build the potential directly as a polynomial, then invert each monomial.
u,v=symbols('u v',real=True)  # formal variables for w and its conjugate
Vs=[V0,V1,V2,V3]
pot=sp.Poly(sum(V*((u+v)/2)**l+V*((u-v)/(2*I))**l for l,V in enumerate(Vs)),u,v)
for delta in (0,1):
    coeff={(0,0):sp.S.One}
    p={}
    for k in range(1,6):
        for b in range(1,k):
            rhs=sum(val*coeff.get((k-l-m-2,b-m-1),0) for (l,m),val in pot.terms())
            coeff[k,b]=cancel(-rhs/(4*b*(j+k-b)))
        target=0
        if k==3: target=-delta*j*a
        if k==5: target=-delta*j*(c+a*p[2])
        y=cancel(sum(im(coeff[k,b]) for b in range(1,k))-target)
        if k==4:
            assert y==0
            coeff[k,0]=symbols('free',real=True)
        else:
            coeff[k,0]=y*({1:1,2:0,3:-1,5:1}[k]-I)
        p[k]=factor(sum((j+k-2*b)*re(coeff[k,b]) for b in range(k))/j)
    print('delta =',delta)
    verify('p1',p[1])
    verify('p2',p[2]+V0/(2*(j+1)))
    verify('p3',p[3]+V1/(4*(j+1))+delta*a*(j+3))
    verify('p5',p[5]-(V0*V1-(j+2)*V3)/(8*(j+1)*(j+3))-delta*(V0*a*(j-3)/(2*(j+1))+c*(j+5)))
    cp8=a*(p[5]+D2*p[3]+D3*p[2]+D5)+c*(p[3]+D3)+d*(p[2]+D2)+h
    D=(j+3)*(j+L+1)
    verify('denominator',D-2*L-(j+1)*(j+L+3))
    mult=D*(D-2*L)
    cp9=(h+2*delta*a*c)*mult-((L+2)*(V1*c+2*V0*(d+4*delta*a**2))/4+L*a*V3/8)*D+L*(L-2)*a*(V3+V0*V1)/8
    diff=mult*cp8.subs(N,j+L+4)-cp9
    verify('CP9 at L=4' if delta else 'CP9 symbolic L>=8',diff.subs(L,4) if delta else diff)
verify('CP9 potential',-4*A+2*(B+A)*(B-A)-2*(B**2-A**2-2*A))
verify('CP5 integer square',(j+3)*(j+L+1)+(L/2-1)**2-(j+L/2+2)**2)
