#!/usr/bin/env python3
"""Independent complex-Cartesian finite rows; all n is symbolic.
Run ONLY through pharos compute, default tier. No external math inputs.
A homogeneous polynomial is 2 Re sum c[a,b] z^(n+a) zbar^b.
We divide every coefficient by the nonzero real leading amplitude A.
Its logarithmic derivative ell is kept independent until the final row.
"""
from pathlib import Path
import sympy as S
import json, time
OUT=Path(__file__).resolve().parent
n=S.Symbol('n',integer=True,positive=True)
k2=S.Symbol('k2',real=True)
I=S.I
names=['x','y','tau','a','b','c','d1','e','f','g','d2','ell','zeta']
J={nm:[S.Symbol(nm if j==0 else nm+str(j),real=True) for j in range(6)] for nm in names}
varmap={v:J[nm][j+1] for nm in names for j,v in enumerate(J[nm][:-1])}
x,y,tau,a,b,c,d1,e,f,g,d2,ell,zeta=[J[z][0] for z in names]
x1,y1,tau1=J['x'][1],J['y'][1],J['tau'][1]
delta=b+f

def ds(expr):
    return S.expand(sum(S.diff(expr,v)*varmap[v] for v in expr.free_symbols if v in varmap))

def cl(expr): return S.cancel(S.expand(expr))
def re(expr): return S.expand(expr).as_real_imag()[0]
def add(*pp):
    rr={}
    for p in pp:
        for ab,v in p.items(): rr[ab]=rr.get(ab,0)+v
    return {ab:cl(v) for ab,v in rr.items() if v!=0}
def scale(p,c):return {ab:cl(c*v) for ab,v in p.items()}
def dop(p):
    return {ab:cl(ds(v)+(ell-I*tau*(n+ab[0]-ab[1]))*v) for ab,v in p.items()}
def mul_lin(p,plus,minus):
    rr={}
    for (aa,bb),v in p.items():
        rr[(aa+1,bb)]=rr.get((aa+1,bb),0)+plus*v
        rr[(aa,bb+1)]=rr.get((aa,bb+1),0)+minus*v
    return {ab:cl(v) for ab,v in rr.items()}
def lin(p,u,v): return mul_lin(p,(u-I*v)/2,(u+I*v)/2)
def invlap(p):
    return {(aa+1,bb+1):cl(v/(4*(n+aa+1)*(bb+1))) for (aa,bb),v in p.items()}
xi1=x1-tau*y;xi2=y1+tau*x
eta1=ds(xi1)-tau*xi2;eta2=ds(xi2)+tau*xi1
K=x*x+y*y;V0=k2+K/4

def L0(p):return add(dop(dop(p)),scale(p,V0))
def L1(p):
    return add(scale(lin(dop(dop(p)),x,y),2),scale(lin(dop(p),xi1,xi2),2),scale(lin(p,x,y),K/2),scale(lin(p,eta1,eta2),S.Rational(1,2)))
def L2(p):
    return add(scale(lin(lin(dop(dop(p)),x,y),x,y),3),scale(lin(lin(dop(p),xi1,xi2),x,y),6),scale(lin(lin(p,x,y),x,y),3*K/4),scale(lin(lin(p,eta1,eta2),x,y),S.Rational(3,2)),scale(lin(lin(p,xi1,xi2),xi1,xi2),S.Rational(5,4)))

def falling(p,j):
    rr=S.Integer(1)
    for k in range(j):rr*=p-k
    return rr/S.factorial(j)
def conv(v,w):
    return [S.expand(sum(v[j]*w[k-j] for j in range(k+1))) for k in range(5)]
def graph_powers(coefs):
    u=[S.Integer(0)]+list(coefs)
    powers=[[S.Integer(1),0,0,0,0]]
    for j in range(1,5):powers.append(conv(powers[-1],u))
    return powers
GP=[graph_powers([a,b,c,d1]),graph_powers([e,f,g,d2])]
def boundary(poly,order,wall):
    rr=0
    for (aa,bb),coef in poly.items():
        rem=order-aa-bb
        if rem<0:continue
        phase=1 if wall==0 else I**(aa-bb)
        zcoef=0
        for j in range(rem+1):
            uj=sum(falling(n+aa,l)*falling(bb,j-l)*I**l*(-I)**(j-l) for l in range(j+1))
            zcoef+=uj*GP[wall][j][rem]
        rr+=2*re(coef*phase*zcoef)
    return cl(rr)
