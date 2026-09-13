from pathlib import Path
from fractions import Fraction as F
from math import factorial
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def add(*ps):
    out={}
    for q in ps:
        for m,c in q.items():out[m]=out.get(m,F(0))+c
    return {m:c for m,c in out.items() if c}
def scale(q,c):return {m:F(c)*v for m,v in q.items() if c*v}
def mul(a,b):
    out={}
    for x,c in a.items():
        for y,d in b.items():
            m=tuple(x[i]+y[i] for i in range(3))
            out[m]=out.get(m,F(0))+c*d
    return {m:c for m,c in out.items() if c}
def diff(a,i):
    out={}
    for m,c in a.items():
        if m[i]:
            n=list(m);n[i]-=1;out[tuple(n)]=c*m[i]
    return out
def sq(a):return mul(a,a)
def ex(a,n):return {(j,0,0):F(a)**j/factorial(j) for j in range(n+1)}
one={(0,0,0):F(1)};mu={(0,1,0):F(1)};eps={(0,0,1):F(1)}
om=add(one,scale(sq(mu),-1))
r=ex(1,3);r2=ex(2,3)
P=add(r,scale(mul(mul(eps,r2),mu),2))
Z=add(mul(r,mu),mul(mul(eps,r2),add(scale(sq(mu),2),scale(one,-1))))
Ps=diff(P,0);Pm=diff(P,1);Zs=diff(Z,0);Zm=diff(Z,1)
A=add(mul(om,Pm),scale(mul(mu,P),-1))
Jr2=add(ex(2,6),scale(mul(mul(eps,mu),ex(3,6)),4),scale(mul(sq(eps),ex(4,6)),4))
gss=add(mul(om,sq(Ps)),sq(Zs))
gsm=add(mul(Ps,A),mul(Zs,Zm))
gmm_num=add(sq(A),mul(om,sq(Zm)))
dt=add(mul(Zs,A),scale(mul(mul(Ps,Zm),om),-1))
tests={'gss_minus_r2J':add(gss,scale(Jr2,-1)),
       'gs_mu':gsm,
       '(1-mu2)gmm_minus_r2J':add(gmm_num,scale(Jr2,-1)),
       'Dtilde_plus_r2J':add(dt,Jr2)}
out={}
for name,q in tests.items():
    order=min((m[0] for m in q),default=None)
    out[name]={'first_s_order':order,'leading_coefficients':[{'mu_power':m[1],'epsilon_power':m[2],'coefficient':str(c)} for m,c in sorted(q.items()) if m[0]==order]}
assert out['gss_minus_r2J']['first_s_order']>=3
assert out['gs_mu']['first_s_order']>=3
assert out['(1-mu2)gmm_minus_r2J']['first_s_order']>=4
assert out['Dtilde_plus_r2J']['first_s_order']>=3
out={'arithmetic':'exact Fraction polynomial in s,mu,epsilon','geometry':'Phi(w)=w+epsilon w^2; cubic radial boundary jets','checks':out,'scope':'Covariant metric numerator check only; no global complex elliptic estimate, nonlinear inverse or physical two-wall solution claimed.'}
(p/'jet.json').write_bytes(json.dumps(out,indent=2).encode())
(p/'TOOL_ERR.md').write_bytes(b'# Tool availability observation\nThe existing prescribed interpreter was tested with import sympy and returned ModuleNotFoundError: No module named sympy, exit1. Nothing was installed or replaced. jet.py uses only the installed standard library and exact Fraction polynomial arithmetic for the stated geometric diagnostic. This is not an original-problem obstruction.\n')
print(json.dumps(out))

