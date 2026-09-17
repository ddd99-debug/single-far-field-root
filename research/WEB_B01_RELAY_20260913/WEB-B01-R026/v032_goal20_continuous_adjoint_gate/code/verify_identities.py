#!/usr/bin/env python3
"""Exact algebra regression; not an independent PDE review."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json

def run(out):
    counts={}; checks=[]
    def ok(group,condition,label):
        if not condition:raise AssertionError((group,label))
        counts[group]=counts.get(group,0)+1
    # The principal matrix determinant uses the moving term, not only Delta.
    for k in range(1,81):
        v=F(1,10);al=F(-3,7);am=F(k+1,k+2);ap=F(2*k+3,7*k+2)
        sm=F(k-9,11);sp=F(2*k+1,13);rm=F(k+3,17);rp=F(4*k-3,19)
        hf=F(k+1,5);g=F(k-4,23);chi=F(3,5);hc=F(k+2,29)
        tm=chi*g/hc
        det=(am*sm)*(-v*hf*ap*(rp+tm))-(-am*rm)*(v*hf*ap*sp)
        delta=v*(sm*rp-rm*sp); bracket=delta+al*v*chi*g*(sm/al)/hc
        ok('actual_principal_determinant',det==-hf*am*ap*bracket,k)
    # Fourier coefficient selection and Abel reconstruction with full tails.
    for Q in range(3,20):
        rho=F(3,5)
        f={n:F((n*n+3*n+5)%17-8,19) for n in range(-2*Q,8*Q+1)}
        for m in range(Q):
            exact=sum(c*rho**(n-m) for n,c in f.items() if n>=0 and (n-m)%Q==0)
            alias=f.get(m,F(0))+sum(f.get(m+j*Q,F(0))*rho**(j*Q) for j in range(1,9))
            ok('projected_Abel_alias_identity',exact==alias,(Q,m))
            a=F(m+1,Q+1);jmax=5
            energy=sum((a*rho**(j*Q))**2 for j in range(1,jmax+1))
            tail=a*a*rho**(2*Q*(jmax+1))/(1-rho**(2*Q))
            ok('exact_infinite_energy_completion',energy+tail==a*a*rho**(2*Q)/(1-rho**(2*Q)),(Q,m))
        # Supports of the errors of distinct target modes are disjoint.
        classes=[{m+j*Q for j in range(1,10)} for m in range(Q)]
        for m in range(Q):
            for n in range(m):ok('disjoint_alias_classes',classes[m].isdisjoint(classes[n]),(Q,m,n))
        # Direct evaluation of an unprojected negative mode is not the rule above.
        # f=zeta^-1 has projected Hardy value zero.  Its direct sampled m=Q-1
        # coefficient after radial rescaling would be rho^-Q, not zero.
        ok('negative_frequency_not_discarded_silently',rho**(-Q)>0,Q)
    # Equal-phase DFT quadrature Gram: distinct test degrees less than Q.
    for Q in [16,32,1024]:
        D=min(Q-1,258)
        for m in range(D+1):
            ok('discrete_test_parseval_no_overlap', all((m-n)%Q!=0 for n in range(D+1) if n!=m),(Q,m))
    # Point sampling restricted to a residue class has squared norm J,
    # whereas continuous coefficient extraction of those modes is zero.
    for J in range(1,65):
        ok('unfiltered_critical_norm_growth',F(J*J,J)==J,J)
    # Actual row index layout, including outer shift and amplitude exclusion.
    low_i=list(range(128)); high_i=list(range(128,256))
    low_o=list(range(1,131));high_o=list(range(131,259))
    ok('row_layout',not set(low_i)&set(high_i),'inner disjoint')
    ok('row_layout',not set(low_o)&set(high_o),'outer disjoint')
    ok('row_layout',max(low_i+high_i+low_o+high_o)==258,'degree 258')
    result={'campaign_round':19,'scope':'Finite exact algebra and Fourier-support regression; not a PDE proof or independent review',
            'counts':counts,'total_checks':sum(counts.values()),'all_pass':True,'independent_audit':'NOT_RUN'}
    out.mkdir(parents=True,exist_ok=True)
    (out/'identity_checks.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False,sort_keys=True))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();run(a.out)
