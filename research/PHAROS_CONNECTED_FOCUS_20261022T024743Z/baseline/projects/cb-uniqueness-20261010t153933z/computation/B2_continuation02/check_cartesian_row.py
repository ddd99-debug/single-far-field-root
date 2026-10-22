#!/usr/bin/env python3
"""Independent Cartesian finite-jet check. Run only by pharos compute.
This checks the complete recurrence at n=2,4,6 with nonzero varying lower
jets; it is not a physical geometry realization or a search for roots.
"""
import sympy as S
from pathlib import Path
out=Path(__file__).resolve().parent
s,X,Y,z=S.symbols('s X Y z')
tau=2+3*s+5*s*s
x=1+2*s-3*s*s; y=-2+s+4*s*s
a=1+2*s+3*s*s; e=-1+3*s-s*s
b=2+s+5*s*s; f=-3+2*s-4*s*s
c=4-s; g=-2+3*s; d1=1+2*s; d2=5-2*s
fwall=[a*z*z+b*z**3+c*z**4+d1*z**5,
       e*z*z+f*z**3+g*z**4+d2*z**5]
k=S.Integer(3); K=x*x+y*y; rho=x*X+y*Y
def cut(P,order):
    return S.expand(sum(v*s**power[0] for power,v in S.Poly(S.expand(P),s).terms() if power[0]<=order))
def H(j):return S.expand(((X+S.I*Y)**j-(X-S.I*Y)**j)/(2*S.I))
def C(j):return S.expand(((X+S.I*Y)**j+(X-S.I*Y)**j)/2)
def J(P):return S.expand(-Y*S.diff(P,X)+X*S.diff(P,Y))
def D(P):return S.expand(S.diff(P,s)-tau*J(P))
beta=D(rho); dbeta=D(beta); V0=k*k+K/4
def L0(P):return S.expand(D(D(P))+V0*P)
def L1(P):return S.expand(2*rho*D(D(P))+2*beta*D(P)+(K*rho+dbeta)*P/2)
def L2(P):return S.expand(3*rho*rho*D(D(P))+6*rho*beta*D(P)+(3*K*rho*rho/4+3*rho*dbeta/2+5*beta*beta/4)*P)
def ray(P,i):return S.expand(P.subs({X:1-i,Y:i}))
def normal(P,i,order):
    return S.diff(P,Y,order) if i==0 else (-1)**order*S.diff(P,X,order)
def target(parts,j,i,order):
    total=0
    for degree,P in parts.items():
        gap=j-degree
        for r in range(1,min(degree,gap)+1):
            shift=S.expand((fwall[i]/z)**r).coeff(z,gap)
            total+=shift*ray(normal(P,i,r),i)/S.factorial(r)
    return -cut(total,order)
def inverse_lap(F,j):
    vals=[S.Integer(0)]*(j+1)
    poly=S.Poly(F,X,Y)
    for q in range(j-1):
        term=poly.coeff_monomial(X**(j-2-q)*Y**q)
        vals[q+2]=(term-(j-q)*(j-q-1)*vals[q])/((q+2)*(q+1))
    return S.expand(sum(vals[q]*X**(j-q)*Y**q for q in range(j+1)))
def project(F,r):
    answer=0
    for (i,j),coef in S.Poly(S.expand(H(r)*F),X,Y).terms():
        integral=S.gamma(S.Rational(i+1,2))*S.gamma(S.Rational(j+1,2))/(2*S.gamma(S.Rational(i+j+2,2)))
        answer+=coef*integral
    return S.simplify(answer)

raw=S.sympify((out/'evaluated_raw.txt').read_text())
components={row.split('=',1)[0]:S.sympify(row.split('=',1)[1]) for row in (out/'row_components.txt').read_text().splitlines()}
geo={'t':tau,'x':x,'y':y,'a':a,'e':e,'b':b,'f':f,'c':c,'g':g,'d1':d1,'d2':d2,'k':k}
values={key:val.subs(s,0) for key,val in geo.items()}
for key in ['t','x','y','a','e','b','f']:
    for q in [1,2,3]:values[key+str(q)]=S.diff(geo[key],s,q).subs(s,0)
reports=[]
for n in [2,4,6]:
    def predict(expr):
        return S.simplify(expr.subs({symbol:(n if str(symbol)=='n' else values[str(symbol)]) for symbol in expr.free_symbols}))
    ell=-S.diff(tau,s)/(2*tau)-(n+1)*(b+f)/tau
    ellpoly=S.series(ell,s,0,4).removeO()
    A=S.Integer(1)
    for q in range(4):A+=S.expand(ellpoly*A).coeff(s,q)*s**(q+1)/(q+1)
    parts={n:A*H(n)}
    j=n+1
    B0=target(parts,j,0,2); B1=target(parts,j,1,2)
    parts[j]=S.expand(B0*C(j)+B1*H(j)/ray(H(j),1))
    j=n+2
    forcing=cut(-L0(parts[n]),2)
    B0=target(parts,j,0,2); B1=target(parts,j,1,2)
    P=inverse_lap(forcing,j)+B0*C(j)
    # Fix the same periodic particular gauge by its first-ray normal value.
    pA=cut(-(S.diff(A,s,2)+(V0-n*n*tau*tau)*A)/(4*(n+1)),2)
    desired=n*pA
    P+=desired*H(j)/j
    assert S.expand(ray(P,1)-B1)==0
    parts[j]=cut(P,2)
    j=n+3
    forcing=(-L0(parts[n+1])-L1(parts[n])).subs(s,0)
    B0=target(parts,j,0,0); B1=target(parts,j,1,0)
    for name,actual in [('T1',B0),('T2',B1/(-1)**(n//2))]:
        print('DETAIL',n,name,actual,predict(components[name]),flush=True)
    P=inverse_lap(forcing,j)+B0*C(j)
    P+=(B1-ray(P,1))*H(j)/ray(H(j),1)
    assert S.expand(S.diff(P,X,2)+S.diff(P,Y,2)-forcing)==0
    parts[j]=S.expand(P)
    for name,actual in [('Z1',ray(normal(P,0,1),0)),('Z2',ray(normal(P,1,1),1)/(-1)**(n//2))]:
        print('DETAIL',n,name,actual,predict(components[name]),flush=True)
    j=n+4
    forcing=(-L0(parts[n+2])-L1(parts[n+1])-L2(parts[n])).subs(s,0)
    B0=target(parts,j,0,0); B1=target(parts,j,1,0)
    residual=project(forcing,j)-j*(B0-(-1)**(j//2)*B1)
    for name,actual in [('Sigma',-B0+(-1)**(j//2)*B1),('Fproj_normalized',project(forcing,j)/(n*j))]:
        print('DETAIL',n,name,actual,predict(components[name]),flush=True)
    actual=S.simplify(residual/(n*j))
    subs={symbol:(n if str(symbol)=='n' else values[str(symbol)]) for symbol in raw.free_symbols}
    expected=raw.subs(subs)
    difference=S.simplify(actual-expected)
    report=f'n={n}: Cartesian={actual}; closed formula={expected}; difference={difference}'
    print(report,flush=True);reports.append(report)
    assert difference==0
(out/'cartesian_check_results.txt').write_text('\n'.join(reports)+'\n')
