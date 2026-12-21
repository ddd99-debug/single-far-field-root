"""Independent verification in the real t,x polynomial basis."""
from sympy import symbols, Rational as R, diff, expand, factor, binomial, pi, cos, sqrt, sin, simplify, series, log
from math import comb
B,y,L=symbols('B y L')
A6=symbols('A:9')
h6=symbols('U:9')
h7=symbols('V:9')
h8,h9=symbols('h8 h9')
A,A1,A2,A3,A4=A6[:5]
U,U1,U2=h6[:3]
V,V1,V2=h7[:3]
def ang(p):
    return expand(sum(diff(p,u)*v for seq in (A6,h6,h7) for u,v in zip(seq,seq[1:])))
def op(p,k):
    return expand((B*p if k==0 else 0)+(-1)**k*(k+1)*(ang(ang(p))+p/4))
H={2:R(1,2),3:-R(1,48),4:B/30,5:U,6:V,7:h8,8:h9}
powers=[{0:1}]
for _ in range(4):
    prev=powers[-1]
    powers.append({n:expand(sum(v*prev.get(n-j,0) for j,v in H.items())) for n in range(9)})
def trace_factor(l,j,n):
    return sum(powers[q].get(n-l,0)*sum((-1)**k*comb(j,k)*comb(l-j,q-k)
        for k in range(q+1)) for q in range(5))
data={}
for n in range(2,11):
    data[n,0]=0
    for j in range(2,n+1,2):
        data[n,j]=expand(-R(1,j*(j-1))*((n-j+2)*(n-j+1)*data[n,j-2]+
            sum(op(data.get((n-2-k,j-2),R(0)),k) for k in range(n-j+1))))
    T=expand(sum(c*trace_factor(l,j,n) for (l,j),c in data.items()))
    D=sum((-1)**(j//2)*comb(n,j) for j in range(0,n+1,2))
    if D: center=expand(-T/D)
    else:
        print('resonance',n, 'trace', T if n<10 else 'tested below')
        if n<10: assert T==0
        center={2:A,6:L,10:0}[n]
    for j in range(0,n+1,2):
        data[n,j]+=center*(-1)**(j//2)*comb(n,j)
    if n<=5: print('center',n,center)
T4=(A*(-R(143,51840)+R(2881,15120)*B-R(407,14175)*B**2+R(2,567)*B**3)+
    A2*(R(1,48)-R(158,945)*B+R(4,567)*B**2)+A4*(R(1,405)+R(2,567)*B)+
    A*(4*h9+U/18-(1+4*B)*V/9)+(2*A*(V2-2*U2)+4*A1*(V1-2*U1)-4*A2*(V-2*U))/9-R(128,105)*B*L)
print('T4 residual',expand(T-T4))
assert expand(T-T4)==0
assert expand(data[4,0].subs({A:R(1,2),A2:0})-(R(1,4)-(B+R(1,4))/24))==0
m,Y=symbols('m Y')
L0=1+Y/B
L2=3*Y/B**2
v= m/(120*B)-m*L0/(16*B*(m+1))+(m*L0/(4*B)+L2/4)/(4*(m+3))-L2/(48*(m+1))
res=factor(v-m*(m-2)*(m+6)/(120*B*(m+1)*(m+3)))
print('T3 residual',res)
assert not res
h=sum(H[k]*y**(k+1) for k in (2,3,4))
r2=1+2*y+2*h+2*y*y+2*h*h
v=series((y-h)/sqrt(r2),y,0,6).removeO()
p5=v+v**2+R(11,6)*v**3+R(95,24)*v**4+(B/15+R(1189,120))*v**5
res=series(log(r2)/2-p5,y,0,6).removeO().expand()
print('P5 residual',res)
assert res==0
f,g=symbols("f g")
static=T.subs({B:0,U:0,U1:0,U2:0,V:8*f,V1:0,V2:0,h9:16*g})/32
print('static obstruction coefficients',*[factor(static.diff(j)) for j in (A,A2,A4)])
