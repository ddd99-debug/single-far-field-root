# Exact calculation of the second right-angle resonance. Python 3, sympy 1.14.
import sympy as s
m,k=s.symbols("m k")
b,B,c,d,D,e,E=s.symbols("b B c d D e E")
A,C=s.symbols("A C")
Y=[A,b,B,c,C]
Yp=list(s.symbols("L b1 B1 c1 C1"))
Ypp=list(s.symbols("N b2 B2 c2 C2"))
L,N=Yp[0],Ypp[0]
def der(f):
    return sum(s.diff(f,x)*y for x,y in zip(Y+Yp,Yp+Ypp))
def T(f):
    return der(der(f))+f/4
def V(f):
    return T(f)+k**2*f
def op(P,g):
    return {j:(g(f),g(t)) for j,(f,t) in P.items()}
def add(*ps):
    return {i:tuple(sum(p.get(i,(0,0))[k0] for p in ps) for k0 in range(2)) for i in set().union(*ps)}
def X(p):
    return add(*({j+1:((f-t)/s.sqrt(8),(f+t)/s.sqrt(8)),j-1:((f+t)/s.sqrt(8),(t-f)/s.sqrt(8))} for j,(f,t) in p.items()))
def part(n,p):
    return {j:(-f/((n-j)*(2*m+n+j)),-t/((n-j)*(2*m+n+j))) for j,(f,t) in p.items()}
def val(p,h,j=0):
    if j:
        return val({i:((m+i)*t,-(m+i)*f) for i,(f,t) in p.items()},h,j-1)
    return sum(f*s.cos(h*i*s.pi/2)+t*s.sin(h*i*s.pi/2) for i,(f,t) in p.items())
