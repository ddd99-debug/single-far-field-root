from fractions import Fraction as F
from math import comb
from functools import lru_cache

# Each monomial has one angular character exp(i*k*theta).
def plus(a,b,s=1):
    z=a.copy()
    for k,t in b.items(): z[k]=z.get(k,0)+s*t
    return {k:t for k,t in z.items() if t}
def times(a,b):
    z={}
    for j,r in a.items():
        for k,t in b.items(): z[j+k]=z.get(j+k,0)+r*t
    return z
def angular(a,n):
    return {k:t*k**n*(-1)**(n//2) for k,t in a.items()}
def tracecalc(n,H,B,centers):
    # independent implementation of even Taylor expansion in (T,X).
    @lru_cache(None)
    def mult(a,j,d):
        if min(a,j,d)<0 or a+j>d: return {}
        if a+j==0: return {0:1} if d==0 else {}
        step=lambda d:mult(a-1,j,d) if a else mult(0,j-1,d)
        z=step(d-1)
        for i in H:
            if i<=d: z=plus(z,times(H[i],step(d-i)),1 if a else -1)
        return z
    field={}
    eq={}
    for r in range(2,n+1):
        for j in range(2,r+1,2):
            z=plus({},field.get((r,j-2),{}),(r-j+2)*(r-j+1))
            for q in range(r-j+1):
                w=field.get((r-2-q,j-2),{})
                z=plus(z,{k:t*((-1)**q*(q+1)*(F(1,4)-k*k)+(B if q==0 else 0)) for k,t in w.items()})
            field[r,j]=plus({},z,F(-1,j*(j-1)))
        val={}
        for (a,j),p in field.items(): val=plus(val,times(p,mult(a-j,j,r)))
        w=sum(comb(r,j)*(-1)**(j//2) for j in range(0,r+1,2))
        if not w: eq[r]=val
        cent=plus({},val,F(-1,w)) if w else centers.get(r,{})
        for j in range(0,r+1,2):
            field[r,j]=plus(field.get((r,j),{}),cent,comb(r,j)*(-1)**(j//2))
    return eq
def test_ten(B):
    A={-4:F(2,5),0:F(3),2:F(7,3)}
    L={-3:F(1,2),0:F(-4),2:F(5)}
    H={3:{0:F(1,2)},4:{0:-F(1,48)},5:{0:B/30},6:{-2:F(5),0:F(3)},7:{1:F(5),4:F(7)},8:{3:2},9:{1:F(1,3),3:-5}}
    out=tracecalc(10,H,B,{2:A,6:L})
    assert not out[2] and not out[6]
    rhs=plus({},A,-F(143,51840)+B*F(2881,15120)-B**2*F(407,14175)+B**3*F(2,567))
    rhs=plus(rhs,angular(A,2),F(1,48)-B*F(158,945)+B**2*F(4,567))
    rhs=plus(rhs,angular(A,4),F(1,405)+B*F(2,567))
    rhs=plus(rhs,times(A,plus(plus({},H[9],4),plus(plus({},H[6],F(1,18)),H[7],-(1+4*B)/9))))
    K=plus(H[7],H[6],-2)
    rhs=plus(rhs,times(A,angular(K,2)),F(2,9))
    rhs=plus(rhs,times(angular(A,1),angular(K,1)),-F(4,9))
    rhs=plus(rhs,times(angular(A,2),K),-F(4,9))
    rhs=plus(rhs,L,-F(128,105)*B)
    assert not plus(rhs,out[10],-1),plus(rhs,out[10],-1)
for B in [F(0),F(1,19),F(7,3),F(1),F(5)]: test_ten(B)
print("T2, T6 and 32 b^10 T10 agree for five B values with angular products")
H={3:{0:F(1,2)},4:{0:-F(1,48)},7:{0:F(119,2880)},9:{0:F(127,69120)}}
waves={k:1 for k in range(8)}
for base,n in [(2,10),(6,14)]:
    eq=tracecalc(n,H,F(0),{base:waves})
    for l in range(2,n,4):
        assert not eq[l]
    for k in waves:
        X=-k*k
        expected=(X+X*X)*F(1,405) if n==10 else F(64,9009)+F(244,45045)*X-F(4,1287)*X*X
        assert eq[n].get(k,0)==expected
    print("Static tests at degrees",base,"to",n,"agree on n=0,...,7")
# Homogeneous polynomials (possibly Laurent) with z=P+iQ, w=P-iQ.
# Invert monomials and evaluate the actual wall by a quadratic Taylor expansion at Q=0.
import sympy as sy
I=sy.I
@lru_cache(None)
def angular_coefficients(nu,start):
    z,w=sy.symbols("z w")
    Tl=(z+w-I*(z-w))/2
    sign=1 if start>0 else -1
    poly={0:sign*(z**start-w**start)/(2*I)}
    def slice_on_wall(expr,j,d):
        if j not in [0,2,3,4,5]: return 0
        def dq(e): return I*(e.diff(z)-e.diff(w))
        def ev(i): return (i.subs({z:1,w:1})).expand()
        for _ in range(d): expr=dq(expr)
        if j==0: return ev(expr)
        if j in (2,3): return (sy.Rational(1,2) if j==2 else -sy.Rational(1,48))*ev(dq(expr))
        return (sy.Rational(1,8) if j==4 else -sy.Rational(1,96))*ev(dq(dq(expr)))
    for r in range(1,6):
        n=start+r
        source=-2*(sy.Rational(1,4)-nu**2)*sum((j+1)*(-Tl)**j*poly[r-2-j] for j in range(r-1))
        val=sy.Integer(0)
        for mon,coef in sy.expand(source).as_coefficients_dict().items():
            if coef==0: continue
            t=mon.as_powers_dict()
            den=4*(t.get(z,0)+1)*(t.get(w,0)+1)
            assert den!=0
            val+=coef*mon*z*w/den
        poly[r]=sy.expand(val)
        tr=sum(slice_on_wall(poly[a],r-a,0) for a in range(r+1))
        if n%4==2: assert tr==0
        else:
            harmonic=(z**n+w**n+(I*w)**n+(-I*z)**n)/2
            poly[r]=sy.expand(val-tr*harmonic/(1+sy.cos(sy.pi*n/2)))
    return [sum(slice_on_wall(poly[a],r-a,1) for a in range(r+1)) for r in range(6)]
def relative_five(i,j):
    f=angular_coefficients(i,2)
    g=angular_coefficients(j,-6)
    return sy.simplify(sum(f[a]*g[5-a] for a in range(6))-sy.Rational(1,4)*f[0]*g[0])
a03=relative_five(0,3)
v,w=relative_five(1,2)-a03,relative_five(1,4)-a03
print("J.15", v,w,"period relative to ell(1)",v+sy.Rational(5,4)*w)
assert (v,w)==(sy.Rational(14,15),-sy.Rational(472,15))
m=sy.symbols("m")
b1=-1/(4*(m-1))
b2=-1/(2*(m-2))
b3=m/(4*(m-2)*(m-1))
assert sy.cancel((m+1)*b1+(m-1)*b2-(m-3)*b3+m/(m-1))==0
h=sy.Rational(8,3)
print("M.6 factor",(4*h+2)*sy.Rational(17,9)-2*(h+3)+sy.Rational(2,3))
# AF5 and the leading adjoints of J7 and L3
x,k,lam,A,U=sy.symbols("x k lam A U", real=True)
p1=lam*A*x*x/2+(-lam*A/2+I*U/2)*x
assert sy.expand(p1.diff(x,2)-2*p1.diff(x)-2*lam*(1-x)*A+I*U)==0
flux=-p1.diff(x).subs(x,0)
assert sy.expand(flux.subs(lam,-lam)+flux)==-I*U
print("AF first correction",flux,"sum on opposite sides",sy.expand(flux+flux.subs(lam,-lam)))
def adj(weight, coeffs):
    return sy.simplify(sum((-1)**j*sy.diff(weight*f,x,j) for j,f in coeffs.items()))
w=1/x**2
left=adj(w,{2:-4*x,1:-6})
j7=adj(left,{3:sy.Rational(1,8),2:-sy.Rational(7,48)/x})+adj(w.diff(x,4),{1:-x/2,0:-sy.Rational(1,6)})
print("J7 leading adjoint",j7)
assert sy.simplify(j7*x**6)==-sy.Rational(1235,3)
gam=(m-4)/6
am=-m/((m-3)*(m-1))
bm=2*m/(3*(m-1))
assert sy.simplify(4*gam+6+bm/am)==sy.Rational(16,3)
print("L.5 transport coefficient",sy.simplify(4*gam+6+bm/am))
