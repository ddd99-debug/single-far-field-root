"""Exact finite algebra diagnostics for the conditional QTAIL composition.

No special-function numerical data, model call or interval inverse rerun.
Gaussian rational polynomial identities are checked against direct sources.
These finite diagnostics do not prove provisional B17 or infinite estimates.
"""
from fractions import Fraction as F
from math import factorial, comb
import hashlib
import json
from pathlib import Path

ZERO=(F(0),F(0))
ONE=(F(1),F(0))
I=(F(0),F(1))
def z(x=0,y=0): return (F(x),F(y))
def za(a,b): return (a[0]+b[0],a[1]+b[1])
def zn(a): return (-a[0],-a[1])
def zm(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def zc(a): return (a[0],-a[1])
def zp(a,n):
    r=ONE
    for _ in range(n): r=zm(r,a)
    return r
def clean(p):
    p=list(p)
    while len(p)>1 and p[-1]==ZERO: p.pop()
    return p or [ZERO]
def add(p,q):
    return clean([za(p[n] if n<len(p) else ZERO,q[n] if n<len(q) else ZERO) for n in range(max(len(p),len(q)))])
def scale(p,a): return clean([zm(v,a) for v in p])
def sub(p,q): return add(p,scale(q,z(-1)))
def mul(p,q):
    r=[ZERO]*(len(p)+len(q)-1)
    for n,a in enumerate(p):
        for m,b in enumerate(q): r[n+m]=za(r[n+m],zm(a,b))
    return clean(r)
def deriv(p,k=1):
    for _ in range(k): p=clean([zm(z(n),p[n]) for n in range(1,len(p))])
    return p
def star(p): return [zc(v) for v in p]
def eval_scaled(p,a): return clean([zm(v,zp(a,n)) for n,v in enumerate(p)])
def reflect(p): return eval_scaled(p,z(-1))
def even(p): return scale(add(p,reflect(p)),z(F(1,2)))
def ev(p): return add(p,reflect(p))
def legendre(l):
    p=[ZERO]*(l+1)
    for s in range(l//2+1):
        n=l-2*s
        p[n]=z(F((-1)**s*factorial(2*l-2*s),2**l*factorial(s)*factorial(l-s)*factorial(n)))
    return clean(p)
def transform(vals):
    r=[ZERO]
    for l,a in enumerate(vals):
        sl=scale(eval_scaled(legendre(l),I),zp(z(0,-1),l))
        r=add(r,scale(sl,z(a)))
    return r
def actual_source(u,v,d,t,ar):
    ee=[ZERO]; bb=[ZERO]
    for l in range(len(u)):
        phase=zp(z(0,-1),l)
        ee=add(ee,scale(deriv(legendre(l),2),zm(phase,z(u[l],v[l]))))
        bb=add(bb,scale(legendre(l),zm(phase,z(d[l],t[l]))))
    gg=scale(sub(mul(star(ee),bb),mul(ee,star(bb))),z(0,-1/F(ar)))
    return even(eval_scaled(gg,I))
def product_source(u,v,d,t,ar):
    return scale(ev(sub(mul(reflect(deriv(v,2)),d),mul(deriv(u,2),reflect(t)))),z(1/F(ar)))
def exact_spectral(p,symbol):
    rem=clean(p); out=[ZERO]
    while rem!=[ZERO]:
        n=len(rem)-1; l=n+1
        sl=scale(eval_scaled(legendre(l),I),zp(z(0,-1),l))
        basis=deriv(sl)
        lead=basis[-1][0]
        assert basis[-1][1]==0 and lead!=0
        coeff=(rem[-1][0]/lead,rem[-1][1]/lead)
        term=scale(basis,coeff)
        rem=sub(rem,term)
        out=add(out,scale(term,z(symbol(l))))
    return out
def bary(p,symbol):
    out=[ZERO]*len(p)
    for nn,cc in enumerate(p):
        for jj in range(nn//2+1):
            n=nn-2*jj
            nodes=[(n+2*h+1)*(n+2*h+2) for h in range(jj+1)]
            dd=F(0)
            for h,node in enumerate(nodes):
                den=1
                for k,node2 in enumerate(nodes):
                    if k!=h: den*=node-node2
                dd+=F(symbol(n+2*h+1),den)
            out[n]=za(out[n],zm(cc,z(F(factorial(nn),factorial(n))*dd)))
    return clean(out)

def main():
    counts={'direct_conjugate_phase_and_even_average':0,
            'actual_comparison_first_radiation_identity':0,
            'all_finite_Q_newton_vs_diagonalization':0,
            'Borel_shift_factorial_identity':0,
            'doublefactorial_order_bound':0}
    dig=hashlib.sha256()
    for seed in range(1,21):
        degree=2+seed%7
        values=[]
        for block in range(6):
            values.append([F(((seed+3)*(l+1)*(block+2))%23-11,1+(l+block)%5) for l in range(degree+1)])
        ua,va,da,ta,u0,d0=values
        ua[0]=ua[1]=va[0]=va[1]=F(0)
        ar=F((-1)**seed*(seed+1),seed+2)
        ut,vt,dt,tt,uc,dc=[transform(vv) for vv in values]
        direct=actual_source(ua,va,da,ta,ar)
        actual=product_source(ut,vt,dt,tt,ar)
        assert direct==actual
        counts['direct_conjugate_phase_and_even_average']+=1
        v1=scale(vt,z(F(2,7))); t1=scale(tt,z(F(-3,5)))
        comparison=product_source(uc,vt,dc,tt,ar)
        explicit=product_source(uc,v1,dc,t1,ar)
        h3=scale(ev(sub(mul(reflect(deriv(vt,2)),sub(dt,dc)),mul(deriv(sub(ut,uc),2),reflect(tt)))),z(1/ar))
        m7=product_source(uc,sub(vt,v1),dc,sub(tt,t1),ar)
        assert actual==add(explicit,add(m7,h3))
        assert comparison==add(explicit,m7)
        counts['actual_comparison_first_radiation_identity']+=2
        # Independently diagonalize in all degrees of the derivative basis.
        sym=lambda l:F((l+seed)**2+3,2*l+1)
        for pp in [actual,comparison,explicit,h3,m7]:
            assert exact_spectral(pp,sym)==bary(pp,sym)
            counts['all_finite_Q_newton_vs_diagonalization']+=1
        assert exact_spectral(actual,sym)==add(exact_spectral(explicit,sym),add(exact_spectral(m7,sym),exact_spectral(h3,sym)))
        counts['actual_comparison_first_radiation_identity']+=1
        dig.update(repr((direct,actual,h3,m7)).encode())
    # Coefficient identity underlying B(e^(bw)w^m)=m!/(zeta-b)^(m+1).
    for m in range(16):
        for q in range(16):
            assert F(factorial(m+q),factorial(q))==factorial(m)*comb(m+q,m)
            counts['Borel_shift_factorial_identity']+=1
    for l in range(1,201):
        odd=factorial(2*l)//(2**l*factorial(l))
        assert F(1,odd*odd*(2*l+1))<=F(2*l+1,4**l*factorial(l)**2)
        counts['doublefactorial_order_bound']+=1
    output={'classification':'EXACT_FINITE_ALGEBRA_DIAGNOSTIC_ONLY',
            'counts':counts,'total_exact_checks':sum(counts.values()),
            'polynomial_identity_digest':dig.hexdigest(),
            'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'scope':'No infinite Borel asymptotic, M02 rerun, QTAIL exclusion or provisional B17 acceptance is certified by these finite checks.'}
    print(json.dumps(output,indent=2)+'\n',end='')

if __name__=='__main__': main()
