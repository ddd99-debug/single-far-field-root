"""Exact rational enclosure of the full unit-ball far field at complex angles.
Only standard library. Finite sums are completed by the proved all-mode tail.
The all-mode inequalities are proved in P.md, not inferred from this run.
"""
from fractions import Fraction as F
from math import factorial, isqrt
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
import json,pathlib

def trig_interval(kind,n=50):
    # alternating series through m=n; true value between this and next sum
    s=sum((F((-1)**m,factorial(2*m+(kind=='sin'))) for m in range(n+1)),F(0))
    t=F((-1)**(n+1),factorial(2*(n+1)+(kind=='sin')))
    return min(s,s+t),max(s,s+t)
def dec(x,upper=False):
    with localcontext() as c:
        c.prec=35; c.rounding=ROUND_CEILING if upper else ROUND_FLOOR
        return str(Decimal(x.numerator)/Decimal(x.denominator))
def j_interval(l):
    odd=1
    for r in range(1,2*l+2,2): odd*=r
    term=F(1); s=term
    for m in range(1,61):
        term *= F(-1,2*m*(2*l+2*m+1)); s+=term
    nxt=term*F(-1,2*61*(2*l+2*61+1))
    return min(s,s+nxt)/odd,max(s,s+nxt)/odd
sinlo,sinhi=trig_interval('sin'); coslo,coshi=trig_interval('cos')
assert sinlo>F(5,6) and sinhi<1 and coslo>F(1,2) and coshi<1
records=[]
for t in [2,8,32,128,512]:
    N=3*isqrt(2*t+1)+35
    X=2*t+1
    Y=[(coslo,coshi),(coslo+sinlo,coshi+sinhi)] # -y_l(1)
    for l in range(1,N):
        Y.append(((2*l+1)*Y[-1][0]-Y[-2][1],(2*l+1)*Y[-1][1]-Y[-2][0]))
    P=[F(1),F(t)]
    for l in range(1,N): P.append(((2*l+1)*t*P[-1]-l*P[-2])/(l+1))
    rlo=rhi=ilo=ihi=F(0)
    for l in range(N+1):
        jl,jh=j_interval(l); yl,yh=Y[l]
        assert jl>0 and yl>0 and P[l]>0
        dlo=jl*jl+yl*yl; dhi=jh*jh+yh*yh
        rlo+=(2*l+1)*jl*yl/dhi*P[l]
        rhi+=(2*l+1)*jh*yh/dlo*P[l]
        ilo+=(2*l+1)*jl*jl/dhi*P[l]
        ihi+=(2*l+1)*jh*jh/dlo*P[l]
    rho=F(3*X,2*(2*N+3)**2)
    assert rho<1
    first=F((2*N+3)*X**(N+1),factorial(2*N+2))
    tail=2*first/(1-rho)
    rhi+=tail; ihi+=tail
    with localcontext() as c:
        c.prec=35
        mid=Decimal((rlo+rhi).numerator)/Decimal((rlo+rhi).denominator)/2
        scaled_log=str(mid.ln()/Decimal(t).sqrt())
    records.append({'t':t,'N':N,'minus_real_A_interval':[dec(rlo),dec(rhi,True)],'imag_A_interval':[dec(ilo),dec(ihi,True)],'absolute_complex_tail_bound':dec(tail,True),'scaled_log_minus_real_diagnostic':scaled_log})
out={'normalization':'k=a=1,c=0, incident exp(i x dot d), A=(i) sum (2l+1) j_l(1)/h_l(1) P_l(t)',
     'method':'exact Fraction arithmetic, alternating trigonometric/Bessel enclosures, full factorial tail',
     'limitations':'Decimal interval endpoints rounded outward; positive tail rounded upward. Scaled logs are diagnostic, not certificates. No obstacle pair or finite-mode replacement.',
     'trig_bounds':{'sin_lower_gt_5_over_6':True,'cos_lower_gt_half':True},'records':records}
p=pathlib.Path(__file__).resolve().parent
(p/'growth_certificate.json').write_text(json.dumps(out,indent=2),encoding='utf8')
print(json.dumps(out,indent=2))
