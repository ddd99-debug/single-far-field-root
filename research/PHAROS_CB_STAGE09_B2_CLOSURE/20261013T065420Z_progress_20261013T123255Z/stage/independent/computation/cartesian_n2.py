#!/usr/bin/env python3
"""Explicit Cartesian n=2 audit, retaining all monomial collisions.
Default pharos compute only. Reads only this session's own row arrays.
"""
from pathlib import Path
import sympy as S
import json,time
OUT=Path(__file__).resolve().parent
I=S.I;n=S.Symbol('n',integer=True,positive=True);k2=S.Symbol('k2',real=True)
names=['x','y','tau','a','b','c','d1','e','f','g','d2','ell','zeta']
J={nm:[S.Symbol(nm if j==0 else nm+str(j),real=True) for j in range(6)] for nm in names}
loc={str(v):v for seq in J.values() for v in seq};loc.update(n=n,k2=k2,omega=S.Symbol('omega',real=True))
x,y,tau,a,b,c,d1,e,f,g,d2,ell,zeta=[J[z][0] for z in names]
varmap={v:J[nm][j+1] for nm in names for j,v in enumerate(J[nm][:-1])}
X,Y,t=S.symbols('X Y t',real=True)
def cl(q):return S.cancel(S.expand(q))
def ds(q):return S.expand(sum(S.diff(q,v)*varmap[v] for v in q.free_symbols if v in varmap))
def D(q):return cl(ds(q)+ell*q-tau*(X*S.diff(q,Y)-Y*S.diff(q,X)))
def lap(q):return S.diff(q,X,2)+S.diff(q,Y,2)
K=x*x+y*y;V0=k2+K/4;u=x*X+y*Y
xi1=ds(x)-tau*y;xi2=ds(y)+tau*x
eta1=ds(xi1)-tau*xi2;eta2=ds(xi2)+tau*xi1
q=xi1*X+xi2*Y;r=eta1*X+eta2*Y
L0=lambda p:cl(D(D(p))+V0*p)
L1=lambda p:cl(2*u*D(D(p))+2*q*D(p)+(K*u/2+r/2)*p)
L2=lambda p:cl(3*u*u*D(D(p))+6*u*q*D(p)+(3*K*u*u/4+3*u*r/2+5*q*q/4)*p)
rows=json.loads((OUT/'rows_general_n.json').read_text())['rows'];P=[];denominators=[]
for row in rows:
    half=0
    for term in row['terms']:
        p=2+int(term['z_exponent'].split('+')[1]);bb=term['zbar_exponent']
        rawcoeff=S.sympify(term['coefficient'],locals=loc)
        denominators.append(S.fraction(S.cancel(rawcoeff))[1])
        coeff=rawcoeff.subs(n,2)
        half+=coeff*(X+I*Y)**p*(X-I*Y)**bb
    P.append(cl(half+S.conjugate(half)))
print('Cartesian polynomials formed',flush=True)
checks={}
for j in range(5):
    rr=lap(P[j])
    if j>=2:rr+=L0(P[j-2])
    if j>=3:rr+=L1(P[j-3])
    if j>=4:rr+=L2(P[j-4])
    checks['PDE_degree_'+str(j)]=cl(rr)==0
    assert checks['PDE_degree_'+str(j)]
    print('PDE row',j,'zero',flush=True)
ellsub={ell:-ds(tau)/(2*tau)-3*(b+f)/tau}
for j in range(1,5):ellsub[J['ell'][j]]=cl(ds(ellsub[J['ell'][j-1]]))
fg=[a*t*t+b*t**3+c*t**4+d1*t**5,e*t*t+f*t**3+g*t**4+d2*t**5]
powers=[[S.Poly(S.expand(graph**j),t) for j in range(4)] for graph in fg]
wall=[[S.Integer(0)]*7 for _ in range(2)]
for pp in P:
    for (px,py),coef in S.Poly(pp,X,Y).terms():
        if py<=3:
            for deg in range(px+2*py,7):wall[0][deg]+=coef*powers[0][py].coeff_monomial(t**(deg-px))
        if px<=3:
            for deg in range(py+2*px,7):wall[1][deg]+=(-1)**px*coef*powers[1][px].coeff_monomial(t**(deg-py))
for side in range(2):
    for deg in range(2,7):
        wall[side][deg]=cl(wall[side][deg].subs(ellsub))
        if side==1 and deg==6:continue
        checks['wall'+str(side+1)+'_degree'+str(deg)]=wall[side][deg]==0
        assert wall[side][deg]==0
F2=S.sympify((OUT/'density_derived.txt').read_text(),locals=loc).subs(n,2)
expected=S.Rational(4,5)*(tau*ds(zeta)+2*(b+f)*zeta)+2*F2
checks['wall2_degree6_forcing']=cl(wall[1][6]-expected)==0
assert checks['wall2_degree6_forcing']
checks['all_general_n_denominators_nonzero_at_2']=all(S.simplify(den.subs(n,2))!=0 for den in denominators)
assert checks['all_general_n_denominators_nonzero_at_2']
(OUT/'cartesian_n2_checks.json').write_text(json.dumps(checks,indent=2))
(OUT/'cartesian_n2_rows.txt').write_text('\n\n'.join('P'+str(j)+'/A = '+str(pp) for j,pp in enumerate(P)))
print('Both Cartesian wall substitutions and full forcing: True',flush=True)
print('All checks passed:',all(checks.values()),flush=True)
