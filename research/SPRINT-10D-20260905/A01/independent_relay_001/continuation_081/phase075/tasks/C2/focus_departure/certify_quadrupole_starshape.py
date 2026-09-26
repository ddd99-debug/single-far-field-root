"""Exact full-amplitude geometric starshape/derivative bounds, no response."""
from fractions import Fraction as Q
from math import comb,ceil
from pathlib import Path
import json,time
from width_kernel import S,rat,add,sub,mul,bp_s,bm_s
base=Path(__file__).parent
def H_bernstein(weights):
    P=[[Q(1)],[Q(0),Q(1)],[Q(-1,2),0,Q(3,2)],[0,Q(-3,2),0,Q(5,2)],[Q(3,8),0,Q(-30,8),0,Q(35,8)]]
    a=[Q(0)]*5
    for w,p in zip(weights,P):
        for j,x in enumerate(p):a[j]+=Q(w,100)*x
    h=[Q(0)]*7
    for j,x in enumerate(a):h[j]+=x;h[j+2]-=x
    u=[Q(0)]*7
    for j,x in enumerate(h):
        for l in range(j+1):u[l]+=x*comb(j,l)*2**l*(-1)**(j-l)
    return [sum(u[l]*Q(comb(j,l),comb(8,l)) for l in range(min(j,6)+1)) for j in range(9)]
hp=H_bernstein([59,-42,19,1,-11]);hm=H_bernstein([-59,39,24,-78,35])
def evalb(co,u):
    p=co[:];v=sub(rat(1),u)
    while len(p)>1:p=[add(mul(v,p[j]),mul(u,p[j+1])) for j in range(len(p)-1)]
    return p[0]
started=time.time();records=[]
for side,c,bs,hb in [('+',2,bp_s,hp),('-',-2,bm_s,hm)]:
    b=[rat(6+Q(x)) for x in bs];h=list(map(rat,hb));qmin=10**100;rmin=10**100;rmax=-10**100;dmax=0;worst=None
    for j in range(256):
        mu=(rat(Q(j-128,128))[0],rat(Q(j-127,128))[1]);u=(rat(Q(j,256))[0],rat(Q(j+1,256))[1])
        for l in range(64):
            tau=(rat(Q(l-32,16))[0],rat(Q(l-31,16))[1])
            co=[add(x,mul(tau,y)) for x,y in zip(b,h)]
            r=evalb(co,u);dr=evalb([mul(rat(4),sub(co[i+1],co[i])) for i in range(8)],u)
            q=sub(add(mul(r,r),mul(mul(rat(c),mu),r)),mul(mul(rat(c),sub(rat(1),mul(mu,mu))),dr))
            if q[0]<qmin:qmin=q[0];worst=[j,l]
            rmin=min(rmin,r[0]);rmax=max(rmax,r[1]);dmax=max(dmax,abs(dr[0]),abs(dr[1]))
    assert qmin>0 and rmin>0
    a=Q(rmin,S);bmax=Q(rmax,S);M=Q(dmax,S);qm=Q(qmin,S);smax=bmax+2
    Feta=2*smax/a+M*(smax/a+2*smax/(a*a));Fs=qm/(bmax*smax);C=ceil(Feta/Fs)
    rec={'side':side,'H_degree8_Bernstein_exact':list(map(str,hb)),'Q_lower_numerator':qmin,'radius_lower_numerator':rmin,'radius_upper_numerator':rmax,'radius_mu_derivative_abs_upper_numerator':dmax,'scale_denominator':S,'worst_Q_cell':worst,'origin_radial_eta_Lipschitz_integer':C,'cells':256*64,'diagnostic_decimals_only':{'Q_lower':float(qm),'r_lower':float(a),'r_upper':float(bmax),'r_mu_bound':float(M)}}
    records.append(rec);print(json.dumps(rec,indent=2),flush=True)
out={'scope':'Exact geometric starshape for all independent tau_plus,tau_minus in[-2,2], including all A2 relative azimuth rotations','records':records,'seconds_noncertificate':time.time()-started}
(base/'quadrupole_starshape_certificate.json').write_text(json.dumps(out,indent=2))
