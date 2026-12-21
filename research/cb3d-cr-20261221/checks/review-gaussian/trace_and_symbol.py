import sympy as S
from math import comb
B=S.Symbol('B')
A,L,d,e,f,h=[S.symbols(k+'0:11') for k in ('A','L','H6_','H7_','H8_','H9_')]
diff={v:w for row in (A,L,d,e,f,h) for v,w in zip(row,row[1:])}
def deriv(t):
    t=S.sympify(t)
    return sum(t.diff(x)*diff[x] for x in t.free_symbols if x in diff)
def ang(t): return S.expand(deriv(deriv(t))+t/4)
def multi(poly,q):
    r={}
    for j,u in poly.items():
        for k,v in q.items():
            if j+k<=10:r[j+k]=r.get(j+k,0)+u*v
    return r
H={3:S.Rational(1,2),4:-S.Rational(1,48),5:B/30,6:d[0],7:e[0],8:f[0],9:h[0]}
def mono(m,j):
    r={0:1}
    for i in range(m): r=multi(r,{1:1,**{k:(-1 if i<j else 1)*v for k,v in H.items()}})
    return r
P={}
for m in range(2,11):
    for j in range(2,m+1,2):
        t=(m-j+2)*(m-j+1)*P.get((m,j-2),S.Integer(0))
        for k in range(m-j+1):
            prev=P.get((m-k-2,j-2),S.Integer(0))
            t+=(-1)**k*(k+1)*ang(prev)+(B*prev if not k else 0)
        P[m,j]=S.expand(-t/S.Integer(j*(j-1)))
    T=S.expand(sum(v*mono(n,j).get(m,0) for (n,j),v in P.items()))
    div=sum(comb(m,j)*(-1)**(j//2) for j in range(0,m+1,2))
    if m==10:break
    if not div: assert T==0
    c=-T/div if div else (A[0] if m==2 else L[0])
    for j in range(0,m+1,2): P[m,j]=S.expand(P.get((m,j),0)+c*comb(m,j)*(-1)**(j//2))
Q=S.Rational
K=[e[i]-2*d[i] for i in range(3)]
ref=A[0]*(-Q(143,51840)+2881*B/15120-407*B**2/14175+2*B**3/567)+A[2]*(Q(1,48)-158*B/945+4*B**2/567)+A[4]*(Q(1,405)+2*B/567)+A[0]*(4*h[0]+d[0]/18-(1+4*B)*e[0]/9)+(2*A[0]*K[2]+4*A[1]*K[1]-4*A[2]*K[0])/9-128*B*L[0]/105
print("T4 residual:",S.expand(T-ref))
assert S.expand(T-ref)==0
z,C,H,p=S.symbols('z C H p')
M=1/(2*C-1); M2=-1/(2*C+1); m=(M-M2)/(12*(z+1))
assert S.cancel(-m/M2-(1+M)/(6*(z+1)))==0
V=(H+6*p)/(z+4)
R=-(z+4)*H/6+(z+4)*(z-14)*V/6+3*H
assert S.cancel(R-(z-14)*p)==0
print("LG2 two rational identities: passed")


