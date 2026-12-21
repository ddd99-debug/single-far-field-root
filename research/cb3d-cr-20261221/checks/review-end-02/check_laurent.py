"""Exact transverse monomials in P+iQ and P-iQ. X,Y stand for theta second derivatives."""
import sympy as s
from math import comb
I=s.I
X,Y=s.symbols("X Y",real=True)
t=s.symbols("t",real=True)
h=t**2/2-t**3/48
def coeff(a,b,n):
    if n<0 or n==1:return 0
    if n==0:return 1
    if n>5:raise ValueError(n)
    if n<=3:return I*(a-b)*h.coeff(t,n)
    return ((a+b-(a-b)**2)*s.expand(h*h).coeff(t,n))/2
def trace(w,n):
    return s.expand(sum(c*coeff(a,b,n-a-b) for (a,b),c in w.items()))
def basis(a,k):
    w={(a,0):s.sign(a)/(2*I),(0,a):-s.sign(a)/(2*I)}
    lam=s.Rational(1,4)+k
    for n in range(a+1,a+6):
        if n==a+4 and a < -6:continue # not used in odd fifth-order product
        out={}
        for (u,v),c in w.items():
            j=n-u-v-2
            if j<0:continue
            for i in range(j+1):
                p=u+1+i;q=v+1+j-i
                m=comb(j,i)*((1-I)/2)**i*((1+I)/2)**(j-i)
                assert p*q!=0
                out[p,q]=out.get((p,q),0)-c*lam*(-1)**j*(j+1)*m/(2*p*q)
        for pair,val in out.items():w[pair]=s.expand(w.get(pair,0)+val)
        r=trace(w,n)
        rev=trace({(v,u):c*I**(u-v) for (u,v),c in w.items()},n)
        if n%2==0:
            assert s.expand(rev-I**n*r)==0,(a,n,r,rev)
            corr=-r/2
        else:
            corr=-(r+rev/I**n)/2
        w[n,0]=s.expand(w.get((n,0),0)+corr)
        w[0,n]=s.expand(w.get((0,n),0)-r-corr)
        assert trace(w,n)==0
    d={}
    for (u,v),c in w.items():
        d[u-1,v]=d.get((u-1,v),0)+I*u*c
        d[u,v-1]=d.get((u,v-1),0)-I*v*c
    return [trace(d,a-1+i) for i in range(6)]
u=basis(2,X)
def densities(m):
    v=basis(-m,Y)
    g=s.expand(1+(h+t*h.diff(t))**2)
    return [s.expand(sum(u[i]*v[j]*g.coeff(t,n-i-j) for i in range(n+1) for j in range(n+1-i))) for n in (2,3,5)]
for m in (6,8,10,12,14,16,18,20,22,24):
    p,q,z=densities(m)
    assert not (q+2*p).expand().has(X,Y)
    a=z.coeff(Y,2)
    b=z.coeff(X,1).coeff(Y,1)
    assert a==-s.Rational(m,(m-3)*(m-1)) and b==s.Rational(2*m,3*(m-1))
    print("m",m,"highest terms",a,b,"identity",4*s.Rational(m-4,6)+6+b/a)
    if m==6:
        print("relative 5 density",z)
        for n in [1,3]:
            l,r=[z.subs({X:-1,Y:-j*j})-z.subs({X:0,Y:-n*n}) for j in [n-1,n+1]]
            print("n",n,"pair",l,r,"weighted",l+s.Rational(3*n+1,3*n-1)*r)
            if n==1: assert l+2*r==0
            else: assert l==s.Rational(14,15) and r==-s.Rational(472,15) and l+5*r/4==-s.Rational(192,5)
