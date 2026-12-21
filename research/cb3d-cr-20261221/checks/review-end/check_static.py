import sympy as s
from functools import cache
X=s.Symbol("X")
R=s.Rational
H={3:R(1,2),4:-R(1,48),7:R(119,2880),9:R(127,69120)}
@cache
def trace_power(i,j,d):
    if d<0:return s.S.Zero
    if i+j==0:return s.S.One if d==0 else s.S.Zero
    a,b=(i-1,j) if i else (i,j-1)
    return trace_power(a,b,d-1)+ (1 if i else -1)*sum(h*trace_power(a,b,d-k) for k,h in H.items())
def test(base,end):
    data={}
    for n in range(base,end+1):
        for j in range(2,n+1,2):
            f=(n-j+2)*(n-j+1)*data.get((n,j-2),0)
            f+=(X+R(1,4))*sum((-1)**k*(k+1)*data.get((n-2-k,j-2),0) for k in range(n-j+1))
            data[n,j]=s.expand(-f/(j*(j-1)))
        e=s.expand(sum(x*trace_power(a-j,j,n) for (a,j),x in data.items()))
        if n%4==2: print(base,n,e)
        if n==end:return e
        d=s.re((1+s.I)**n)
        if not d: assert e==0
        c=-e/d if d else s.Integer(n==base)
        for j in range(0,n+1,2):data[n,j]=s.expand(data.get((n,j),0)+c*s.binomial(n,j)*(-1)**(j//2))
assert test(2,10)==(X**2+X).expand()/405
assert test(6,14)==R(64,9009)+R(244,45045)*X-R(4,1287)*X**2
h=R(8,3)
print('period',s.simplify((4*h+2)*R(17,9)-2*(h+3)+R(2,3)))
m=s.symbols('m',positive=True,integer=True)
ep=-1/(8*(m-2)*(m-1))
em=-(2*m-3)/(8*(m-3)*(m-2)*(m-1))
e3=m/(8*(m-4)*(m-2)*(m-1))
a=s.factor(2*(2*(m-2)*ep+4*em-2*(m-4)*e3))
b=R(2,3)*m/(2*(m-1))+(-R(1,3))*(-m/(m-1))
print('L4',a,b,s.factor(4*(m-4)/6+6+b/a))
