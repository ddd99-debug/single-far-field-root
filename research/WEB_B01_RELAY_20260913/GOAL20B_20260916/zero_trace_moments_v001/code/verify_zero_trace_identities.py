#!/usr/bin/env python3
"""Finite exact implementation regressions, NOT independent PDE verification."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,random

def run(out):
    checks=[]
    def eq(name,x,y):
        if x!=y:raise AssertionError(name)
        checks.append(name)
    rng=random.Random(2026091603)
    def f():return F(rng.randint(-19,19),rng.randint(1,17))
    # All variables are real coefficient components, not pointwise real parts on a complex contour.
    for n in range(64):
        alpha=-F(rng.randint(1,15),17);v=F(1,10);u=f();uc=f();beta=f();P=f();chi=f()
        br=f();bi=f();tr=f();ti=f();m=f();ms=f();gp=f();gs=f();du=f()
        d=(br-u*bi/v)/alpha
        if d==0:continue
        hc=alpha*v+beta*v*(uc-u)*P
        K=(hc*bi/v+chi*gp)/d;Ks=(hc*bi/v+chi*gs)/d
        Vp=(tr-u*ti/v)/alpha
        G=hc*ti/v-K*Vp+(K/alpha-beta*v*P)*m*du
        Gs=hc*ti/v-Ks*Vp+(Ks/alpha-beta*v*P)*ms*du
        eq('full_zero_order_delta_'+str(n),G-Gs,-(K-Ks)*(Vp-m*du/alpha)+(Ks/alpha-beta*v*P)*(m-ms)*du)
        Q=bi/v-beta*P*d
        eq('retained_source_cancellation_'+str(n),Ks/alpha-beta*v*P,beta*beta*v*(uc-u)/alpha*P*P+hc*Q/(alpha*d)+chi*gs/(alpha*d))
    def mul(p,q):
        r={}
        for k,a in p.items():
            for l,b in q.items():r[k+l]=r.get(k+l,F(0))+a*b
        return {k:v for k,v in r.items() if v}
    for n in range(32):
        B=F(15+n,3);P={3:F(5,16)*B**3,1:F(3,16)*B,-1:F(3,16)/B,-3:F(5,16)/B**3}
        P2=mul(P,P);p={k:f() for k in range(1,13)};W={k:f() for k in range(-8,25)}
        h=mul(P2,W);lhs=sum(p[k]*h.get(k,F(0)) for k in p)
        q={}
        for k,a in p.items():
            for j,c in P2.items():q[k-j]=q.get(k-j,F(0))+a*c
        eq('source_convolution_including_negative_modes_'+str(n),lhs,sum(a*W.get(k,F(0)) for k,a in q.items()))
    def tails(N,t):
        p=t**N
        return [p/(1-t),p*(F(N)/(1-t)+t/(1-t)**2),p*(F(N*N)/(1-t)+2*N*t/(1-t)**2+t*(1+t)/(1-t)**3)]
    for N in [0,1,24,128,256]:
        for t in [F(1,10),F(1,9),F(1,3)]:
            a=tails(N,t);b=tails(N+19,t)
            for k in range(3):eq(f'infinite_moment_tail_{N}_{t}_{k}',a[k],sum(F(n)**k*t**n for n in range(N,N+19))+b[k])
    # P_n derivative identity gives its entire real-interval derivative bound.
    Ps=[[F(1)],[F(0),F(1)]]
    for n in range(1,24):
        q=[F(0)]*(n+2)
        for k,x in enumerate(Ps[n]):q[k+1]+=(2*n+1)*x/(n+1)
        for k,x in enumerate(Ps[n-1]):q[k]-=n*x/(n+1)
        Ps.append(q)
    for n in range(1,25):
        derivative=[(k+1)*Ps[n][k+1] for k in range(n)]
        expand=[F(0)]*n
        for j in range(n-1,-1,-2):
            for k,x in enumerate(Ps[j]):expand[k]+=(2*j+1)*x
        eq('P_derivative_polynomial_'+str(n),derivative,expand)
        eq('P_derivative_coefficient_sum_'+str(n),sum(2*j+1 for j in range(n-1,-1,-2)),F(n*(n+1),2))
    dfm=1;dfp=1
    for n in range(128):
        if n:
            dfm*=2*n-1;dfp*=2*n+1
        eq('addition_theorem_factorial_cancellation_'+str(n),F((2*n+1)*dfm,dfp),F(1))
    # Algebraic stationary RHS difference, without assuming the trial solves the high equation.
    for n in range(64):
        E=[f() for _ in range(5)];D=[[f() for _ in range(3)] for _ in range(5)]
        Ds=[[f() for _ in range(3)] for _ in range(5)];rhs=[f() for _ in range(5)];rs=[f() for _ in range(5)]
        xf=[f() for _ in range(3)]
        q=sum(E[i]*(rhs[i]-sum(D[i][j]*xf[j] for j in range(3))) for i in range(5))
        qs=sum(E[i]*(rs[i]-sum(Ds[i][j]*xf[j] for j in range(3))) for i in range(5))
        delta=sum(E[i]*(rhs[i]-rs[i]-sum((D[i][j]-Ds[i][j])*xf[j] for j in range(3))) for i in range(5))
        eq('stationary_rhs_full_trial_'+str(n),q-qs,delta)
    out.mkdir(parents=True,exist_ok=True)
    obj={'scope':'finite exact rational regressions only; no PDE/all-tail or independent audit claim','checks':checks,'count':len(checks),'all_passed':True,'local_RH_action':'NONE'}
    (out/'identities.json').write_text(json.dumps(obj,indent=2)+'\n')
    print('EXACT_FINITE_REGRESSIONS',len(checks),'PASSED; NOT_INDEPENDENT_PDE_AUDIT')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();run(a.out)
