import sympy as s
from math import comb
j,L,m = s.symbols("j L m",integer=True,positive=True)
V0,V1,V2,V3,a,c,d,h = s.symbols("V0 V1 V2 V3 a c d h",real=True)
I=s.I
R=s.cancel
def eq(x,y):
    assert R(x-y)==0, s.factor(x-y)
# Direct inversion with analytic monomial w^(j+k-t)*bar(w)^t for the imaginary part
V=[V0,V1,V2,V3]
for first in (0,1):
    A=[{0:s.Integer(1)}]
    p=[1]
    for k in range(1,6):
        raw={}
        for u in range(k-1):
            l=k-2-u
            for t,b in A[u].items():
                for v in range(l+1):
                    i=t+v+1
                    val=V[l]*comb(l,v)*(1+(-I)**(l-v)*I**v)/2**l
                    raw[i]=raw.get(i,0)-val*b/(4*i*(j+k-i))
        raw={t:R(b) for t,b in raw.items()}
        tr= -first*j*(a if k==3 else c+a*p[2] if k==5 else 0)
        imag=R(tr-s.im(sum(raw.values())))
        # symmetry at (s,t)->(t,s) determines real part from imaginary trace
        if k==4:
            eq(imag,0)
        else:
            raw[0]=imag*({1:-1,2:0,3:1}[k%4]+I)
        A.append(raw)
        p.append(s.factor(sum((j+k-2*t)*s.re(b) for t,b in raw.items())/j))
    eq(p[1],0)
    eq(p[2],-V0/(2*(j+1)))
    eq(p[3],-V1/(4*(j+1))-first*a*(j+3))
    eq(p[5],(V0*V1-(j+2)*V3)/(8*(j+1)*(j+3))+first*(V0*a*(j-3)/(2*(j+1))+c*(j+5)))
    # Normal ordered symbols of (d_s^2+V)^m obtained recursively. Coefficients through deficit five.
    x=s.Symbol('x')
    pot=V0+V1*x+V2*x**2+V3*x**3
    vpot=[s.Integer(1)]
    k0=s.Symbol('k0',integer=True,nonnegative=True)
    for loss in range(1,6):
        b=2*s.diff(vpot[loss-1],x)
        if loss>=2: b+=s.diff(vpot[loss-2],x,2)+pot*vpot[loss-2]
        vpot.append(s.expand(s.summation(b.subs(m,k0),(k0,0,m-1))))
    N=j+L+4
    D=[s.factor(y.subs({m:N/2,x:0})/s.ff(N,i)) for i,y in enumerate(vpot)]
    eq(D[1],0)
    eq(D[2],V0/(2*(N-1)))
    eq(D[3],V1/(4*(N-1)))
    eq(D[5],((N-2)*V3+V0*V1)/(8*(N-3)*(N-1)))
    e=s.Symbol("e")
    H=[a,0,c,d,e,h]
    value=sum(H[i]*p[k]*D[5-i-k] for i in range(6) for k in range(6-i))
    U=(j+3)*(j+L+1)
    expected=(h+2*first*a*c)*U*(U-2*L)-((L+2)*(V1*c+2*V0*(d+4*first*a*a))/4+L*a*V3/8)*U+L*(L-2)*a*(V3+V0*V1)/8
    diff=U*(U-2*L)*value-expected
    eq(diff.subs(L,4) if first else diff,0)
    print('CP7, normalized operator, CP8 to CP9 verified:', 'L=4' if first else 'L>=8')

