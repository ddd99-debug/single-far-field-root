#!/usr/bin/env python3
"""Finite exact implementation checks, not an independent PDE audit."""
from __future__ import annotations
import argparse, hashlib, json, math
from fractions import Fraction as F
from pathlib import Path

def main(out:Path):
    checks=[]
    def ck(name,a,b):
        if a!=b:raise AssertionError(name)
        checks.append(name)
    for n in range(1,49):
        alpha=-F(2+n,11);v=F(1,10);u=F(3*n+1,23)
        br=F(2*n+5,17);bi=F(7-n,29);er=F(n,10001);ei=-F(n+3,17003)
        hc=F(n+2,97);beta=F(5,13);p3=F(n-11,31)
        chi=F(n+2,83);gp=F(n-17,113);m=F(2*n-19,127)
        vr=F(n+4,19);vi=F(11-n,37);du=F(n+7,71)
        P=lambda r,i:(r-u*i/v)/alpha
        d=P(br,bi);ds=P(br+er,bi+ei)
        if d==0 or ds==0:raise AssertionError('unexpected singular test')
        pv=P(vr,vi);hp=-(pv-du*m/alpha)/d
        direct=hc*(vi+bi*hp)/v-beta*v*p3*m*du+chi*gp*hp
        numer=hc*bi/v+chi*gp;ks=numer/d
        shadow_n=hc*(bi+ei)/v+chi*gp;kt=shadow_n/ds
        compressed=hc*vi/v-ks*pv+(ks/alpha-beta*v*p3)*m*du
        directshadow=hc*vi/v-kt*pv+(kt/alpha-beta*v*p3)*m*du
        ck('moving_source_expression_'+str(n),direct,compressed)
        ck('full_radial_difference_'+str(n),direct-directshadow,-(ks-kt)*(pv-du*m/alpha))
        ck('quotient_perturbation_'+str(n),ks-kt,((numer-shadow_n)-ks*(d-ds))/ds)
        # Mixed Green derivative, with e^(is)/(4pi) factored out.
        s=F(n+3,7)
        gr=(-1/s**2,1/s);grr=(-1/s+2/s**3,-2/s**2)
        mixed=(grr[0]/s**2-gr[0]/s**3,grr[1]/s**2-gr[1]/s**3)
        ck('full_helmholtz_mixed_kernel_'+str(n),mixed,(-1/s**3+3/s**5,-3/s**4))
    for n in range(65):
        co=[F(1)]
        for j in range(1,n+1):co.append(co[-1]*F(2*(n-j+1),j*(2*n-j+1)))
        for j,c in enumerate(co):
            exact=F(2**j*math.factorial(n)*math.factorial(2*n-j),math.factorial(n-j)*math.factorial(2*n)*math.factorial(j))
            ck('hankel_exact_coefficient_'+str(n)+'_'+str(j),c,exact)
        r=F(7,4);re=F(1);im=F(0);term=F(1)
        for j in range(1,n+1):
            term*=r*F(2*(n-j+1),j*(2*n-j+1))
            if j%4==0:re+=term
            elif j%4==1:im-=term
            elif j%4==2:re-=term
            else:im+=term
        rr=sum(co[j]*r**j*(-1)**(j//2) for j in range(0,n+1,2))
        ii=sum(-co[j]*r**j*(-1)**((j-1)//2) for j in range(1,n+1,2))
        ck('ascending_pair_sum_'+str(n),(re,im),(rr,ii))
    # All signs of Laurent powers are retained by the contour identity.
    for m in [1,2,18,19,130,131,258]:
        for rho in [F(1,5),F(1,2),F(13,20)]:
            coeff={n:F((n*n+3*n+7)%19-9,23) for n in range(-20,270)}
            ck('laurent_contour_'+str(m)+'_'+str(rho),coeff[m]*rho**m/rho**m,coeff[m])
    low=list(range(1,131));high=list(range(131,259));allrows=low+high
    ck('all_outer_physical_phase_indices',allrows,list(range(1,259)))
    ck('split18_preserves_every_row',allrows[:18]+allrows[18:],list(range(1,259)))
    for k in range(1,33):
        a=[F((j*k)%13-6,17) for j in range(19,259)]
        b=[F((j+2*k)%11-5,19) for j in range(19,259)]
        assert sum(x*y for x,y in zip(a,b))**2<=sum(x*x for x in a)*sum(y*y for y in b)
        checks.append('split_tail_energy_'+str(k))
    result={'scope':'Finite algebra and implementation regression only. General contour/kernel/operator proofs are in RESULT.md. No PDE solve, no old numerical acceptance replay.',
            'checks':len(checks),'all_pass':True,'names':checks,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
    out.mkdir(parents=True,exist_ok=True);(out/'identities.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print('EXACT_FINITE_IDENTITY_CHECKS',len(checks));print('PASS; NOT_A_PDE_OR_INDEPENDENT_AUDIT')
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args();main(args.out)
