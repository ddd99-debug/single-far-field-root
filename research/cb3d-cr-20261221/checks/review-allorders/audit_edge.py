"""Independent checks in polynomial rings for the submitted verification."""
import sympy as S
from functools import lru_cache
from math import comb
B=S.Symbol('B')
Rat=S.Rational
def jet(name):
    return S.symbols(name+'0:12')
A,L,U,V,Z,W=[jet(name) for name in ('a','d','u','v','z','w')]
diff={c[i]:c[i+1] for c in (A,L,U,V,Z,W) for i in range(len(c)-1)}
def dt(x):
    x=S.sympify(x)
    return S.expand(sum(S.diff(x,a)*diff[a] for a in x.free_symbols if a in diff))
def Y(x):return dt(dt(x))+Rat(1,4)*x
h={3:Rat(1,2),4:-Rat(1,48),5:B/30,6:U[0],7:V[0],8:Z[0],9:W[0]}
def prod(x,z):
    t={}
    for i,v in x.items():
        for j,w in z.items():
            if i+j<=10:t[i+j]=t.get(i+j,0)+v*w
    return t
@lru_cache(None)
def factor(i,j):
    if i:return prod(factor(i-1,j),{1:1,**h})
    if j:return prod(factor(i,j-1),{1:1,**{k:-v for k,v in h.items()}})
    return {0:1}
p={}
for n in range(2,11):
    for j in range(2,n+1,2):
        rhs=(n-j+2)*(n-j+1)*p.get((n,j-2),0)
        for k in range(n-j+1):
            x=p.get((n-2-k,j-2),0)
            rhs+=(-1)**k*(k+1)*Y(x)+(B*x if k==0 else 0)
        p[n,j]=S.expand(-S.sympify(rhs)/(j*(j-1)))
    t=S.expand(sum(v*factor(i-j,j).get(n,0) for (i,j),v in p.items()))
    hval=sum(comb(n,j)*(-1)**(j//2) for j in range(0,n+1,2))
    if n in [2,6]:
        assert not t
    if n==10:break
    f=-t/hval if hval else {2:A[0],6:L[0]}[n]
    for j in range(0,n+1,2):p[n,j]=S.expand(p.get((n,j),0)+f*comb(n,j)*(-1)**(j//2))
assert p[4,0].subs(A[0],Rat(1,2)).subs(A[2],0)==S.expand(Rat(1,4)-(B+Rat(1,4))/24)
assert p[3,0]==0 and p[5,0].subs({A[0]:Rat(1,2),A[2]:0})==0
K=V[0]-2*U[0]
expected=(A[0]*(-Rat(143,51840)+2881*B/15120-407*B**2/14175+2*B**3/567)
  +A[2]*(Rat(1,48)-158*B/945+4*B**2/567)+A[4]*(Rat(1,405)+2*B/567)
  +A[0]*(4*W[0]+U[0]/18-(1+4*B)*V[0]/9)
  +(2*A[0]*dt(dt(K))+4*A[1]*dt(K)-4*A[2]*K)/9-128*B*L[0]/105)
print('T4 difference',S.expand(t-expected))
assert S.expand(t-expected)==0
# Convert the seam polynomial into a radial log jet
y=S.Symbol('y')
H=sum(h[i]*y**i for i in [3,4,5])
u=2*y+2*H+2*y**2+2*H**2
def cut(q):return S.expand(q).as_poly(y).rem(S.Poly(y**6,y,domain='EX')).as_expr()
rlog=sum((-1)**(i+1)*cut(u**i)*Rat(1,2*i) for i in range(1,6))
v=cut((y-H)*sum(S.binomial(-Rat(1,2),i)*cut(u**i) for i in range(5)))
vlog=cut(v+v**2+Rat(11,6)*v**3+Rat(95,24)*v**4+(B/15+Rat(1189,120))*v**5)
print('T9 log difference', S.expand(rlog-vlog))
assert S.expand(rlog-vlog)==0
m,b,Yv=S.symbols('m b Yv')
fac=S.factor(m*(1/(120*b**2)-(1+Yv/b**2)/(8*b**2*(m+1)*(m+3))+(3*Yv/b**4)/(24*(m+1)*(m+3))))
assert S.simplify(fac-m*(m-2)*(m+6)/(120*b**2*(m+1)*(m+3)))==0
print('T3 coefficient apart from sign',fac)
print('OK')
