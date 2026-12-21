import sympy as s
from functools import cache
y,B=s.symbols('y B')
A0,L0,H6,H7,H8,H9=[s.symbols(name+'0:7') for name in ['A','L','F','G','H','I']]
ds=[A0,L0,H6,H7,H8,H9]
def der(q):
    return s.expand(sum(s.diff(q,a)*b for v in ds for a,b in zip(v,v[1:]) if a in q.free_symbols))
def pot(q):return der(der(q))+q/4
H={3:s.Rational(1,2),4:-s.Rational(1,48),5:B/30,6:H6[0],7:H7[0],8:H8[0],9:H9[0]}
@cache
def coeff(n,j,d):
    if d<0:return 0
    if n==0:return int(d==0)
    return coeff(n-1,max(0,j-1),d-1)+(-1 if j else 1)*sum(h*coeff(n-1,max(0,j-1),d-k) for k,h in H.items() if k<=d)
a={}
for n in range(2,11):
    for j in range(2,n+1,2):
        v=(n-j+2)*(n-j+1)*a.get((n,j-2),0)
        for k in range(0,n-j+1):
            old=a.get((n-k-2,j-2),0)
            if old!=0:v+=(-1)**k*(k+1)*pot(old)+(B*old if not k else 0)
        a[n,j]=s.expand(-s.sympify(v)/(j*(j-1)))
    trace=s.expand(sum(co*coeff(l,j,n) for (l,j),co in a.items()))
    divisor=s.re((1+s.I)**n)
    if n==10:break
    if divisor==0:assert trace==0
    x={2:A0[0],6:L0[0]}.get(n) if not divisor else -trace/divisor
    for j in range(0,n+1,2):a[n,j]=s.expand(a.get((n,j),0)+x*s.binomial(n,j)*(-1)**(j//2))
    if n<=6: print(n,a[n,0])
A=A0[0]; L=L0[0]; K=H7[0]-2*H6[0]; R=s.Rational
ref=(A*(-R(143,51840)+R(2881,15120)*B-R(407,14175)*B**2+R(2,567)*B**3)
     + A0[2]*(R(1,48)-R(158,945)*B+R(4,567)*B**2)
     + A0[4]*(R(1,405)+R(2,567)*B)
     + A*(4*H9[0]+H6[0]/18-(1+4*B)*H7[0]/9)
     + (2*A*der(der(K))+4*A0[1]*der(K)-4*A0[2]*K)/9-R(128,105)*B*L)
print("T4 difference",s.expand(trace-ref))
assert s.expand(trace-ref)==0
h=sum(H[k]*y**k for k in range(3,6))
R2=1+2*y+2*h+2*y*y+2*h*h
v=s.series((y-h)*R2**(-R(1,2)),y,0,6).removeO()
P=v+v**2+R(11,6)*v**3+R(95,24)*v**4+(B/15+R(1189,120))*v**5
print("radial logR-P",s.series(s.log(R2)/2-P,y,0,6))