def report(s): print(s,flush=True)
def out_expr(nm,expr):
    (OUT/(nm+'.txt')).write_text(str(expr)+'\n')
    report(nm+' ops='+str(S.count_ops(expr)))
def solve_harmonic(previous,part,order,free=None):
    r0=cl(sum(boundary(p,order,0) for p in previous)+boundary(part,order,0))
    r1=cl(sum(boundary(p,order,1) for p in previous)+boundary(part,order,1))
    if order%2:
        sig=(-1)**((order-1)//2)
        harm=-r0/2+I*r1/(2*sig)
        residual=S.Integer(0)
    else:
        sig=(-1)**(order//2)
        harm=-r0/2-I*(free if free is not None else 0)/2
        residual=cl(r1-sig*r0)
    return add(part,{(order,0):harm}),residual

start=time.time()
P0={(0,0):-I/2}
P1,_=solve_harmonic([P0],{},1)
P2,res2=solve_harmonic([P0,P1],scale(invlap(L0(P0)),-1),2,zeta)
report('P2 ready')
out_expr('residual2_ell',res2)
P3,_=solve_harmonic([P0,P1,P2],scale(invlap(add(L0(P1),L1(P0))),-1),3)
report('P3 ready')
P4part=scale(invlap(add(L0(P2),L1(P1),L2(P0))),-1)
P4,res4=solve_harmonic([P0,P1,P2,P3],P4part,4,S.Symbol('omega',real=True))
report('P4 ready')
out_expr('residual4_ell',res4)
ellval=-tau1/(2*tau)-(n+1)*delta/tau
ellsub={ell:ellval}
for j in range(1,5):ellsub[J['ell'][j]]=cl(ds(ellsub[J['ell'][j-1]]))
res2r=cl(res2.subs(ellsub))
res4r=cl(res4.subs(ellsub))
assert res2r==0
out_expr('residual4_reduced',res4r)
forced=cl(-(res4r+(n+2)/(n+3)*(tau*J['zeta'][1]+2*delta*zeta))/n)
assert not any(v in forced.free_symbols for v in J['zeta'])
out_expr('density_derived',forced)
ell0=-tau1/(2*tau)
Vstar=V0-tau**2-J['tau'][2]/(2*tau)+3*tau1**2/(4*tau**2)
def Jop(z):return ds(ds(z))-2*tau1/tau*ds(z)+(K-9*tau**2-2*J['tau'][2]/tau+3*tau1**2/tau**2)*z
Sv=x*xi2+y*xi1;Ev=x*xi1-y*xi2;T2=x*eta2+y*eta1
Gm=x*y*(ds(ell0)+ell0**2-tau**2)+Sv*ell0+tau*Ev+K*x*y/4+T2/4+5*xi1*xi2/12
v=(f-b)/2
R=(v/2-a*e)*Vstar+(-a*Jop(x)+e*Jop(y))/8+3*tau*(a*y1+e*x1)/4-tau1*(a*y+e*x)/8+Gm/4
Bg=2*(a*g+e*c)+(-2*a*e+3*v)*(a*a+e*e)-delta*(a*a-e*e)/2+tau*(a*J['a'][1]-e*J['e'][1])-a*e*tau**2-J['a'][1]*J['e'][1]-tau*(J['a'][1]*y+J['e'][1]*x)-3*delta*(a*y+e*x)-delta*(x*x-y*y)-tau**2*x*y/2+(delta**2/tau**2)*(-2*a*e-a*x+e*y+v+x*y/2)+(delta/tau)*(-2*ds(a*e)-J['a'][1]*x+J['e'][1]*y+ds(v))+v*tau**2
expected=d1-d2+Bg+2*R/((n+1)*(n+3))
difference=cl(forced-expected)
out_expr('density_candidate',cl(expected))
out_expr('density_difference',difference)
# Coefficient arrays are exact general-n formulas. Re+Im representation avoids ambiguity.
rows=[]
for j,p in enumerate([P0,P1,P2,P3,P4]):
    rows.append({'j':j,'terms':[{'z_exponent':'n+'+str(aa),'zbar_exponent':bb,'coefficient':str(vv)} for (aa,bb),vv in sorted(p.items())]})
(OUT/'rows_general_n.json').write_text(json.dumps({'representation':'P_j/A=2 Re sum coefficient*z^(n+a)*zbar^b; even n>=2; axis2 normalized by (-1)^(n/2)','rows':rows},indent=2))
(OUT/'symbolic_state.pydata').write_text(repr({'res2':str(res2),'res4':str(res4),'derived':str(forced),'difference':str(difference)}))
report('DONE seconds='+str(time.time()-start))
