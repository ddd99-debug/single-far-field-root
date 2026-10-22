"""Concrete check: for symbolic general n, do the complete fifth/sixth
wall-jet contributions derived by hand reduce to the printed second-row
coefficients, for each of the two exact third angles? This is an algebra
check only, never a physical/root search or a replacement for proof.
Run ONLY with pharos compute, DEFAULT tier. All output stays here.
"""
from pathlib import Path
import sympy as S

n = S.symbols('n', integer=True, positive=True)
z = S.sqrt(3)/2
b1,b2,c1,c2,u1,u2,v1,v2 = S.symbols('b1 b2 c1 c2 u1 u2 v1 v2')
du1,du2,ddu1,ddu2 = S.symbols('du1 du2 ddu1 ddu2')
t,dt,V,A,A1,A2 = S.symbols('tau dtau V0 A A1 A2')
out = ['B1 continuation03: symbolic general-n high-wall-jet check',
       'This is check evidence, not native verification or proof.']
for ep in (-1,1):
    co = -S.Rational(ep,2)
    def r(x,y):
        return (co*x-y)/z, (x-co*y)/z
    r1,r2 = r(b1,b2)
    s1,s2 = -ep*(u2+u1/2)/z, ep*(u1+u2/2)/z
    N,M = n+4,n+5
    h1,h2 = N*b1*s1+(n+1)*u1*r1, N*b2*s2+(n+1)*u2*r2
    rh1,rh2 = r(h1,h2)
    t1,t2 = -n*c1-n*(n+1)*b1*r1, -n*c2-n*(n+1)*b2*r2
    T1,T2 = -ep*(t2+t1/2)/z, ep*(t1+t2/2)/z
    J = A2+(V-n*n*t*t)*A
    Z = n*(2*t*A1+dt*A)
    de,su = u2-u1,u2+u1
    dep,sup,depp = du2-du1,du2+du1,ddu2-ddu1
    bulk = (de*A2+2*dep*A1+depp*A+(V-N*N*t*t)*de*A)/(4*M)
    bulk += ep*N*z*(2*t*(su*A1+sup*A)+dt*su*A)/(2*M)
    wall = -M*(b2*rh2-b1*rh1)*A+N*(c2*s2-c1*s1)*A
    wall += (n+1)*M*(b2*b2*u2-b1*b1*u1)*A
    wall += -de*J/(4*(n+1))+(n+2)*(u2*T2-u1*T1)*A/n
    wall += -ep*z*(n+2)*su*Z/(2*n*(n+1))
    au = -de/((n+1)*M)
    bu = dep/(2*M)-2*ep*z*(n+3)*t*su/((n+1)*M)
    cu = depp/(4*M)-(V+(n*n+6*n+4)*t*t)*de/((n+1)*M)
    cu += ep*z*N*t*sup/M-ep*z*(n+3)*dt*su/((n+1)*M)
    cu += 2*(c2*s2-c1*s1)+12*(b1*r1*s1-b2*r2*s2)
    residual = S.factor(bulk+wall-(au*A2+bu*A1+cu*A))
    assert residual == 0, residual
    rv1,rv2 = r(v1,v2)
    vfull = -(n+5)*(b2*rv2-b1*rv1)+(n+1)*(v2*r2-v1*r1)
    vres = S.simplify(S.factor(vfull+4*(v2*r2-v1*r1)))
    assert vres == 0, vres
    x = u1*(r1*r1-b1*b1)-u2*(r2*r2-b2*b2)
    y = b1*r1*s1-b2*r2*s2
    assert S.simplify(S.factor(y+x/2)) == 0
    out.append(f'epsilon={ep}: fifth-jet operator identity = 0; sixth-jet identity = 0; b^2u cancellation = 0')
out.append('PASS: n remained a positive integer symbol throughout; no degree table or numerical roots.')
Path(__file__).with_suffix('.txt').write_text('\n'.join(out)+'\n')
