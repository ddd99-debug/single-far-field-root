"""W16 repair: generate explicit rational endpoint/residual certificate.

Numerical linear algebra only chooses coefficients. Exact Fraction
polynomial arithmetic proves the printed residual identities. The final
proof must include the coefficient tables and written inequalities.
"""
from fractions import Fraction as F
from math import lcm, factorial
import json
import mpmath as mp
import sympy as sp
from pathlib import Path

mp.mp.dps=65
N=160
RUNIT=10**30
z=sp.symbols('z')
den=1+z*z
C=(1-z*z)/den
Y=2*z/den
u=C*C
h=1+sp.Rational(89,24)*u**2-sp.Rational(81,40)*u**3
hp=-Y*(sp.Rational(89,6)*C**3-sp.Rational(243,20)*C**5)
p=sp.Rational(32,15)*Y*C**3*(27*u-20)
pp=sp.Rational(32,15)*u*(162*u**2-215*u+60)
fh=1+sp.Rational(89,2)*u-sp.Rational(931,8)*u**2+sp.Rational(567,8)*u**3
fp=-32*Y*C*(8-56*u+63*u*u)

def add(a,b):
    out=[F(0)]*max(len(a),len(b))
    for i,v in enumerate(a):out[i]+=v
    for i,v in enumerate(b):out[i]+=v
    return out
def scale(a,c):return [v*c for v in a]
def mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y/2
            out[abs(i-j)]+=x*y/2
    return out
def diff(a):
    out=[F(0)]*max(1,len(a)-1)
    for n,x in enumerate(a):
        for j in range(n-1,-1,-2):
            out[j]+=n*x*(1 if j==0 else 2)
    return out
def power(a,n):
    out=[F(1)]
    for _ in range(n):out=mul(out,a)
    return out
def mon_to_cheb(a):
    out=[F(0)]
    term=[F(1)]
    for x in a:
        out=add(out,scale(term,x))
        term=mul(term,[F(0),F(1)])
    return out
def poly_coeff(expr):
    pp=sp.Poly(sp.cancel(expr),z)
    return [F(pp.nth(i)) for i in range(pp.degree()+1)]
def mpf(x):return mp.mpf(x.numerator)/x.denominator
def evalmon(a,x):return mp.polyval([mpf(t) for t in reversed(a)],x)

D=[F(3,2),F(0),F(1,2)]
D2=power(D,2)
D10=power(D,10)
cases={}
for label,v,vp,f,eps in [('plus',h,hp,fh,sp.Rational(1,1000)),
                        ('minus',p,pp,fp,sp.Rational(9,100000))]:
    print('BEGIN',label,flush=True)
    H=1+eps*v
    xx=-H*C+eps*vp*Y
    yy=H*Y+eps*vp*C
    Q=sp.cancel(2*(15*xx-yy))
    A=sp.cancel((-15*C-Y)*C*C*(1+eps*f)*2/den)
    qm=poly_coeff(Q*den**7)
    am=poly_coeff(A*den**10)
    qmd=[(i+1)*qm[i+1] for i in range(len(qm)-1)]
    mat=mp.matrix(N+1,N+1)
    rhs=mp.matrix(N+1,1)
    for i in range(N+1):
        angle=mp.pi*i/N
        x=mp.cos(angle)
        d=1+x*x
        qp=(evalmon(qmd,x)*d-14*x*evalmon(qm,x))/d**8
        rhs[i]=evalmon(am,x)/d**10
        for n in range(N+1):
            tn=mp.cos(n*angle)
            if i==N//2:
                mat[i,n]=tn
            else:
                if n==0:td=mp.mpf(0)
                elif i==0:td=mp.mpf(n*n)
                elif i==N:td=mp.mpf((-1)**(n-1)*n*n)
                else:td=n*mp.sin(n*angle)/mp.sin(angle)
                mat[i,n]=td+qp*tn
        if i==N//2:rhs[i]=0
    coeff=mp.lu_solve(mat,rhs)
    rc=[int(mp.nint(t*RUNIT)) for t in coeff]
    rr=[F(t,RUNIT) for t in rc]
    qc=mon_to_cheb(qm)
    ac=mon_to_cheb(am)
    qdernum=add(mul(diff(qc),D),scale(mul([F(0),F(2)],qc),F(-7)))
    residual=add(ac,scale(add(mul(D10,diff(rr)),mul(mul(D2,qdernum),rr)),F(-1)))
    RDEN=1
    for a in residual:RDEN=lcm(RDEN,a.denominator)
    ri=[int(a*RDEN) for a in residual]
    norm=sum(abs(a) for a in residual)
    print('N',N,'residual_L1',mpf(norm),'degree',len(residual)-1,flush=True)
    print('endpoint sums',sum(rc),sum((-1)**i*t for i,t in enumerate(rc)),flush=True)
    print('R denominator',RUNIT,'residual denominator',RDEN,flush=True)
    cases[label]=dict(R=rc,Rden=RUNIT,residual=ri,residual_den=RDEN,
                     residual_abs_sum=sum(abs(t) for t in ri),
                     Q_num=[str(t) for t in qm],A_num=[str(t) for t in am],
                     R_at_plus_num=sum(rc),R_at_minus_num=sum((-1)**i*t for i,t in enumerate(rc)))
    print('END',label,flush=True)
out=Path(__file__).with_name('max2_W16_endpoint_certificate_v2.json')
out.write_text(json.dumps(cases,indent=2)+'\n')
print('CERTIFICATE_WRITTEN',out,flush=True)
# Endpoint diagnostic only; exact Taylor bounds will be written separately.
a=cases['plus'];b=cases['minus']
answer=(mp.mpf(a['R_at_plus_num'])*mp.exp(-mp.mpf(1001)/500)
        -mp.mpf(a['R_at_minus_num'])*mp.exp(mp.mpf(1001)/500)
        -mp.mpf(b['R_at_plus_num'])*mp.exp(-2)
        +mp.mpf(b['R_at_minus_num'])*mp.exp(2))/RUNIT
print('endpoint difference',mp.nstr(answer,50),flush=True)
