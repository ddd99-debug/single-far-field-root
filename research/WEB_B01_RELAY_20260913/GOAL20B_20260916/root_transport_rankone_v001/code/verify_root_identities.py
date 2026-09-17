#!/usr/bin/env python3
"""Exact finite algebra regressions, not a PDE or independent audit."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,math,random

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);a=ap.parse_args();out=a.out.resolve()
    if out.exists() and any(out.iterdir()):raise ValueError('fresh output directory required')
    out.mkdir(parents=True,exist_ok=True);n=0;groups={}
    def check(group,x,y):
        nonlocal n
        if x!=y:raise AssertionError((group,x,y))
        n+=1;groups[group]=groups.get(group,0)+1
    rng=random.Random(8260917)
    def q():return F(rng.randint(-9,9),rng.randint(1,11))
    for j in range(200):
        w=F(rng.randint(12,25),10);r=F(rng.randint(5,12),2);k=1+j%19;S=(w-1/w)/2;xp=S/w;Rm=q();Rw=xp*Rm
        H,Hm,Hd,Hdm=[q() for _ in range(4)];m,mr,mrr,mm,mrm=[q() for _ in range(5)]
        ell,ellr,ellm,p,pr=[q() for _ in range(5)];u1=q();alpha=F(-7,13);d=F(rng.randint(2,12),7);dr=q()
        A=H*ell+Hd*m;Ar=H*ellr+Hd*mr;Am=Hm*ell+H*ellm+Hdm*m+Hd*mm
        J=p-m*u1/alpha;Jr=pr-mr*u1/alpha
        gr=H*mr;gm=Hm*m+H*mm;grr=H*mrr;gmr=Hm*mr+H*mrm
        c=gr/d;cr=grr/d-gr*dr/d**2;e=gm/d;er=gmr/d-gm*dr/d**2
        if r-S*Rm==0:continue
        chi=S/(r-S*Rm)
        raw=(A-c*J-chi*(e+c*Rm)*J)*(1-S*Rm/r)
        reduced=A-c*J-S/r*(A*Rm+e*J)
        check('complete_moving_jacobian_cancellation',raw,reduced)
        Lr=(k*r**(k-1)*(A-c*J)+r**k*(Ar-cr*J-c*Jr)-S*((k-1)*r**(k-2)*(A*Rm+e*J)+r**(k-1)*(Ar*Rm+er*J+e*Jr)))/w**(k+1)
        total_derivative=-k*r**(k-1)*A/w**(k+1)+((k-1)*r**(k-2)*A+r**(k-1)*Ar)*Rw/w**k+r**(k-1)*Am*xp/w**k
        kernel=Ar-cr*J-c*Jr-k*c*J/r+S/r*(Am-er*J-e*Jr)-(k-1)*S*e*J/r**2
        check('root_variation_no_Rprime_or_gapprime',Lr+total_derivative,r**k*kernel/w**(k+1))
        g=H*m
        Lgr=(k*r**(k-1)*g+r**k*gr-S*((k-1)*r**(k-2)*g+r**(k-1)*gr)*Rm)/w**(k+1)
        dg=-k*r**(k-1)*g/w**(k+1)+((k-1)*r**(k-2)*g+r**(k-1)*gr)*Rw/w**k+r**(k-1)*gm*xp/w**k
        check('stationary_rhs_phase_variation',Lgr+dg,r**k*(gr+S*gm/r)/w**(k+1))
        beta=F(5,7);v=F(1,10);P=q();Pmu=q();f3=q();f3r=q();rest=q();restr=q()
        m=beta*f3*P+rest;mr=beta*f3r*P+restr
        p=beta*f3*P/alpha;pr=beta*f3r*P/alpha
        check('entire_auxiliary_source_J_cancellation',p-m/alpha,-rest/alpha)
        check('entire_auxiliary_source_Jr_cancellation',pr-mr/alpha,-restr/alpha)
        Hd=-beta*v*P*u1
        check('rank_one_extraction_keeps_f3prime_remainder',Hd*mr+beta**2*v*P**2*u1,Hd*(mr-beta*P))
    for k in range(1,65):
        r=F(7,3);s=F((-1)**k*(k+1),1000)
        integral=sum(F(math.comb(k,j),j+1)*r**(k-j)*s**(j+1) for j in range(k+1))
        check('exact_rank_one_primitive_no_division_by_gap',integral,((r+s)**(k+1)-r**(k+1))/(k+1))
        check('zero_gap_primitive',((r+0)**(k+1)-r**(k+1))/(k+1),0)
    # Finite Laurent integration by parts with negative powers retained.
    def coeffprod(a,b,k):return sum(v*b.get(k-i,F(0)) for i,v in a.items())
    def der(a):return {i-1:i*v for i,v in a.items() if i and v}
    for j in range(100):
        aa={i:q() for i in range(-7,8)};bb={i:q() for i in range(-5,6)}
        check('full_Laurent_integration_by_parts',coeffprod(der(aa),bb,-1),-coeffprod(aa,der(bb),-1))
    # Required orientation of the connected chain and the existing source coordinate.
    for j in range(100):
        phys,src,g,tab,nu,E=[q() for _ in range(6)];g=src+nu+E
        check('rankone_adjusted_telescope_sign',phys-g+nu,phys-src-E)
        check('rankone_vanishes_on_zero_dotu',nu*0,0)
        if 1-nu!=0:check('scalar_rankone_unit_requires_nonzero_denominator',(1-nu)*(1+nu/(1-nu)),1)
    o=dict(scope='EXACT_FINITE_ALGEBRA_ONLY',checks=n,groups=groups,all_passed=True,independent_audit='NOT_RUN',full_PDE_or_root_transfer_acceptance=False,rankone_column_numerically_evaluated=False)
    (out/'identity_checks.json').write_text(json.dumps(o,indent=2)+'\n');print('EXACT_FINITE_CHECKS',n);print('ALL_FINITE_IDENTITIES_PASS; NOT_AN_INDEPENDENT_PDE_AUDIT')
if __name__=='__main__':main()
