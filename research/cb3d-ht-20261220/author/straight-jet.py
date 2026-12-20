# Exact calculation of the second right-angle resonance. Python 3, sympy 1.14.
import sympy as s
m,k=s.symbols("m k")
b,B,c,d,D,e,E=s.symbols("b B c d D e E")
A,C=s.symbols("A C")
Y=[A,b,B,c,C]
Yp=list(s.symbols("L b1 B1 c1 C1"))
Ypp=list(s.symbols("N b2 B2 c2 C2"))
L,N=Yp[0],Ypp[0]
A3,A4=s.symbols('A3 A4')
def der(f):
    return sum(s.diff(f,x)*y for x,y in zip(Y+Yp+[N,A3],Yp+Ypp+[A3,A4]))
def T(f):
    return der(der(f))+f/4
def V(f):
    return k**2*f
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
rhs = 4*(K0*k*k+q*J0)*A
assert s.cancel(4*q*(H[0]-H[1])/m-rhs)==0
print('straight-corner compatibility coefficient verified')
