#!/usr/bin/env python3
"""Second, compact all-n derivation from hand-written finite row formulas.
Run only with pharos compute. Uses own earlier density solely at comparison.
"""
from pathlib import Path
import sympy as S
import json,time
OUT=Path(__file__).resolve().parent
I=S.I;n=S.Symbol('n',integer=True,positive=True);k2=S.Symbol('k2',real=True)
names=['x','y','tau','a','b','c','d1','e','f','g','d2','ell','zeta']
J={nm:[S.Symbol(nm if j==0 else nm+str(j),real=True) for j in range(6)] for nm in names}
locals0={str(v):v for seq in J.values() for v in seq};locals0.update(n=n,k2=k2)
x,y,tau,a,b,c,d1,e,f,g,d2,ell,zeta=[J[z][0] for z in names]
varmap={v:J[nm][j+1] for nm in names for j,v in enumerate(J[nm][:-1])}
def ds(q):return S.expand(sum(S.diff(q,v)*varmap[v] for v in q.free_symbols if v in varmap))
def cl(q):return S.cancel(S.expand(q))
def re(q):return S.expand(q).as_real_imag()[0]
def im(q):return S.expand(q).as_real_imag()[1]
def D(m,q):return cl(ds(q)+(ell-I*m*tau)*q)
K=x*x+y*y;V0=k2+K/4;delta=b+f;v=(f-b)/2
xi1=ds(x)-tau*y;xi2=ds(y)+tau*x
eta1=ds(xi1)-tau*xi2;eta2=ds(xi2)+tau*xi1
up=(x-I*y)/2;um=(x+I*y)/2;qp=(xi1-I*xi2)/2;qm=(xi1+I*xi2)/2
rp=(eta1-I*eta2)/2;rm=(eta1+I*eta2)/2
def H(m,q):return cl(D(m,D(m,q))+V0*q)
def M(u,qq,r,m,q):return cl(2*u*D(m,D(m,q))+2*qq*D(m,q)+(K*u/2+r/2)*q)
def N(u,qq,r,m,q):return cl(3*u*u*D(m,D(m,q))+6*u*qq*D(m,q)+(3*K*u*u/4+3*u*r/2+5*qq*qq/4)*q)
c00=-I/2;c10=-n*(a-I*e)/2
c21=cl(-H(n,c00)/(4*(n+1)))
c20=n*((n+1)*a*e+v)/2-I*zeta/2
c31=cl(-(H(n+1,c10)+M(up,qp,rp,n,c00))/(4*(n+2)))
c32=cl(-M(um,qm,rm,n,c00)/(8*(n+1)))
pnorm=-(ell**2+ds(ell)+V0-n*n*tau*tau)/(4*(n+1))
C3=n*(n*n+3*n-1)/3
W3x=n*c+C3*a**3-n*(n+1)*e*b+a*(n+2)*zeta+n*a*pnorm
W3y=n*g+C3*e**3+n*(n+1)*a*f-e*(n+2)*zeta+n*e*pnorm
c30=cl(-(W3x+2*re(c31+c32))/2-I*(W3y-2*im(c31-c32))/2)
c41=cl(-(H(n+2,c20)+M(up,qp,rp,n+1,c10)+N(up,qp,rp,n,c00))/(4*(n+3)))
c43=cl(-N(um,qm,rm,n,c00)/(12*(n+1)))
bn3=n*(n-1)*(n-2)/6;bm2=(n+1)*n/2;bm3=(n+1)*n*(n-1)/6
W4x=n*d1-3*bn3*a*a*b+2*re(c10*(I*(n+1)*c-2*bm2*a*b-I*bm3*a**3)+c20*(I*(n+2)*b-(n+2)*(n+1)*a*a/2)+c21*(I*n*b-(n*n-n-2)*a*a/2)+I*a*((n+3)*c30+(n+1)*c31+(n-1)*c32))
W4y=n*d2-3*bn3*e*e*f+2*re(I*c10*(I*(n+1)*g-2*bm2*e*f-I*bm3*e**3)-c20*(I*(n+2)*f-(n+2)*(n+1)*e*e/2)+c21*(I*n*f-(n*n-n-2)*e*e/2)+e*((n+3)*c30-(n+1)*c31+(n-1)*c32))
r4=cl(W4y-W4x-4*re(c41+c43))
ellsub={ell:-ds(tau)/(2*tau)-(n+1)*delta/tau}
for j in range(1,5):ellsub[J['ell'][j]]=cl(ds(ellsub[J['ell'][j-1]]))
F=cl((-(r4+(n+2)/(n+3)*(tau*ds(zeta)+2*delta*zeta))/n).subs(ellsub))
old=S.sympify((OUT/'density_derived.txt').read_text(),locals=locals0)
assert cl(F-old)==0
candidate=S.sympify((OUT/'density_candidate.txt').read_text(),locals=locals0)
Q0=tau*(a*a-e*e)/2
Q1=ds(a*e)+(ds(a)*x-ds(e)*y)/2-ds(v)/2+delta/tau*(2*a*e+a*x-e*y-v-x*y/2)+tau*(3*(a*y+e*x)+x*x-y*y)/2
def W(q):return cl(ds(q)+(2*delta/tau-ds(tau)/tau)*q)
assert cl(F-candidate-W(n*Q0+Q1/(n+3)))==0
# Algebraic coefficient proof after clearing only the n denominators.
Fpoly=S.Poly(cl((n+1)*(n+3)*F),n)
assert Fpoly.degree()==3
# Derive R and E independently from the candidate rational function in n.
R=S.simplify(S.limit((n+1)*(n+3)*candidate,n,-1)/2)
E=S.simplify(S.limit(candidate,n,S.oo))
MM=W(Q0);NN=W(Q1)
expected={3:MM,2:4*MM+E,1:3*MM+4*E+NN,0:3*E+NN+2*R}
cert=[]
for power in range(3,-1,-1):
    raw=cl(Fpoly.coeff_monomial(n**power));res=cl(raw-expected[power]);assert res==0
    cert.append({'n_power':power,'coefficient_derived':str(raw),'identified_expression':{3:'M',2:'4M+E',1:'3M+4E+N',0:'3E+N+2R'}[power],'zero_remainder':str(res),'expanded_monomial_count':len(S.Poly(S.fraction(raw)[0],*sorted((raw.free_symbols-{tau}),key=str)).terms())})
(OUT/'all_n_coefficient_certificate.json').write_text(json.dumps({'n_degree':3,'identity':'(n+1)(n+3)F_n = n^3 M+n^2(4M+E)+n(3M+4E+N)+(3E+N+2R)','M':'W(Q0)','N':'W(Q1)','E':'d1-d2+Bgeom','W':'D_s+2delta/tau-tau1/tau','coefficients':cert,'all_remainders_zero':True},indent=2))
(OUT/'compact_F.txt').write_text(str(F)+'\n')
(OUT/'compact_W3_W4.json').write_text(json.dumps({key:str(val) for key,val in {'W3x':W3x,'W3y':W3y,'W4x':cl(W4x),'W4y':cl(W4y),'c30':c30,'c31':c31,'c32':c32,'c41':c41,'c43':c43}.items()},indent=2))
print('Independent compact rows equal general row array: True',flush=True)
print('General-n weighted derivative identity: True',flush=True)
print('Polynomial n degree:',Fpoly.degree(),flush=True)
print('Coefficient zero checks:',[(c['n_power'],c['zero_remainder'],c['expanded_monomial_count']) for c in cert],flush=True)
