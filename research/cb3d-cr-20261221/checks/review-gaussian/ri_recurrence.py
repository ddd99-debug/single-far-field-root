import sympy as s
from math import factorial
D,x=s.symbols("D x")
I=s.I
def add(*args):
    r={}
    for a in args:
        for i,v in a.items(): r[i]=r.get(i,0)+v
    return {i:s.expand(v) for i,v in r.items() if s.expand(v)!=0}
def mul(a,b):
    return add(*[{i+j:u*v} for i,u in a.items() for j,v in b.items()])
g={1:-(1+I)/2,-1:(I-1)/2}
h={2:-s.Rational(1,2),3:-s.Rational(1,48),4:-D/30}
def at0(a,j=0):return s.expand(sum(v*(I*n)**j for n,v in a.items()))
for m in [2,6]:
 P=[{m:1/(2*m*I),-m:-1/(2*m*I)},{}]
 for k in range(2,m+3):
    if k==m+1:
        P.append({}) # shift one before last cannot enter the final equation
        continue
    F=mul({0:-2*(D+x)},P[k-2])
    gp={0:1}
    for j in range(1,k-1):
        gp=mul(gp,g)
        F=add(F,mul({0:-2*x*(-1)**j*(j+1)},mul(gp,P[k-2-j])))
    T=0
    for l,pl in enumerate(P):
        hp={0:1}
        for j in range(1,1+(k-l)//2):
            hp=mul(hp,h)
            T-=hp.get(k-l,0)*at0(pl,j)/factorial(j)
    T=s.expand(T)
    if k==m+2:
        a=0
        for n,v in F.items():
            def integ(k):return 3*s.pi/2 if k==0 else (I**(3*k)-1)/(I*k)
            a+=v*(integ(n+2)-integ(n-2))/(2*I)
        A=s.expand((a-4*T)/(3*s.pi))
        print("m",m,"log field",A,"normal",2*A)
        if m==6:
            print("F8 x3", {n:v.coeff(x,3) for n,v in F.items() if v.coeff(x,3)!=0}, "T8 x3", T.coeff(x,3))
            assert A.coeff(x,3)==-s.Rational(1,96) and A.coeff(x,4)==0
        else:
            expected=(-2/(3*s.pi)*4*(D/30+D*s.Rational(1,2))-(D+x)**2/4-3*x/2)
            print("p=-2 actual - expected in scaled lengths", s.simplify(2*A-expected))
        break
    l=abs(k-m)
    assert l not in F and -l not in F
    V={n:v/(l*l-n*n) for n,v in F.items()}
    rem=T-at0(V)
    if l==2:
        assert s.expand(rem)==0,rem
    elif not l: V[0]=rem
    else:
        t=s.tan(3*s.pi*l/4)
        V=add(V,{l:rem*(1-I*t)/2,-l:rem*(1+I*t)/2})
    P.append(V)
    if m==6 and k in (4,6): print("lower table",k,{n:v.coeff(x,k//2-1) for n,v in V.items() if v.coeff(x,k//2-1)!=0})
    if m==6 and k<=6: print(k,"x^(k//2) ", {n:v.coeff(x,k//2) for n,v in V.items() if v.coeff(x,k//2)!=0})






