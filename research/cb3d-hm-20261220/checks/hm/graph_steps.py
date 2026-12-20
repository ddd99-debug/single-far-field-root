"""Replays a fixed projected solve, its linearization, and damped true finite re-solves.
All diagnostics are floating point. No interval or tail certificate."""
import numpy as np
import scipy
from probe_shape import test,cost,la,profiles
from mixed_probe import height
import json,sys
def record(d):
    print(json.dumps(d,default=lambda a:a.tolist(),allow_nan=False),flush=True)
def check(a,step,settings):
    phi=(np.arange(193)+.5)*np.pi/193
    r=np.linspace(.00001,.999999,420)[:,None]
    vals=height(r,phi,1,.27,2,.001)
    nmax,jmax=settings
    diag=[]
    slopes=[]
    for i,(h,g) in enumerate(zip(vals,profiles(r,phi,nmax,jmax))):
        delta=(a@g.reshape(len(a),-1)).reshape(h.shape)
        new=h+step*delta
        if i==0:
            signs=np.sum(np.diff(new>0,axis=0),axis=0)
            diag=[new.min(),new.max(),signs.min(),signs.max(),np.max(np.abs(delta))]
        else: slopes.append(np.max(np.abs(delta/r if i==2 else delta)))
    return [*diag,*slopes]
def main():
    record(dict(versions=[np.__version__,scipy.__version__,sys.version],experiment="K=5 M=8 J-even tangent e_z, H=1 e=.27 power=2 flat=.001"))
    for P in (7,10,13):
        v,L,G,h,r,y,z=test(P=P)
        record(dict(P=P,offset=h,error=r,observed=[y,z],norm=la.norm(v),v=[v.real,v.imag]))
        for n in (2,4,6,9):
            c=cost(v,L,G,n)
            record(dict(P=P,n=n,metrics=c[:-1],check=check(c[-1],1,(11,4))))
        if P==7:
            for j in (0,11,47):
                t=1.e-5*np.eye(60)[j]
                g=(test(P=P,active=t)[0]-test(P=P,active=-t)[0])/(2e-5)
                record(dict(P=P,column=j,fd_error=la.norm(g-L[:,j]),norm=la.norm(L[:,j])))
        for damp in (1.,.25,.0625):
            if check(c[-1],damp,(11,4))[0]<-.93:continue
            w,*_=test(P=P,active=damp*c[-1])
            record(dict(P=P,damping=damp,remeasured=la.norm(w),predicted=(1-damp)*la.norm(v)))
        # Test the height change designed for lower angular cutoff on a larger one
        if P==10:
            for M in (10,14):
                for scale in (0.,.25):
                    w,*_=test(P=P,M=M,active=scale*c[-1])
                    record(dict(P=P,M=M,damping=scale,first9=la.norm(w[:9]),additional=la.norm(w[9:]),total=la.norm(w)))
if __name__=='__main__':main()
