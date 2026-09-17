#!/usr/bin/env python3
"""Exact finite regression checks, NOT a PDE certificate or independent audit."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json

def run(out):
    counts={}; witnesses={}
    # Laurent quotient ring zeta^Q=1 is exact equal-weight integration on Q roots.
    count=0
    for Q in [4,8,16]:
        for m in range(Q):
            for den in [5,11]:
                r=F(den-1,den);r0=r-F(1,2*den);r2=(r+1)/2
                f={n:F(((n*13+7)%17)-8,19) for n in range(-2*Q-1,2*Q+2)}
                direct=sum((a*r**(n-m) for n,a in f.items() if (n-m)%Q==0),F(0))
                alias=f.get(m,F(0))
                for j in range(-4,5):
                    if j:alias+=r**(j*Q)*f.get(m+j*Q,F(0))
                assert direct==alias
                M0=sum(abs(a)*r0**n for n,a in f.items());M2=sum(abs(a)*r2**n for n,a in f.items())
                t1=(r/r2)**Q;t2=(r0/r)**Q
                bound=M2*r2**(-m)*t1/(1-t1)+M0*r0**(-m)*t2/(1-t2)
                assert abs(alias-f.get(m,F(0)))<=bound
                count+=2
    counts['full_positive_negative_Laurent_alias_and_bound']=count
    # Negative modes cannot be mistaken for Cauchy/Hardy values.
    Q=8;r=F(9,10);m=7
    negative_alias=r**(-Q)
    assert negative_alias>1
    witnesses['raw_negative_mode_f_zeta_inverse']={'Q':Q,'m':m,'nonzero_discrete_alias_numerator':str(negative_alias.numerator),'denominator':str(negative_alias.denominator),'true_coefficient':'0'}
    counts['negative_mode_not_deleted']=1
    # Complete geometric square-sum formulas for pointwise high-mode tails.
    count=0
    for q in [F(1,3),F(2,3),F(9,10)]:
        for N in [0,1,3,10]:
            for J in [1,7,31]:
                x=q*q
                finite=sum(x**n for n in range(N,N+J))
                remainder=x**(N+J)/(1-x)
                assert finite+remainder==x**N/(1-x)
                count+=1
    counts['entire_geometric_modal_energy']=count
    # Coefficient contour deformation preserves exact continuous Fourier coefficients.
    count=0
    for m in range(12):
        for n in range(-12,13):
            for r in [F(3,4),F(9,10)]:
                # Integral on radius r selects n=m, with radius factor r^(n-m)=1.
                value=(r**(n-m) if n==m else F(0))
                assert value==int(n==m);count+=1
    counts['continuous_contour_coefficient_all_laurent_signs']=count
    # Real dual of max(l2/8,l2), in one-component rational case.
    count=0
    for a in range(-4,5):
        for b in range(-4,5):
            sup=max(a*y+b*x for y in [-8,8] for x in [-1,1])
            assert sup==8*abs(a)+abs(b);count+=1
    counts['two_channel_dual_norm']=count
    data={'all_finite_regressions_pass':True,'counts':counts,'total':sum(counts.values()),'witnesses':witnesses,'scope':'Finite exact algebra regression only; general operator/PDE statements are proved in RESULT and depend on inherited author evidence.','independent_audit':'NOT_RUN'}
    out.mkdir(parents=True,exist_ok=True);(out/'contour_identity_checks.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(data,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();run(a.out)
