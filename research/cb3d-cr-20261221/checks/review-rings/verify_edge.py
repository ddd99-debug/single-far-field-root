"""Exact, independent reconstruction of T1–T5 and the radial conversion. No proof parsing."""
import sympy as s
from math import comb
from functools import lru_cache
B,y=s.symbols("B y")
Q=s.Rational
A,L,h6,h7,h8,h9=s.symbols("A L h6 h7 h8 h9")
d={}
for f in [A,L,h6,h7,h8,h9]:
    fs=[f]+[s.Symbol(str(f)+"d"+str(i)) for i in range(1,10)]
    d.update(zip(fs,fs[1:]))
def der(f):
    f=s.sympify(f)
    return s.expand(sum(f.diff(k)*d[k] for k in d.keys() & f.free_symbols))
def potential(k,f):
    return (-1)**k*(k+1)*(der(der(f))+Q(1,4)*f)+(B*f if k==0 else 0)
H={3:Q(1,2),4:-Q(1,48),5:B/30,6:h6,7:h7,8:h8,9:h9}
@lru_cache(None)
def weight(a,b,n):
    if min(a,b,n)<0 or n<a+b: return 0
    if a+b==0: return int(n==0)
    x,z,sign=(a-1,b,1) if a else (a,b-1,-1)
    return s.expand(weight(x,z,n-1)+sign*sum(v*weight(x,z,n-k) for k,v in H.items() if k<=n))
p={}
for n in range(2,11):
    p[n,0]=s.Integer(0)
    for j in range(2,n+1,2):
        p[n,j]=s.expand(-Q(1,j*(j-1))*((n-j+2)*(n-j+1)*p[n,j-2]+sum(potential(k,p.get((n-2-k,j-2),0)) for k in range(n-j+1))))
    T=s.expand(sum(value*weight(l-j,j,n) for (l,j),value in p.items()))
    divisor=sum(comb(n,j)*(-1)**(j//2) for j in range(0,n+1,2))
    if not divisor and n<10: assert T==0,(n,T)
    center=-T/divisor if divisor else {2:A,6:L,10:0}[n]
    for j in range(0,n+1,2):
        p[n,j]=s.expand(p[n,j]+center*comb(n,j)*(-1)**(j//2))
    if n in [2,3,4,5,6]: print("degree",n,"provisional trace" if not divisor else "center",T if not divisor else center)
static={A:Q(1,2),der(der(A)):0}
assert s.expand(p[4,0].subs(static)-Q(1,4)+(B+Q(1,4))/24)==0
assert p[5,0].subs(static)==0
K=h7-2*h6
T4=(A*(-Q(143,51840)+Q(2881,15120)*B-Q(407,14175)*B**2+Q(2,567)*B**3)
    +der(der(A))*(Q(1,48)-Q(158,945)*B+Q(4,567)*B**2)
    +der(der(der(der(A))))*(Q(1,405)+Q(2,567)*B)
    +A*(4*h9+h6/18-(1+4*B)*h7/9)+(2*A*der(der(K))+4*der(A)*der(K)-4*der(der(A))*K)/9-Q(128,105)*B*L)
print("difference from T4",s.expand(T-T4))
assert s.expand(T-T4)==0
assert s.expand(T.diff(L)/32+Q(4,105)*B)==0
h=sum(v*y**k for k,v in H.items() if k<=5)
r2=1+2*y+2*h+2*y**2+2*h**2
v=s.series((y-h)/s.sqrt(r2),y,0,6).removeO()
P5=v+v**2+Q(11,6)*v**3+Q(95,24)*v**4+(B/15+Q(1189,120))*v**5
err=s.series(s.log(r2)/2-P5,y,0,6).removeO().expand()
print("log radial residual mod y^6",err)
assert err==0

# Coefficients in the two frequency shifts m+2 and m−2 in T3.
m,Y=s.symbols("m Y")
h3,h5=1/(4*B),1/(120*B)
L0,L2=1+Y/B,3*Y/B**2
response=m*h5-m*h3*L0/(4*(m+1))+m*h3*L0/(4*(m+3))+L2/(16*(m+3))-L2/(48*(m+1))
variation=m*(m-2)*(m+6)/(120*B*(m+1)*(m+3))
assert s.cancel(response-variation)==0
print("generic T3 residual",s.cancel(response-variation))

# In R11–R13 set B=b^2, w=omega, wp=omega', Mr=Re g(ir).
w,wp,D,Dp,M,Mr,g,r=s.symbols("w wp D Dp M Mr g r")
diag=r**2*wp*D*2*Mr/(12*B)
positive=-wp*D*r**2*g/(12*B)
double_integral=(-1/(4*B))*(wp*D+2*w*Dp)*(-8*r*M)
negative=diag-double_integral/2-positive
shift=r**3*wp/(6*B)*D*(2*Mr-g)/(2*r)
claimed=r/(3*B)*(wp*(r*Mr*D-3*M*D)-6*w*M*Dp)
assert s.expand(negative+shift-claimed)==0
print("R13 projected residual",s.expand(negative+shift-claimed))
F0,d0,d0p,K=s.symbols("F0 d0 d0p K")
F1=3*F0+6*w*d0
F1p=3*wp*d0+6*(wp*d0+w*d0p)
F2=3*F1+54*w*d0+K*wp
assert s.expand(wp*(F1-3*F0)-6*w*wp*d0)==0
assert s.expand(wp*(F2-3*F1)-6*w*F1p-(K*wp**2-36*w**2*d0p))==0
print("R14 value and derivative identities verified")