P=[{0:(0,A)}]
for n in range(1,5):
    S={}
    if n>=2: S=add(S,op(P[n-2],V))
    if n>=3: S=add(S,X(op(P[n-3],lambda f:-2*T(f))))
    if n>=4: S=add(S,X(X(op(P[n-4],lambda f:3*T(f)))))
    R=part(n,S)
    H=[]
    for h,Q in enumerate([(b,c,d,e),(B,-c,D,E)]):
        x,y,z,t=Q
        shift=[0,x*val(P[0],h,1)]
        if n>=2: shift.append(y*val(P[0],h,1)+x**2/2*val(P[0],h,2)+x*val(P[1],h,1))
        if n>=3: shift.append(z*val(P[0],h,1)+x*y*val(P[0],h,2)+x**3/6*val(P[0],h,3)+y*val(P[1],h,1)+x*x/2*val(P[1],h,2)+x*val(P[2],h,1))
        if n>=4: shift.append(t*val(P[0],h,1)+(x*z+y*y/2)*val(P[0],h,2)+x*x*y/2*val(P[0],h,3)+x**4/24*val(P[0],h,4)+z*val(P[1],h,1)+x*y*val(P[1],h,2)+x**3/6*val(P[1],h,3)+y*val(P[2],h,1)+x*x/2*val(P[2],h,2)+x*val(P[3],h,1))
        H.append(-val(R,h)-shift[n])
    if n%2: P.append(add(R,{n:(H[0],(-1)**(n//2)*H[1])}))
    if n==2:
        assert s.simplify(sum(H))==0
        P.append(add(R,{n:(H[0],C)}))

H0=8*B*b+2*s.sqrt(2)*(B-b)+4*c-1
J0=(B*b*(B**2+b**2))/3-2*(B*d+D*b)+(E-e)
K0=2*B*b+c
q=(m+1)*(m+3)
rhs=H0*(N+A/4)-(m+1)*(der(H0)*L+der(der(H0))*A/2)+4*(K0*k*k+q*(J0+Yp[1]*Yp[0+2]))*A
assert s.cancel(4*q*(H[0]-H[1])/m-rhs)==0
print("right angle identity verified")

import sympy as s
M,q,t,z=s.symbols("M q t z")
u=1-t*t
x,y=s.symbols('x y')
# rho = X+Y, X=q+x*t
# s = (1+x)+tY+u Y^2/(2(1+x)) to degree 5.
# s_target = 1+y-M y^3/rho^2+M^2 y^5/rho^4+z y^4 X/rho^4.

A=-t/(2*q)
B=s.factor(t*t/(2*q**2)-M/q**2)
C=s.factor(t*t*A/(2*q**2)-t**3/(2*q**3)+t/(8*q**3)-u/(8*q**2)+2*M*t/q**3+z/q**3)
D=s.factor(t*t*B/(2*q**2)-t**3*A/q**3+t**4/(2*q**4)-3*t**2/(8*q**4)+u/(8*q**2)*(1+2*t/q)+2*M*t*A/q**3-M*(3*t**2-1)/q**4+M**2/q**4-3*z*t/q**4)
bp=-A/s.sqrt(8)
cp=s.factor(-A*bp/s.sqrt(2)-B/4)
dp=s.factor(bp**3/6-A*cp/s.sqrt(2)-3*B*bp/4-C/s.sqrt(32))
ep=s.factor(bp**2*cp/2-A*(dp-2*bp**3/3)/s.sqrt(2)-B*(3*cp+3*bp**2/2)/4-C*bp/s.sqrt(2)-D/8)
b,c,d,e=[-f.subs(z,-z) for f in [bp,cp,dp,ep]]
def der(f):return s.diff(f,t)+s.diff(f,q)
H=s.factor(8*bp*b+2*s.sqrt(2)*(bp-b)+4*c-1)
K=s.factor(2*bp*b+c)
J=s.factor(bp*b*(bp**2+b**2)/3-2*(bp*d+dp*b)+(ep-e)+der(bp)*der(b)*u)
W=s.factor(4*J/H-u*(der(H)/(2*H))**2)
for f in (bp,cp,H,K,J,W):
 print(f)

import sympy as s
E0,D0,T,U=s.symbols("epsilon delta T U")
e0,d0=s.symbols("j l")
X=s.symbols("X")
a,b,c,d=s.symbols("a b c d")
r=1+X+a*X**2+b*X**3+c*X**4+d*X**5
# r=1+q/(1+q^2)+e0 q^3 sqrt(1-q²)+ d0 q^4 sqrt(1-q²)
# q=X/r ; multiply by r^5 
mul=lambda f,n:s.series(f,X,0,n+1).removeO().expand()
R=mul(r**6,5)-mul(r**5,5)-X*mul(r**4,4)-(e0-1)*X**3*mul(r**2,2)-d0*X**4*mul(r,1)-(1-e0/2)*X**5
S={}
for i,l in enumerate([a,b,c,d],2):
    S[l]=s.factor(-R.expand().coeff(X,i).subs(S).subs(l,0))
r=r.subs(S)
f=mul(r-X**2/2*mul(1/r,3)-X**4/8*mul(1/r**3,1),5)
A,B,C,D=[f.coeff(X,j) for j in range(2,6)]
print(A,B,C,D)
bp=-A/s.sqrt(8)
cp=s.factor(-A*bp/s.sqrt(2)-B/4)
dp=s.factor(bp**3/6-A*cp/s.sqrt(2)-3*B*bp/4-C/s.sqrt(32))
ep=s.factor(bp**2*cp/2-A*(dp-2*bp**3/3)/s.sqrt(2)-B*(3*cp+3*bp**2/2)/4-C*bp/s.sqrt(2)-D/8)
b,c,d,e=[-f.subs(d0,-d0) for f in [bp,cp,dp,ep]]

H=s.factor(8*bp*b+2*s.sqrt(2)*(bp-b)+4*c-1)
K=s.factor(2*bp*b+c)
J=s.factor(bp*b*(bp**2+b**2)/3-2*(bp*d+dp*b)+(ep-e))
W=s.factor(4*J/H-(E0**2-e0**2)*(H.diff(e0)/(2*H))**2)
for g in (bp,cp,H,K,J,W):print(g)
