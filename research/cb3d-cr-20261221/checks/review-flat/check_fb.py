import sympy as s
from math import comb
from functools import lru_cache
I=s.I
j,b,y,z=s.symbols("j b2 L z",real=True)
v,v1,v2,X,u,w,f,g,s0,s1,s2,s3,s4=s.symbols("v vp vpp X u w f g s0:5",real=True)
A0,A1,kappa=s.symbols("A0 A1 kappa",real=True)
ang=(v,v1,v2,X,u,w,f,g,s0,s1,s2,s3,s4)
def verify(x,y=0):
    r=s.cancel(s.expand(x-y))
    assert r==0,s.factor(r)
def quotient(x):
    p=s.Poly(s.expand(x),*ang)
    return s.expand(x-v1*p.coeff_monomial(v1))
a=-1/(2*(j+1))
d=-1/(2*(j+5))
e=a/(j+3)
rho=1/(24*(j+1)*(j+3)*(j+5))
T=4*b-2*y
beta=a*(2*b-v)
verify(-1/(48*(j+1)*(j+2)*(j+3))-d/(8*(j+1)*(j+2)),rho)
def V(k):
    return (b*comb(2,k) if k<=2 else 0)+(-1)**k*(k+1)*(y-b)
def K(p,q):
    return s.expand(V(p+q)*comb(p+q,p)*(1+(-I)**p*I**q)/2**(p+q+2))
# Enumerate ordered kernel insertions on first or second datum.
# One active denominator per insertion, keep Laurent orders z^-1 and z^-2.
@lru_cache(None)
def diag(first,rot,l,q):
    out=[s.Integer(0) for _ in range(3)]
    def rec(left,active,other,depth,coefficient):
        if not left:
            out[depth]+=coefficient
            if depth==1:
                out[2]-=coefficient*(j-1+q+active)
            return
        if depth==2:return
        for m in range(left-1):
            for p in range(m+1):
                k=K(p,m-p) if first else K(m-p,p)
                if k==0:continue
                rec(left-2-m,active+p+1,other+m-p+1,depth+1,-coefficient*k/(other+m-p+1))
    rec(l,0,0,0,s.Integer(1))
    return tuple(s.expand(c*rot**l) for c in out)
@lru_cache(None)
def J(l,q,k):
    if k==0:return s.Integer(l==0)
    if l<2:return s.Integer(0)
    # Solve V B_{-1}=A_{-i} keeping the input exponent of each shifted action.
    r=diag(True,-I,l,q)[k]-diag(False,-1,l,q)[k]
    if k==2:
        for t in range(2,l-1):
            r-=J(l-t,q+t,1)*diag(False,-1,t,q)[1]
    return s.expand(r)
for q in range(6):
    verify(J(2,q,1),y)
    verify(J(2,q,2),-(j+q)*y)
    verify(J(3,q,1),-(1+I)*T/4)
    verify(J(4,q,1),0)
    verify(J(4,q,2),y**2/2)
    for l in range(2,8):
        for k in (1,2):assert s.degree(J(l,q,k),y)<=k
print("FB32 cubic pressure and FB38 kernel coefficients verified")
# Pressure as polynomials of L acting on the leading vector, or an independent free vector.
C=[(1,0),(v,0),(v2+v*v,2*v1),(s0,X)]
D=[(s1,u),(s2,w)]
G=[(s3,g)]
F=[(s4,f)]
R=[(s.Symbol("h0"),s.Symbol("h1"))]
Q={0:(s.Integer(1),C),2:(a*y,C),3:(a*T/2,C),4:(s.Integer(1),D),5:(e*y**2/2+A1*y+A0,C),6:(s.Integer(1),F),7:(s.Integer(1),G),8:(s.Integer(1),R)}
def apply(p,h=1):
    base,S=Q[p]
    poly=s.Poly(s.expand(base*h),y)
    if poly.is_zero:return (0,0)
    assert poly.degree()<len(S),(p,h)
    return tuple(sum(c*S[idx[0]][i] for idx,c in poly.terms()) for i in range(2))
def bracket(B,C):return B[0]*C[1]-B[1]*C[0]
def det(total,order):
    return s.expand(sum((-I)**p*(-1)**q*bracket(apply(p),apply(q,J(total-p-q,q,order))) for p in Q for q in Q if p+q<=total))
verify(det(4,0),0)
verify(det(4,1),2*a*v1)
verify(det(5,0),(-1+I)*e*v1)
gamma=(j+3)*(1+I)
verify(det(4,1)+gamma*det(5,0))
verify(det(6,0),2*(f-a*v*u))
verify(quotient(det(6,1)-w+v*u+2*a**2*v*v1))
verify(det(7,0),-(1+I)*(g-beta*u-a*e*v*v1))
print("FB33–35 and FB40 verified at high frequency")
# Test the period-four cancellation with four arbitrary leading multipliers
M=s.symbols('M0:4')
for rot in (I,-I):
    def constant(t):
        return s.expand(rot**t*sum((-1)**q*M[q%4]*bracket(apply(p),apply(q)) for p in Q for q in Q if p+q==t))
    for t in range(5):verify(constant(t))
    verify(constant(5),rot**5*(-M[1]-M[0])*e*v1)
    verify(constant(6),rot**6*(M[2]-M[0])*(f-a*v*u))
    # S2=L/(2(z+j+q)); compute the exact fourth shift before projection.
    S2=lambda q:y/(2*(z+j+q))
    shift4=(M[0]-M[2])*(bracket(apply(0),apply(2,S2(2)))+bracket(apply(0),apply(0,S2(2)*S2(0))))
    verify(shift4,(M[0]-M[2])*v1*(a+1/(2*(z+j)))/(z+j+2))
print("Endpoint periodic cancellations through shift six verified")
# Keep an arbitrary constant times v' when applying the constraint from D61.
def constraint(expr):return expr.subs(w,v*u+2*a**2*v*v1+kappa*v1)
d62=constraint(det(6,2))
d71=constraint(det(7,1))
d80=det(8,0)
verify(quotient(d62-(-4*v*u-4*a**2*v*v1+a*X/2-a*v*v1)))
verify(quotient(d71-(-e*X/2+I*e*v*v1-2*(1+I)*a**2*v*v1)))
verify(d80,-2*I*beta*e*v1)
final=quotient(d62+gamma*d71+gamma**2*d80)
verify(s.im(final),-a*X/2+a*v*v1-4*(j+3)*a**2*v*v1)
verify(s.re(final),-4*v*u-(4*(j+4)*a**2+2*a)*v*v1)
verify(s.im(final).subs(X,(6+8/(j+1))*v*v1))
verify(s.re(final)+4*v*(u+3*a**2*v1))
scalar=s.factor(a**2*(3*a-d)+rho*(6+8/(j+1)))
verify(scalar,(-20*j-56)/(12*(j+1)**3*(j+3)*(j+5)))
print("FB42–43 and final scalar verified:",scalar)

