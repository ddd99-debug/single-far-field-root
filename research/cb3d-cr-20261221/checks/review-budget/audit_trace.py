"""Independent face substitution and center recurrence with exact coefficients."""
from math import comb
from functools import lru_cache
import sympy as S
F=S.Rational
B,X,i,m=S.symbols('B X i m')
def calc(N,H,main,L,incoming,comparison=False):
    # Each radial block is a map Fourier label -> coefficients indexed by the x-power.
    # L maps the input label to the value of d_theta^2+1/4.
    @lru_cache(None)
    def monomial(t,x):
        if not (t or x): return {(0,0):1}
        prev=monomial(t-1,x) if t else monomial(0,x-1)
        cc={}
        for (r,l),v in prev.items():
            for (k,p),a in [((1,0),1), *H.items()]:
                if r+k>N:continue
                key=(r+k,l+p)
                cc[key]=cc.get(key,0)+v*a*(1 if t or k==1 else -1)
        return cc
    D={}; Tr={}
    for n in range(2,N+1):
        labels={j for (r,j,k) in D if r<=n-2}|{0}
        for l in labels:
            for k in range(2,n+1,2):
                rhs=(n-k+2)*(n-k+1)*D.get((n,l,k-2),0)
                rhs+=sum(((-1)**j*(j+1)*L(l)+(main if j==0 else 0))*D.get((n-2-j,l,k-2),0) for j in range(n-k+1))
                D[n,l,k]=S.expand(-rhs*F(1,k*(k-1)))
        A={}
        for (r,l,k),z in D.items():
            if z==0:continue
            for (d,p),w in monomial(r-k,k).items():
                if d==n and w!=0:A[l+p]=A.get(l+p,0)+w*z
        trace=2**(n//2)*[1,1,0,-1,-1,-1,0,1][n%8]
        for l in set(A)|{0}:
            v=S.expand(A.get(l,0))
            t=incoming.get(n,0) if l==0 else 0
            if trace and not comparison: t=-v/trace
            Tr[n,l]=S.expand(v+trace*t)
            if t!=0:
                for k in range(0,n+1,2):
                    D[n,l,k]=S.expand(D.get((n,l,k),0)+(-1)**(k//2)*comb(n,k)*t)
    return Tr
H={(3,0):F(1,2),(4,0):-F(1,48),(5,0):B/30}
r=calc(6,H,B,lambda l:F(1,4),{2:F(1,2),4:F(1,4)-(B+F(1,4))/24},True)
assert all(v==0 for v in r.values()),r
print("T2 comparison traces 2 to 6 vanish",flush=True)
k,d=S.symbols('k d')
HH={**H,**{(r,1):S.Symbol('H'+str(r)) for r in range(6,10)}}
r=calc(10,HH,B,lambda l:F(1,4)-(k+l*d)**2,{2:1,6:S.Symbol('L')})
assert r[6,0]==0
A=-F(143,51840)+F(2881,15120)*B-F(407,14175)*B**2+F(2,567)*B**3
A-=k**2*(F(1,48)-F(158,945)*B+F(4,567)*B**2)
A+=k**4*(F(1,405)+F(2,567)*B)
A-=F(128,105)*B*S.Symbol('L')
h6,h7,h8,h9=[HH[r,1] for r in range(6,10)]
A1=4*h9+h6/18-(1+4*B)*h7/9+(-2*d**2-4*k*d+4*k**2)*(h7-2*h6)/9
assert S.expand(r[10,0]-A)==S.expand(r[10,1]-A1)==0, r
print("T4 identity in B=b^2, k,d (two independent Fourier frequencies) including H6:H9 and center L, zero residual",flush=True)
u=S.symbols('u')
Y=u+u**3/2-u**4/48+B*u**5/30
w=2*Y+2*u**2
logR=S.series(S.log(1+w)/2,u,0,6).removeO()
v=S.series((2*u-Y)*(1+w)**(-F(1,2)),u,0,6).removeO()
P=v+v**2+F(11,6)*v**3+F(95,24)*v**4+(B/15+F(1189,120))*v**5
assert S.series(P-logR,u,0,6).removeO().expand()==0
print('T9 log radius through degree five, zero residual',flush=True)
H={(3,0):F(1,2),(4,0):-F(1,48),(7,0):F(119,2880),(9,0):F(127,69120)}
for b,n,expect in [(2,10,(X+X**2)/405),(6,14,F(64,9009)+F(244,45045)*X-F(4,1287)*X**2)]:
    r=calc(n,H,0,lambda l:X+F(1,4),{b:1})
    assert all(v==0 for (j,l),v in r.items() if j<n)
    assert S.expand(r[n,0]-expect)==0
    print('center',b,'trace',n, r[n,0],flush=True)
