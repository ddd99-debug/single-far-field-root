"""C158 J9/Q12 real-kernel reuse and exact power-to-Chebyshev map.

This module does not assert an enclosure without its separate IEEE audit,
analytic tails/interpolation proof and complete surface coverage.
"""
from fractions import Fraction as F
from pathlib import Path
import numpy as np,math,json
from certify_surface_002 import sincos,PI,face_chart
O=Path(__file__).resolve().parent
J=9;Q=14;DEG=J+Q;KAP=16.0;HH=1/2

def load_input():
    data=json.loads((O/'INPUT_16.json').read_text(encoding='utf8'))
    assert data['J']==J and data['source_count']==4496
    src=np.array([[float.fromhex(t) for t in row] for row in data['sources_hex']])
    coef=np.array([[complex(*(float.fromhex(t) for t in a)) for a in row] for row in data['coefficient_components_hex']])
    coeff=np.concatenate((coef.real.T,coef.imag.T),axis=1).copy()
    return src,coeff[::8].copy()

def power_to_chebyshev():
    cc=np.zeros((DEG+1,DEG+1))
    for n in range(DEG+1):
        weights=[]
        for m in range(n%2,n+1,2):
            v=F(math.comb(n,(n-m)//2),2**n)*(1 if m==0 else 2)
            assert F(float(v))==v
            cc[n,m]=float(v);weights.append(v)
        assert sum(weights)==1
    return cc

CONVERT=power_to_chebyshev()

def field_coefficients(x,xu,xv,src,coeff):
    """Return real/imag Cheb coefficients of value and both chart derivatives."""
    dx=x[:,None,0]-src[None,:,0]
    dy=x[:,None,1]-src[None,:,1]
    dz=x[:,None,2]-src[None,:,2]
    rr=np.sqrt(dx*dx+dy*dy+dz*dz)
    assert np.min(rr)>.195 and np.max(rr)<1.57
    sn,cs=sincos(KAP*rr)
    den=4*PI*rr;vr=cs/den;vi=sn/den;inv=1/rr
    du=dx*xu[:,None,0]+dy*xu[:,None,1]+dz*xu[:,None,2]
    dv=dx*xv[:,None,0]+dy*xv[:,None,1]+dz*xv[:,None,2]
    hr=HH*rr;power=np.ones_like(rr)
    H=[np.zeros((len(x),DEG+1)) for _ in range(6)]
    for q in range(Q+1):
        br=power*vr;bi=power*vi
        if q%4==1:br,bi=-bi,br
        elif q%4==2:br,bi=-br,-bi
        elif q%4==3:br,bi=bi,-br
        fr=(br*(q-1)*inv-bi*KAP)*inv
        fi=(br*KAP+bi*(q-1)*inv)*inv
        for out,(kr,ki) in enumerate(((br,bi),(fr*du,fi*du),(fr*dv,fi*dv))):
            mr=kr.reshape(len(x),-1,8).sum(axis=2)@coeff;mi=ki.reshape(len(x),-1,8).sum(axis=2)@coeff
            re=mr[:,:J+1]-mi[:,J+1:]
            im=mr[:,J+1:]+mi[:,:J+1]
            H[2*out][:,q:q+J+1]+=re
            H[2*out+1][:,q:q+J+1]+=im
        if q<Q:power=power*hr/(q+1)
    ps,pc=sincos(KAP*x[:,0])
    ipr=pc;ipi=ps
    prev_r=np.zeros_like(pc);prev_i=np.zeros_like(pc)
    for q in range(Q+1):
        H[0][:,q]+=ipr;H[1][:,q]+=ipi
        for out,dy1 in ((1,xu[:,0]),(2,xv[:,0])):
            dr=(-KAP*ipi-HH*prev_i)*dy1
            di=(KAP*ipr+HH*prev_r)*dy1
            H[2*out][:,q]+=dr;H[2*out+1][:,q]+=di
        if q<Q:
            prev_r,prev_i=ipr,ipi
            ipr,ipi=-prev_i*(HH*x[:,0])/(q+1),prev_r*(HH*x[:,0])/(q+1)
    return [v@CONVERT for v in H]

def evaluate_batch(x,xu,xv,src,coeff):
    H=field_coefficients(x,xu,xv,src,coeff)
    return [float(np.max(np.sum(abs(H[2*j])+abs(H[2*j+1]),axis=1))) for j in range(3)]
