"""Real-arithmetic finite J5 field at the unchanged scaled observation."""
import numpy as np
from certify_surface_002 import sincos,PI
K0=19737/1600;H=177/1000
def values(rho,kap,src,coef):
    rs=np.sqrt((np.sqrt(5.)-1)/2)
    y=rs/rho
    dx=-src[None,:,0];dy=y[:,None]-src[None,:,1];dz=-src[None,:,2]
    rr=np.sqrt(dx*dx+dy*dy+dz*dz)
    assert np.min(rr)>.4 and np.max(rr)<1.704
    sn,cs=sincos(kap[:,None]*rr);den=4*PI*rr
    vr=cs/den;vi=sn/den
    zeta=(kap-K0)/H
    cr=np.broadcast_to(coef[5].real,(len(y),len(src))).copy()
    ci=np.broadcast_to(coef[5].imag,(len(y),len(src))).copy()
    for j in range(4,-1,-1):
        cr=cr*zeta[:,None]+coef[j].real
        ci=ci*zeta[:,None]+coef[j].imag
    wr=vr*cr-vi*ci
    return 1+np.sum(wr,axis=1)
