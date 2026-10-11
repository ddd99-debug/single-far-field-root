"""Finite symbolic audit of a written all-n derivation, not a proof.

Question: do the full polynomial residuals at n+6 equal the displayed
background, free-amplitude, and fifth-wall coupling formulas?
Run only through pharos compute, default tier.
"""
import json
from pathlib import Path
import sympy as s

x, y = s.symbols('X Y')
kap, lam, mu, K, a, d1, d2 = s.symbols('kappa lambda mu K a d1 d2', real=True)
T = x*x+y*y
zeta = s.sqrt(3)/2

def H(j):
    return s.expand(((x+s.I*y)**j-(x-s.I*y)**j)/(2*s.I))

def C(j):
    return s.expand(((x+s.I*y)**j+(x-s.I*y)**j)/2)

def inv(poly, degree):
    f=s.Poly(s.expand(poly), x,y)
    cc=[s.S.Zero]*(degree+1)
    for ell in range(degree-1):
        ff=f.coeff_monomial(x**(degree-2-ell)*y**ell)
        cc[ell+2]=(ff-(degree-ell)*(degree-ell-1)*cc[ell])/((ell+2)*(ell+1))
    return s.Add(*[cc[ell]*x**(degree-ell)*y**ell for ell in range(degree+1)])

def value(poly, co, si):
    return s.expand(poly).subs({x:co,y:si}, simultaneous=True)

def ray_res(poly, n, eta, sigma):
    return s.factor(value(poly,-eta/s.Integer(2),zeta)-sigma*value(poly,1,0))

def zero(expr):
    return s.factor(expr)==0

results=[]
for n in [3,6,9]:
    for eta in [-1,1]:
        sigma=(-1)**(n//3) if eta==-1 else 1
        D=kap*zeta*lam/(8*(n+1)*(n+2))
        a2=D+eta*a
        J=K+lam
        P3=-kap*lam*(T*H(n+1)/(4*(n+2))+T*T*H(n-1)/(8*(n+1)))-n*a*C(n+3)
        Q4=J**2*T*T*H(n)/(32*(n+1)*(n+2))-3*kap**2*lam*(T*H(n+2)/(16*(n+3))+T*T*H(n)/(16*(n+2))+T**3*H(n-2)/(48*(n+1)))-kap**2*lam*n*H(n+4)/(8*(n+1)*(n+3))
        p2=-J*T*H(n)/(4*(n+1))
        F0=-J*Q4-2*kap*lam*x*P3-3*kap**2*lam*x*x*p2-5*kap**4*lam*x**4*H(n)
        resP=ray_res(inv(F0,n+6),n,eta,sigma)
        t1=-kap*lam*n*(3*n+5)/(8*(n+1)*(n+2))
        boundary=sigma*(-n*(d2-d1)+(a+eta*a2/2)*t1)
        residual=boundary-resP
        cp2=3*kap**2*lam*J/(16*(n+3))+kap**2*lam**2/(4*(n+2))+3*kap**2*lam*J/(16*(n+1))-5*kap**4*lam/4
        cm2=kap**2*lam*J/(4*(n+1))+kap**2*lam**2/(8*(n+1))-5*kap**4*lam/4
        cp4=kap**2*lam*J*n/(8*(n+1)*(n+3))-5*kap**4*lam/16
        cm4=-5*kap**4*lam/16
        ZZ=-cp2/(8*(n+4))+cm2/(16*(n+2))+cp4/(4*(n+5))-cm4/(20*(n+1))
        claimed=sigma*(-n*(d2-d1)+(a+eta*a2/2)*t1-eta*zeta*ZZ+3*kap*lam*n*a*(3*n+13)/(16*(n+4)*(n+5)))
        Bp=inv(-2*kap*mu*x*H(n+3),n+6)
        Bres=-(n+3)*eta*sigma*D-ray_res(Bp,n,eta,sigma)
        Bclaimed=eta*sigma*(n+3)*kap*zeta/(8*(n+4)*(n+5))*(mu-8*(n+4)*(n+5)*D/(kap*zeta))
        g1,g2=s.symbols('g1 g2')
        delta4=-n*(g1*C(n+4)+(g2+g1/2)*H(n+4)/(eta*zeta))
        gp=inv(-(K+mu)*delta4,n+6)
        gres=n*sigma*(g2-g1)*J/(4*(n+1))-ray_res(gp,n,eta,sigma)
        gclaimed=n*sigma*(g2-g1)/4*(J/(n+1)-(K+mu)/(n+5))
        row={
            'n':n,'eta':eta,
            'Q4_wall1':zero(value(Q4,1,0)),
            'Q4_wall2':zero(value(Q4,-eta/s.Integer(2),zeta)),
            'Q4_PDE':zero(s.diff(Q4,x,2)+s.diff(Q4,y,2)-(J**2*T*H(n)/(4*(n+1))-3*kap**2*lam*x*x*H(n))),
            'background_residual':zero(residual-claimed),
            'B_residual':zero(Bres-Bclaimed),
            'g_residual':zero(gres-gclaimed),
        }
        results.append(row)
        print(json.dumps(row),flush=True)

out={'status':'finite_symbolic_check_only','all_checks_pass':all(all(v for k,v in row.items() if k not in ['n','eta']) for row in results),'results':results}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
assert out['all_checks_pass']

# Exact rational simplification to aid the written all-n calculation.
nn=s.symbols('n', integer=True, positive=True)
JJ=K+lam
cp2=3*kap**2*lam*JJ/(16*(nn+3))+kap**2*lam**2/(4*(nn+2))+3*kap**2*lam*JJ/(16*(nn+1))-5*kap**4*lam/4
cm2=kap**2*lam*JJ/(4*(nn+1))+kap**2*lam**2/(8*(nn+1))-5*kap**4*lam/4
cp4=kap**2*lam*JJ*nn/(8*(nn+1)*(nn+3))-5*kap**4*lam/16
cm4=-5*kap**4*lam/16
ZZ=s.factor(-cp2/(8*(nn+4))+cm2/(16*(nn+2))+cp4/(4*(nn+5))-cm4/(20*(nn+1)))
print('Z =',s.factor(ZZ),flush=True)
aa=s.factor(-kap*lam*nn*(3*nn+5)*s.Rational(3,2)/(8*(nn+1)*(nn+2))+3*kap*lam*nn*(3*nn+13)/(16*(nn+4)*(nn+5)))
print('a1 coefficient of normalized residual =',aa,flush=True)
