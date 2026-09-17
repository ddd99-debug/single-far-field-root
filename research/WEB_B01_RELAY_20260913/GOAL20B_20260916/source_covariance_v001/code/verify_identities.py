#!/usr/bin/env python3
"""Finite exact implementation checks, NOT an independent PDE proof."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,math

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
    if args.out.exists() and any(args.out.iterdir()):raise ValueError('empty output required')
    args.out.mkdir(parents=True,exist_ok=True);counts={}
    def check(k,x,y):
        if x!=y:raise ArithmeticError(k+': exact identity failed')
        counts[k]=counts.get(k,0)+1
    def cmul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    def cadd(*vals):return tuple(sum(x[j] for x in vals) for j in range(2))
    for j in range(1,193):
        al=-F(j+2,j+7);be=F(j+5,j+3);v=F(1,10);uc=F(31,20);u=F(j+7,j+6);ug=u+F((-1)**j,j*1000);p=F(j%11-5,7);a=F(j%13-6,9);b=F(j%17-8,11)
        H=lambda t:al*v+be*v*(uc-t)*p
        Qx=lambda t:b/v-be*p/al*(a-t*b/v)
        Qy=lambda t:a+t*b/v+be*p/al*(t*t+v*v)/v*b
        fx=be*be/al*p*p*(v*a+(uc-u-ug)*b)
        fy=-be*v*p*a+(al+be*uc*p+be*be/al*((uc-u)*(u+ug)-ug*ug-v*v)*p*p)*b
        check('principal_x_source_difference',H(ug)*Qx(ug)-H(u)*Qx(u),(ug-u)*fx)
        check('principal_y_source_difference',H(ug)*Qy(ug)-H(u)*Qy(u),(ug-u)*fy)
        ph=F(j+1,3);check('auxiliary_probe_source_difference',-H(ug)*be*p*p*ph/al+H(u)*be*p*p*ph/al,(ug-u)*be*be*v*p**3*ph/al)
        # Exact complex source cancellation in m and d, including delta_z.
        AR,AI=F(j%7,8),F(j%11,13);BR,BI=F(j%5-2,3),F(j%13-6,17)
        PP=(F(j%19-9,7),F(j%23-11,5));z=(F(1,j+1),-F(2,j+3));zg=(z[0]+F(1,10*j),z[1]-F(1,20*j));dz=(zg[0]-z[0],zg[1]-z[1]);phi0=F(4,7);phi3=F(9,11)
        def U(t,z0):return cadd((phi0,0),cmul((t,v),(phi3*p,0)),(AR,AI),cmul((t,v),(BR,BI)),cmul(z0,PP))
        def proj(t,z0):return (z0[0]-t*z0[1]/v)/al
        B0=U(u,z);B1=U(ug,zg)
        dm=(ug-u)*BI/v+cmul(dz,PP)[1]/v
        dd=-(ug-u)/(al*v)*(AI+(u+ug)*BI+cmul(z,PP)[1])+proj(ug,cmul(dz,PP))
        check('full_source_m_cancellation',(B1[1]-B0[1])/v,dm)
        check('full_source_d_cancellation',proj(ug,B1)-proj(u,B0),dd)
        check('probe_basis_projector_covariance',proj(ug,cadd((a,b),cmul((ug,v),(2*a,2*b))))-proj(u,cadd((a,b),cmul((u,v),(2*a,2*b)))),-(ug-u)/(al*v)*(b+(u+ug)*2*b))
        # Quotient and the entire remainder, with arbitrary nonzero zeroth-order data.
        H0,H1=H(u),H(ug);qb0=F(j+4,j+9);qb1=qb0+F(2,j+11);g0=F(j%3,17);g1=g0+F(1,13);chi=F(j+3,j+5);d0=F(7,6);d1=F(6,5)
        T0=(H0*qb0+chi*g0)/d0;T1=(H1*qb1+chi*g1)/d1
        check('transport_quotient_covariance',T1-T0,((H1-H0)*qb0+H1*(qb1-qb0)+chi*(g1-g0)-T0*(d1-d0))/d1)
        sig0=be*be*v*(uc-u)/al;sig1=be*be*v*(uc-ug)/al
        m0=F(2,9);m1=F(4,17);pv0=F(1,5);pv1=F(1,7);dotu=F(5,6)
        E0=-T0*pv0+(T0/al+sig0*p*p)*m0*dotu;E1=-T1*pv1+(T1/al+sig1*p*p)*m1*dotu
        er=-(T1-T0)*pv0-T1*(pv1-pv0)+((T1-T0)/al+(sig1-sig0)*p*p)*m0*dotu+(T1/al+sig1*p*p)*(m1-m0)*dotu
        check('full_nonprincipal_source_difference',E1-E0,er)
    # Exact Laurent product coefficients, retaining both frequency signs before extraction.
    def padd(a,b):
        d=dict(a)
        for k,x in b.items():d[k]=d.get(k,F(0))+x
        return {k:v for k,v in d.items() if v}
    def scale(a,s):return {k:v*s for k,v in a.items() if v*s}
    def pmul(a,b):
        d={}
        for k,x in a.items():
            for l,y in b.items():d[k+l]=d.get(k+l,F(0))+x*y
        return {k:v for k,v in d.items() if v}
    mu={-1:F(1,2),1:F(1,2)};leg=[{0:F(1)},mu]
    for n in range(1,39):leg.append(scale(padd(scale(pmul(mu,leg[n]),2*n+1),scale(leg[n-1],-n)),F(1,n+1)))
    for n in range(40):
        aa=lambda k:F(math.comb(2*k,k),4**k)
        explicit={n-2*j:aa(j)*aa(n-j) for j in range(n+1)}
        check('complete_legendre_laurent_coefficients',leg[n],explicit)
        for k in range(3):
            po=explicit
            for _ in range(k):po=pmul(po,leg[3])
            for rad in [F(6,5),F(9,4)]:
                check('laurent_scaling_keeps_negative_modes',sum(v*rad**m for m,v in po.items()),sum(v*rad**m for m,v in explicit.items())*(sum(v*rad**m for m,v in leg[3].items())**k))
    # A nonzero off-root projected value cannot be silently identified as zero.
    al=-F(1,5);v=F(1,10);u=F(3,2);f=(F(2,3),F(4,9));pp=(f[0]-u*f[1]/v)/al
    if pp==0:raise AssertionError('off-root witness unexpectedly zero')
    counts['off_root_value_not_assumed_zero']=1
    o={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':7,'counts':counts,'total_exact_finite_checks':sum(counts.values()),'all_passed':True,'scope':'finite rational algebra/implementation regressions; general all-domain estimates are proved in RESULT; not independent PDE audit','local_RH_action':'NONE'}
    (args.out/'identities.json').write_text(json.dumps(o,indent=2)+'\n');print('EXACT_FINITE_CHECKS',o['total_exact_finite_checks']);print('ALL_PASSED; NOT_INDEPENDENT_PDE_AUDIT')
if __name__=='__main__':main()
