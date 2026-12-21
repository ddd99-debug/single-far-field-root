"""Independent harmonic checks, integer Fourier frequencies for the static trace."""
from fractions import Fraction as F
from math import comb
from functools import lru_cache
import sympy as S
H={3:F(1,2),4:-F(1,48),7:F(119,2880),9:F(127,69120)}
@lru_cache(None)
def traced(j,k,n):
    # Evaluate the monomial t^j x^k using t=y+H, x=y-H at y^n.
    if min(j,k,n)<0 or n<j+k:return 0
    if j+k==0:return int(n==0)
    l=j-int(j>0)
    r=k-int(j==0)
    sign=1 if j else -1
    return traced(l,r,n-1)+sum(sign*val*traced(l,r,n-i) for i,val in H.items())
def response(lam,start,top):
    p={}
    def add(n,k,val):p[n,k]=p.get((n,k),0)+val
    for n in range(start,top+1):
        for k in range(2,n+1,2):
            a=(n-k+2)*(n-k+1)*p.get((n,k-2),0)
            a+=lam*sum((-1)**i*(i+1)*p.get((n-2-i,k-2),0) for i in range(n-k+1))
            add(n,k,-F(a,k*(k-1)))
        val=sum(c*traced(i-k,k,n) for (i,k),c in p.items())
        if n==top:return val
        den=round(((1+1j)**n).real)
        if den:
            lead=-F(val,den)
        else:
            assert val==0
            lead=int(n==start)
        for k in range(0,n+1,2):add(n,k,lead*comb(n,k)*(-1)**(k//2))
X=S.Symbol('X')
for base,top,target in [(2,10,(X**2+X)/405),(6,14,(S.Rational(64,9009)+244*X/45045-4*X**2/1287))]:
    # degree <= (top-base)/2 since each factor of lambda costs at least two degrees
    h=S.interpolate([(-j*j,response(F(1,4)-j*j,base,top)) for j in range(5)],X)
    print(base,top,h)
    assert S.expand(h-target)==0
m,g=S.symbols('m g')
ep=-1/(8*(m-2)*(m-1))
em=-(2*m-3)/(8*(m-3)*(m-2)*(m-1))
e3=m/(8*(m-4)*(m-2)*(m-1))
aa=S.factor(2*(2*(m-2)*ep+4*em-2*(m-4)*e3))
bb=2*m/(3*(m-1))
print('a,b',aa,bb)
print('L5',S.simplify(4*(m-4)/6+6+bb/aa))
assert S.simplify(4*(m-4)/6+6+bb/aa)==S.Rational(16,3)
# J.17: homogeneous parts of adjoint using x^{-2} at x=0
x=S.Symbol('x',positive=True)
dx=lambda f,k:S.diff(f,x,k)
w=x**-2
adj=dx(-4*x*w,2)-dx(-6*w,1)
out=-dx(adj/8,3)+dx(-7*adj/(48*x),2)-dx(-x*dx(w,4)/2,1)-dx(w,4)/6
print('J17',S.simplify(out))
assert S.simplify(x**6*out)==-S.Rational(1235,3)
h=S.Rational(8,3)
r=S.Rational(2,3)
Y=-2*(h+1+r)/(h+1-r)
comm=(-1)**3*dx(-4*x*x**(-h),3)+dx(-6*x**(-h),2)
v=dx(x**(-h),4)
coef=S.simplify((comm*(Y+1)*(h+2)*(h+3)/x**2+dx(2*x*v,1)+r*v)/v)
print('M6',coef)
assert coef==S.Rational(358,27)
print('all exact assertions passed')
