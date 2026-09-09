"""Outward interval checks for an exact physical two-sphere phase loop.

Analytic boundary interpolation and infinite-dimensional operator bounds
are proved separately in PROOF.md; this checks their finite inequalities.
The input multipoles_v1.json consists of exact decimal-rational constants.
"""
import json
import math
from interval_core_v1 import I,C,HI,expi,hankel,legendre,sincos

BASE='results/relay001/continuation_015/staged_m75_reproduction/'
data=json.load(open(BASE+'multipoles_v1.json',encoding='utf-8'))
N=data['n'];a=I(data['a']);c=I(data['c'])
cs=[C(re,im) for re,im in data['coefficients']]
ha=hankel(a,N)


def field(rho,z,deriv=False):
    rho,z=I(rho),I(z)
    u=expi(z);ur=C(0);uz=C(0,1)*u
    for j,cen in enumerate((-c,c)):
        zz=z-cen;r=(rho.sq()+zz.sq()).sqrt();mu=zz/r
        hh=hankel(r,N);pp,dp=legendre(mu,N,True)
        hp=[expi(r)*(1/C(r)+C(0,1)/C(r*r))]
        hp.extend(hh[l-1]-(l+1)*hh[l]/C(r) for l in range(1,N+1))
        for l in range(N+1):
            coef=cs[j*(N+1)+l]/ha[l]
            u=u+coef*hh[l]*C(pp[l])
            if deriv:
                ur=ur+coef*(hp[l]*C(pp[l]*rho/r)-hh[l]*C(dp[l]*mu*rho/(r*r)))
                uz=uz+coef*(hp[l]*C(pp[l]*mu)+hh[l]*C(dp[l]*(1-mu*mu)/r))
    return (u,ur,uz) if deriv else u


def node_residual(j,mu):
    cen=(-c,c)[j];other=(c,-c)[j]
    z=cen+a*mu;zz=z-other
    # r^2 = a^2+16^2 +/- 2*16*a*mu, no trigonometric identity loss.
    rr=(a*a+(cen-other)*(cen-other)+2*(cen-other)*a*mu).sqrt()
    mh=zz/rr;hh=hankel(rr,N);pp=legendre(mu,N);ph=legendre(mh,N)
    v=expi(z)
    for l in range(N+1):
        v=v+cs[j*(N+1)+l]*C(pp[l])+cs[(1-j)*(N+1)+l]*hh[l]/ha[l]*C(ph[l])
    return v


def main():
    # pi enclosure checked by classical decimal bounds; width 1e-55.
    pi=I('3.1415926535897932384626433832795028841971693993751058209',
         '3.1415926535897932384626433832795028841971693993751058210')
    eps=I(0)
    for j in range(2):
        for s in range(N+1):
            _,mu=sincos(pi*(2*s+1)/(2*(N+1)))
            rr=node_residual(j,mu)
            eps=I(max(eps.b,rr.l1mag()))
    print('node_error_l1',eps.aslist(),flush=True)

    # Bernstein ellipse parameter 2: |mu|<=5/4; cross-center |r|>12,
    # |Im r|<=3; |mu_other|<=79/48. exp(3)<21, exp(9/4)<10.
    pm=[I(1),I(79)/48]
    for l in range(1,N):pm.append(((2*l+1)*(I(79)/48)*pm[-1]+l*pm[-2])/(l+1))
    bounds=[]
    for j in range(2):
        M=I(10)
        for l in range(N+1):
            poly=I(0)
            for m in range(l+1):
                poly=poly+I(math.factorial(l+m))/(math.factorial(m)*math.factorial(l-m)*24**m)
            den=(ha[l].re.sq()+ha[l].im.sq()).sqrt()
            M=M+I(cs[j*(N+1)+l].l1mag())*(I(21)/12)*poly*pm[l]/den
        bounds.append(M)
    M=I(max(v.b for v in bounds))
    eta=2*(N+1)*eps+4*M/(2**N)
    print('ellipse_M',M.aslist(),'boundary_eta',eta.aslist(),flush=True)

    x0,y0=map(I,data['center']);dd=I(data['box_radius'])
    xx=I((x0-dd).a,(x0+dd).b);yy=I((y0-dd).a,(y0+dd).b)
    u0=field(x0,y0);_,dr,dz=field(xx,yy,True)
    A=[[I(z) for z in row] for row in data['preconditioner']]
    J=[[dr.re,dz.re],[dr.im,dz.im]]
    B=[[sum((A[i][t]*J[t][j] for t in range(2)),I(0))-(1 if i==j else 0)
        for j in range(2)] for i in range(2)]
    bn=max(HI.add(row[0].mag(),row[1].mag()) for row in B)
    fn=max((A[i][0]*u0.re+A[i][1]*u0.im).mag() for i in range(2))
    an=max(HI.add(row[0].mag(),row[1].mag()) for row in A)
    # Proven infinite-series bound C(18/5)<7, contraction q<5/6.
    # Both source-center radii exceed 18/5 throughout this box.
    for cen in (-c,c):assert (xx.sq()+(yy-cen).sq()).a>(I(18)/5).sq().b
    physical_error=2*7*6*eta
    total=I(fn)+I(bn)*dd+I(an)*physical_error
    report={'status':'FINITE_CHECKS_PASS' if total.b<dd.a else 'FINITE_CHECKS_FAIL',
            'node_error':eps.aslist(),'ellipse_M':M.aslist(),'boundary_eta':eta.aslist(),
            'preconditioned_center_error':str(fn),'jacobian_remainder_norm':str(bn),
            'preconditioner_norm':str(an),'physical_field_error':physical_error.aslist(),
            'box_radius':dd.aslist(),'total_homotopy_error':total.aslist(),
            'B':[[v.aslist() for v in row] for row in B],
            'infinite_bounds_required':['C(13)<5/6','C(18/5)<7'],
            'scope':'physical winding loop for ONE two-sphere obstacle; not an equal-far-field pair'}
    with open(BASE+'vortex_certificate_v1.json','x',encoding='utf-8') as f:json.dump(report,f,indent=2)
    print(json.dumps(report),flush=True)


if __name__=='__main__':main()

