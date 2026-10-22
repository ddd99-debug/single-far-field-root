"""Independent ALL-n finite-jet reconstruction. Run only via pharos compute.

No author source code is imported. Complex Cartesian monomials are built from
the differential operator; wall substitution is direct binomial composition.
n stays symbolic. Output is supporting algebra evidence, not a native fact.
"""
import sympy as S
from pathlib import Path
from functools import lru_cache

OUT = Path(__file__).resolve().parent
n = S.Symbol('n', integer=True, positive=True)
I = S.I
jets = {name: S.symbols(' '.join(name + str(j) for j in range(6)), real=True)
        for name in ('a','b','c','d','e','f','g','h','x','y','t','l')}
nextjet = {vs[j]: vs[j+1] for vs in jets.values() for j in range(5)}
a,b,c,d,e,f,g,h,x,y,t,l = [jets[name][0] for name in jets]
k2 = S.Symbol('k2', real=True)

def ds(v):
    return S.Add(*(S.diff(v,z)*nextjet[z] for z in v.free_symbols if z in nextjet))

def simp(v):
    return S.cancel(S.expand(v))

def clean(P):
    return {pq: v for pq,w in P.items() if (v := simp(w)) != 0}

def add(*Ps):
    out = {}
    for P in Ps:
        for pq,v in P.items(): out[pq] = out.get(pq,0)+v
    return clean(out)

def scale(v,P):
    return {pq:v*w for pq,w in P.items()}

def mul(P,Q):
    out = {}
    for (p,q),v in P.items():
        for (r,s),w in Q.items():
            pq = (S.expand(p+r),S.expand(q+s))
            out[pq] = out.get(pq,0)+v*w
    return clean(out)

def harm(j,kind):
    return {(n+j,S.Integer(0)): S.Rational(1,2) if kind=='C' else 1/(2*I),
            (S.Integer(0),n+j): S.Rational(1,2) if kind=='C' else -1/(2*I)}

def D(P):
    return clean({(p,q):ds(v)+l*v-I*t*(p-q)*v for (p,q),v in P.items()})

def invlap(P):
    return clean({(p+1,q+1):v/(4*(p+1)*(q+1)) for (p,q),v in P.items()})

def lap(P):
    return clean({(p-1,q-1):4*p*q*v for (p,q),v in P.items() if p!=0 and q!=0})

XX={(S.Integer(1),S.Integer(0)):S.Rational(1,2),(S.Integer(0),S.Integer(1)):S.Rational(1,2)}
YY={(S.Integer(1),S.Integer(0)):1/(2*I),(S.Integer(0),S.Integer(1)):-1/(2*I)}
rho=add(scale(x,XX),scale(y,YY))
xi1=ds(x)-t*y
xi2=ds(y)+t*x
eta1=ds(xi1)-t*xi2
eta2=ds(xi2)+t*xi1
beta=add(scale(xi1,XX),scale(xi2,YY))
eta=add(scale(eta1,XX),scale(eta2,YY))
Kc=x*x+y*y
V0=k2+Kc/4

def L0(P): return add(D(D(P)),scale(V0,P))
def L1(P):
    return add(scale(2,mul(rho,D(D(P)))),scale(2,mul(beta,D(P))),
               scale(Kc/2,mul(rho,P)),scale(S.Rational(1,2),mul(eta,P)))
def L2(P):
    return add(scale(3,mul(mul(rho,rho),D(D(P)))),
               scale(6,mul(mul(rho,beta),D(P))),
               scale(3*Kc/4,mul(mul(rho,rho),P)),
               scale(S.Rational(3,2),mul(mul(rho,eta),P)),
               scale(S.Rational(5,4),mul(mul(beta,beta),P)))

def binom_small(p,j):
    return S.prod(p-r for r in range(j))/S.factorial(j)

@lru_cache(None)
def normal_taylor(p,q,j):
    return S.expand(I**j*sum((-1)**(j-r)*binom_small(p,r)*binom_small(q,j-r)
                             for r in range(j+1)))

def phase(p,q,wall):
    # Second ray is divided by sigma=(-1)^(n/2); i^(+n)=i^(-n)=sigma.
    return 1 if wall==1 else I**int(S.expand(p-q).subs(n,0))

def ray(P,wall):
    return simp(sum(v*phase(p,q,wall) for (p,q),v in P.items()))

u=S.Symbol('u')
walls={1:a*u+b*u**2+c*u**3+d*u**4,
       2:e*u+f*u**2+g*u**3+h*u**4}
gcoeff={(wall,j,degree):S.expand(walls[wall]**j).coeff(u,degree)
        for wall in (1,2) for j in range(1,5) for degree in range(1,5)}

def shift(P,increment,wall):
    # Coefficient at target total degree, with the unshifted ray omitted.
    return simp(sum(v*phase(p,q,wall)*normal_taylor(p,q,j)*gcoeff[wall,j,increment]
                    for (p,q),v in P.items() for j in range(1,increment+1)))

def shifts(tower,target,wall):
    return simp(sum(shift(P,target-offset,wall) for offset,P in tower.items() if offset<target))

checks=[]
def check(label,expr):
    value=simp(expr)
    checks.append((label,str(value)))
    print(label,':',value,flush=True)
    (OUT/'checks.txt').write_text('\n'.join(label+' = '+v for label,v in checks)+'\n')
    if value!=0: raise AssertionError(label)

def checkpoly(label,P):
    remainder=clean(P)
    check(label+' (every monomial coefficient)',S.Integer(len(remainder)))
    if remainder: raise AssertionError(str(remainder))

