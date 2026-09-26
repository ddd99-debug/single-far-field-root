"""Reproduce the diagnostic center-zero attempt; optional descent repair."""
import json,math,sys
from cup_probe import run
repair='--repair' in sys.argv
R=4.5; delta=.6
def val(R,d):
    return run(R,d,d/(2*math.sqrt(2)),d*math.log(2)/(2*math.sqrt(2)),80,384,.33*d)
for it in range(10):
    b=val(R,delta); cr,ci=b['center']; dr=dd=1e-3
    ar=val(R+dr,delta)['center']; ad=val(R,delta+dd)['center']
    a=(ar[0]-cr)/dr; c=(ar[1]-ci)/dr
    bb=(ad[0]-cr)/dd; e=(ad[1]-ci)/dd; det=a*e-bb*c
    b.update({'iteration':it,'jacobian':[a,bb,c,e],'det':det,'repair':repair})
    print(json.dumps(b),flush=True)
    if abs(complex(cr,ci))<1e-7 or abs(det)<1e-12:break
    sr=(-cr*e+bb*ci)/det; sd=(-a*ci+c*cr)/det
    fac=min(1.,.4/max(abs(sr),abs(sd),1e-30))
    if repair:
        accepted=False
        for j in range(7):
            nr=R+fac*sr; nd=delta+fac*sd
            if .15<nd<2 and nr>1.3*nd:
                trial=val(nr,nd)
                if abs(complex(*trial['center']))<abs(complex(cr,ci)):
                    accepted=True; break
            fac*=.5
        if not accepted:
            print(json.dumps({'stop':'No descent in 7 tested backtracks; no exclusion claimed','iteration':it}),flush=True)
            break
    R+=fac*sr; delta+=fac*sd
    if delta<.15 or delta>2 or R<delta*1.3:break
