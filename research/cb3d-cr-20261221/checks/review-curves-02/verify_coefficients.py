"""Independent real coefficient check on t/b,x/b with y=u/(sqrt(2)*b)."""
import sympy as s
from math import comb
B,y,x=s.symbols('B y x')
A,L,H6,H7,H8,H9=[s.Function(name)(x) for name in 'A L H6 H7 H8 H9'.split()]
Q=s.Rational
def polytrace(N,graph,C,angular,mu,verify=None):
    # (y+H)^(n-j)*(y-H)^j, via coefficient of (H/y)^k
    h={i-1:v for i,v in graph.items()}
    pw=[{0:1}]
    for k in range(1,N//2+1):
        pw.append({r:sum(v*pw[-1].get(r-i,0) for i,v in h.items()) for r in range(2*k,N+1)})
    rhs=[s.S.Zero for i in range(N+1)];P={};obs={};centers={}
    for n in range(2,N+1):
        for j in range(2,n+1,2):
            base=(n-j+2)*(n-j+1)*P.get((n,j-2),0)
            tail=sum((-1)**l*(l+1)*P.get((n-2-l,j-2),0) for l in range(n-j+1))
            P[n,j]=s.expand(-(base+angular(tail)+mu*P.get((n-2,j-2),0))*Q(1,j*(j-1)))
        a=rhs[n]+sum(P[n,j] for j in range(2,n+1,2))
        den=s.re((1+s.I)**n)
        if den==0:obs[n]=s.expand(a)
        cn=C.get(n,0) if den==0 else -a/den
        if verify is not None:cn=verify.get(n,s.S.Zero)
        centers[n]=s.expand(cn)
        for j in range(0,n+1,2):
            P[n,j]=s.expand(P.get((n,j),0)+cn*comb(n,j)*(-1)**(j//2))
        for k in range(1,min(n,(N-n)//2)+1):
            part=sum(P[n,j]*sum((-1)**l*comb(j,l)*comb(n-j,k-l) for l in range(k+1)) for j in range(0,n+1,2))
            for r,v in pw[k].items():
                if n+r<=N:rhs[n+r]+=v*part
        if verify is not None:obs[n]=s.expand(a+den*cn)
    return obs,centers
D=lambda v,n=2:s.diff(v,x,n)
H={3:Q(1,2),4:-Q(1,48),5:B/30,6:H6,7:H7,8:H8,9:H9}
t,_=polytrace(6,H,{},lambda v:v/4,B,{2:Q(1,2),4:Q(1,4)-(B+Q(1,4))/24})
print('T2 verified trace 3-6',t)
T,_=polytrace(10,H,{2:A,6:L},lambda v:D(v)+v/4,B)
K=H7-2*H6
pred=A*(-Q(143,51840)+Q(2881,15120)*B-Q(407,14175)*B**2+Q(2,567)*B**3)+D(A)*(Q(1,48)-Q(158,945)*B+Q(4,567)*B**2)+D(A,4)*(Q(1,405)+Q(2,567)*B)+A*(4*H9+H6/18-(1+4*B)*H7/9)+(2*A*D(K)+4*D(A,1)*D(K,1)-4*D(A)*K)/9-Q(128,105)*B*L
print('T2,T6, T4 difference',T[2],T[6],s.expand(T[10]-pred))
assert not any(t.values()) and T[6]==0 and s.expand(T[10]-pred)==0
v=s.symbols('v')
w=2*y+2*sum(vv*y**i for i,vv in H.items() if i<6)+2*y*y+2*(y**3/2)**2
V=s.series((y-sum(vv*y**i for i,vv in H.items() if i<6))*(1+w)**(-Q(1,2)),y,0,6).removeO()
L5=v+v**2+Q(11,6)*v**3+Q(95,24)*v**4+(B/15+Q(1189,120))*v**5
delta=s.series(s.log(1+w)/2-L5.subs(v,V),y,0,6).removeO().expand()
print('radial P5 discrepancy',delta)
assert delta==0
# Static pivots at grades 6 and 10 in the separate small-b comparison.
g={3:Q(1,2),4:-Q(1,48),7:Q(119,2880),9:Q(127,69120)}
X=s.symbols('X')
T0,_=polytrace(10,g,{2:1},lambda v:(X+Q(1,4))*v,s.S.Zero)
U0,_=polytrace(14,g,{6:1},lambda v:(X+Q(1,4))*v,s.S.Zero)
print('32 T10, 128 T14',T0,U0)
assert T0[10]==(X+X**2)/405 and U0[10]==0
assert s.expand(U0[14]-Q(64,9009)-Q(244,45045)*X+Q(4,1287)*X**2)==0
h=Q(8,3); gam=Q(2,3)
print('M.6',s.expand((4*h+2)*(2*(h+1+gam)/(h+1-gam)-1)-2*(h+3)+gam))