ell=-ds(t)/(2*t)-(n+1)*(b+f)/t
ell_sub={l:ell}
current=ell
for j in range(1,5):
    current=simp(ds(current))
    ell_sub[jets['l'][j]]=current

def impose(v): return simp(v.subs(ell_sub,simultaneous=True))

tower={0:harm(0,'H')}
P1=add(scale(-shifts(tower,1,1),harm(1,'C')),
       scale(-shifts(tower,1,2),harm(1,'H')))
tower[1]=P1
checkpoly('W1 full harmonic',add(P1,scale(n,add(scale(a,harm(1,'C')),scale(e,harm(1,'H'))))))
print('W1 reconstructed',flush=True)

F2=scale(-1,L0(tower[0]))
T2=invlap(F2)
first_residual=shifts(tower,2,1)+shifts(tower,2,2)+ray(T2,1)+ray(T2,2)
check('first row normalization',first_residual-n/(n+1)*(t*l+ds(t)/2+(n+1)*(b+f)))
P2=add(T2,scale(-shifts(tower,2,1)-ray(T2,1),harm(2,'C')))
tower[2]=P2
check('W2 second boundary after transport',impose(ray(P2,2)+shifts({0:tower[0],1:P1},2,2)))
print('W2 reconstructed',flush=True)

F3=scale(-1,add(L0(P1),L1(tower[0])))
T3=invlap(F3)
P3=add(T3,scale(-shifts(tower,3,1)-ray(T3,1),harm(3,'C')),
       scale(shifts(tower,3,2)+ray(T3,2),harm(3,'H')))
tower[3]=P3
checkpoly('W3 PDE',add(lap(P3),scale(-1,F3)))
check('W3 wall1',ray(P3,1)+shifts({j:P for j,P in tower.items() if j<3},3,1))
check('W3 wall2',ray(P3,2)+shifts({j:P for j,P in tower.items() if j<3},3,2))
print('W3 reconstructed with full V0 W1',flush=True)

F4=scale(-1,add(L0(P2),L1(P1),L2(tower[0])))
T4=invlap(F4)
boundary=simp(shifts(tower,4,1)-shifts(tower,4,2))
bulk=simp(ray(T4,1)-ray(T4,2))
raw=simp((boundary+bulk)/n)
(OUT/'independent_unconstrained_residual.txt').write_text(str(raw)+'\n')
print('W4 raw reconstructed; imposing first transport',flush=True)
Fn=impose(raw)
(OUT/'independent_constrained_residual.txt').write_text(str(Fn)+'\n')

# Comparison formulas transcribed from the frozen manuscript only at this point.
delta=b+f
v=(f-b)/2
ell0=-ds(t)/(2*t)
Vstar=V0-t*t-ds(ds(t))/(2*t)+3*ds(t)**2/(4*t*t)
def J(z): return ds(ds(z))-2*ds(t)*ds(z)/t+(Kc-9*t*t-2*ds(ds(t))/t+3*ds(t)**2/t**2)*z
Sc=x*xi2+y*xi1
Ec=x*xi1-y*xi2
Tc=x*eta2+y*eta1
Gminus=x*y*(ds(ell0)+ell0**2-t*t)+Sc*ell0+t*Ec+Kc*x*y/4+Tc/4+5*xi1*xi2/12
R=(v/2-a*e)*Vstar+(-a*J(x)+e*J(y))/8+3*t*(a*ds(y)+e*ds(x))/4-ds(t)*(a*y+e*x)/8+Gminus/4
B=2*(a*g+e*c)+(-2*a*e+3*v)*(a*a+e*e)-delta*(a*a-e*e)/2+t*(a*ds(a)-e*ds(e))-a*e*t*t-ds(a)*ds(e)-t*(ds(a)*y+ds(e)*x)-3*delta*(a*y+e*x)-delta*(x*x-y*y)-t*t*x*y/2+(delta**2/t**2)*(-2*a*e-a*x+e*y+v+x*y/2)+(delta/t)*(-2*ds(a*e)-ds(a)*x+ds(e)*y+ds(v))+v*t*t
V=ds(a*e)/t+(ds(a)*x-ds(e)*y)/(2*t)+(ds(b)-ds(f))/(4*t)+(delta/t**2)*(2*a*e+a*x-e*y+(b-f)/2-x*y/2)+3*(a*y+e*x)/2+(x*x-y*y)/2
L=delta*(a*a-e*e)+t*(a*ds(a)-e*ds(e))
Sder=t*ds(V)+2*delta*V
N=(n+1)*(n+3)
expected=d-h+n*L+B+R/(n+1)+(Sder-R)/(n+3)
check('ALL n full independent identity',Fn-expected)

poly=simp(N*(Fn-(d-h)))
poly=S.Poly(S.expand(poly),n)
check('degree greater than three absent',S.Integer(max(poly.degree()-3,0)))
for j,coef in enumerate((3*B+2*R+Sder,3*L+4*B+Sder,4*L+B,L)):
    check('polynomial coefficient n^'+str(j),poly.nth(j)-coef)

# The weighted derivative is represented after division by w, w'/w=2delta/t.
check('weighted n term primitive',L/t-(ds((a*a-e*e)/2)+2*delta/t*(a*a-e*e)/2))
check('weighted residue sum primitive',Sder/t-(ds(V)+2*delta*V/t))
check('n=2 specialization is regular',Fn.subs(n,2)-expected.subs(n,2))
check('normalization c times factor',((n+2)*(n+4)*t/(n+3))*(n*(n+3)/(n+2))-n*(n+4)*t)

print('ALL CHECKS COMPLETE: degree remains symbolic; no sampled-n inference.',flush=True)
