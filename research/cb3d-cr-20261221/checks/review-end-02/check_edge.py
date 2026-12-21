"""Independent formal Taylor algebra in dimensionless transverse coordinates."""
import sympy as s
from math import comb
R=s.Rational
b,y=s.symbols('B y')
A=s.symbols('A0:12')
d=s.symbols('d0:12')
H={k:s.symbols('h%d_0:10'%k) for k in range(6,10)}
families=[A,d,*H.values()]
D={x:z for f in families for x,z in zip(f,f[1:])}
def diff(p):
    return s.expand(sum(p.diff(v)*D[v] for v in p.free_symbols if v in D))
def radial_graph():
    return {3:R(1,2),4:-R(1,48),5:b/30,**{k:H[k][0] for k in H}}
def prod(a,f,n):
    out={}
    for i,x in a.items():
        for j,z in f.items():
            if i+j<=n: out[i+j]=out.get(i+j,0)+x*z
    return out
def at_face(j,l,n,h):
    out={0:s.S.One}
    for i in range(l):
        out=prod(out,{1:s.S.One,**{k:(-v if i<j else v) for k,v in h.items()}},n)
    return out.get(n,0)
def rec(h,nmax,centers,constant=False):
    w={}; T={}
    for n in range(2,nmax+1):
        w[n,0]=s.S.Zero
        for j in range(2,n+1,2):
            a=(n-j+2)*(n-j+1)*w[n,j-2]
            for k in range(n-j+1):
                p=w.get((n-2-k,j-2),s.S.Zero)
                a+=(-1)**k*(k+1)*(diff(diff(p))+p/4)+(b*p if k==0 else 0)
            w[n,j]=s.expand(-a/(j*(j-1)))
        p=sum(v*at_face(j,l,n,h) for (l,j),v in w.items())
        factors=[(-1)**(j//2)*comb(n,j) for j in range(0,n+1,2)]
        t=sum(factors)
        c=centers.get(n,s.S.Zero) if constant or not t else -p/t
        for j,v in enumerate(factors):w[n,2*j]=s.expand(w[n,2*j]+v*c)
        T[n]=s.expand(p+c*t)
    return T
h=radial_graph()
trial=rec(h,6,{2:R(1,2),4:R(1,4)-(b+R(1,4))/24},True)
print("comparison trace through 6",trial)
assert not any(trial.values())
t=rec(h,10,{2:A[0],6:d[0]})
assert not any(t[k] for k in range(2,10))
K=H[7][0]-2*H[6][0]
expect=(A[0]*(-R(143,51840)+R(2881,15120)*b-R(407,14175)*b**2+R(2,567)*b**3)
 +A[2]*(R(1,48)-R(158,945)*b+R(4,567)*b**2)+A[4]*(R(1,405)+R(2,567)*b)
 +A[0]*(4*H[9][0]+H[6][0]/18-(1+4*b)*H[7][0]/9)
 +(2*A[0]*diff(diff(K))+4*A[1]*diff(K)-4*A[2]*K)/9-R(128,105)*b*d[0])
print("T4 discrepancy",s.expand(t[10]-expect))
assert s.expand(t[10]-expect)==0
f=sum(h[k]*y**k for k in range(3,6))
w=2*y+2*f+2*y**2+2*f**2
def clip(v):return s.expand(v).as_poly(y).rem(s.Poly(y**6,y)).as_expr()
u=s.S.One; log=inv=s.S.Zero
for i in range(6):
    if i: log+=u*(-1)**(i+1)*R(1,2*i)
    inv+=s.binomial(-R(1,2),i)*u
    u=clip(u*w)
v=clip((y-f)*inv)
u=v
for coeff in (1,1,R(11,6),R(95,24),b/15+R(1189,120)):
    log=clip(log-coeff*u)
    u=clip(u*v)
print("radial P5 residual",log)
assert not log
m=s.symbols('m')
X=s.symbols('X')
r=m*(b/120-(b+X)/(8*(m+1)*(m+3))+3*X/(24*(m+1)*(m+3)))
print("scaled T3 multiplier/sin",s.factor(r))
