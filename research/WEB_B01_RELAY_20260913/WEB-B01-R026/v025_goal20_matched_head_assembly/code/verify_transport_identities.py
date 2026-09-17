#!/usr/bin/env python3
"""Exact rational checks of new transport/paired-mode formulas.
Finite algebra tests accompany, not replace, the general proofs in RESULT.md.
"""
import argparse,json
from pathlib import Path
from fractions import Fraction as F

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
    args.out.mkdir(exist_ok=False,parents=True)
    checks=[]
    for n in range(1,65):
        w=F(n+3,n+1);R=F(n+7,5);Rp=F((-1)**n,13);h=F(n,7);gprime=F(n+2,11)
        S=(w-1/w)/2;xp=(1-w**-2)/2;chi=S/(R-S*Rp)
        mu_theta_over_i=xp*w/(1-(w/R)*Rp*xp)
        assert mu_theta_over_i==R*chi
        assert gprime*chi*h==gprime*mu_theta_over_i*h/R
        # Discrete residual chain rule at moving phase; do not set residual derivative to zero.
        b=F(n+1,9);Umu=F(3-n,17);V=F(n,19);dmu=chi*h
        direct=V+b*(h+Rp*dmu)+Umu*dmu
        split=V+b*h+(b*Rp+Umu)*chi*h
        assert direct==split
        checks.append({'n':n,'phase_transport':True,'discrete_inner_trace_transport':True,
                       'omitted_inner_term':str((b*Rp+Umu)*chi*h)})
    for n in range(1,49):
        alpha=-F(n+5,7);beta=F(n+3,11);v=F(1,10);u=F(n+1,23);uc=u+F(1,37);p=F(n-12,17)
        bR=F(5+n,13);bI=F(n-9,19);eR=F(n+7,31);eI=F(n-4,29);m=F(n+1,41);du=F(n-7,43)
        Pu=lambda r,i:(r-u*i/v)/alpha
        Qu=lambda r,i:i/v-beta*p*Pu(r,i)
        d=Pu(bR,bI)
        if d==0:continue
        H=alpha*v+beta*v*(uc-u)*p
        hp=-(Pu(eR,eI)-du*m/alpha)/d
        direct=H*(eI+bI*hp)/v-beta*v*p*m*du
        balanced=H*(Qu(eR,eI)+Qu(bR,bI)*hp)+beta*p*m*(H/alpha-v)*du
        assert direct==balanced
        checks.append({'n':n,'full_outer_root_source_projection':True})
    out={'scope':'FINITE_EXACT_ALGEBRA_ONLY','checks':checks,'check_count':len(checks),
         'all_passed':True,'PDE_inverse_certified':False,'independent_audit':'NOT_RUN'}
    (args.out/'transport_identity_checks.json').write_text(json.dumps(out,indent=2))
    print('EXACT_ALGEBRA_CHECKS',len(checks),'ALL_PASS; PDE_ACCEPTANCE=false')
if __name__=='__main__':main()
