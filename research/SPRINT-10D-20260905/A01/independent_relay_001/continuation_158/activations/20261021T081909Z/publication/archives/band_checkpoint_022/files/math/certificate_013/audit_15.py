"""Fraction forward-error proof for the actual J5/Q8 real-matrix graph.

Products/additions of each real dot product may be arbitrarily associated.
The positive path bound gamma_(2N) covers multiplication and addition,
including fused operations. Every operation has absolute allowance2^-1074.
"""
from fractions import Fraction as F
from pathlib import Path
import json,hashlib
from audit_ieee_002 import B,u,ETA
import ev_15 as ev
O=Path(__file__).resolve().parent
N=562;J=9;Q=14;L=24

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def hx(x):return [hex(x.numerator),hex(x.denominator)]
def dot_bound(k,S):
    # S is the EXACT sum of absolute, exactly represented coefficients.
    g8=8*u/(1-8*u)
    k=B(-8*k.mag(),8*k.mag(),8*k.e+g8*8*(k.mag()+k.e)+8*ETA/(1-8*u))
    M=k.mag()*S;E=k.e*S;gam=2*N*u/(1-2*N*u)
    return B(-M,M,E+gam*(M+E)+2*N*ETA/(1-2*N*u))

def main():
    raw=(O/'INPUT_15.json').read_bytes();data=json.loads(raw)
    weights=[[tuple(F(float.fromhex(t)) for t in a) for a in row] for row in data['coefficient_components_hex']]
    assert len(weights)==10 and all(len(a)==8*N for a in weights)
    sr=[sum((abs(a) for a,b in row[::8]),F(0)) for row in weights]
    si=[sum((abs(b) for a,b in row[::8]),F(0)) for row in weights]
    # Same actual face graph as the anchor audit; only node count/spacing changes.
    uv=B(-1,1,(F(1,2**44)+F(1,2**51)));vv=B(-1,1,(F(1,2**44)+F(1,2**51)))
    u2=(uv*uv).clip(0,1);v2=(vv*vv).clip(0,1)
    b=1+u2+v2;a=1+u2*u2+v2*v2
    disc=(b*b+4*a).clip(5,21)
    s=(2/(b+disc.sqrt())).sqrt().clip(F(513,1000),F(787,1000))
    s2=s*s;s3=s2*s;s4=s2*s2
    fs=4*a*s3+2*b*s
    su=-(4*u2*uv*s4+2*uv*s2)/fs
    sv=-(4*v2*vv*s4+2*vv*s2)/fs
    ey=max(z.e for z in [s,s*uv,s*vv])
    ed=max(z.e for z in [su,su*uv+s,su*vv,sv,sv*uv,sv*vv+s])
    y=B(-F(89,100),F(89,100),ey);yd=B(-1,1,ed)
    source=B(-F(67,100),F(67,100));dif=y-source
    dif2=(dif*dif).clip(0,F(156,100)**2)
    rr2=(dif2+dif2+dif2).clip(F(235,1000)**2,F(156,100)**2)
    rr=rr2.sqrt();inv=1/rr
    kap=B(F(15));hh=B(F(1,2))
    trig=B(-1,1,(kap*rr).e+F(1,2**40))
    pi=B(F(3141592653589793,10**15),F(3141592653589794,10**15),F(1,2**51))
    den=4*pi*rr;vr=trig/den;vi=trig/den
    dot=(dif*yd+dif*yd+dif*yd).clip(-F(156,100),F(156,100))
    hr=hh*rr;power=B(1)
    H=[[B(0) for _ in range(L)] for _ in range(4)]
    for q in range(Q+1):
        br=power*vr;bi=power*vi
        if q%4==1:br,bi=-bi,br
        elif q%4==2:br,bi=-br,-bi
        elif q%4==3:br,bi=bi,-br
        fr=(br*(q-1)*inv-bi*kap)*inv
        fi=(br*kap+bi*(q-1)*inv)*inv
        for out,(kr,ki) in enumerate(((br,bi),(fr*dot,fi*dot))):
            for j in range(J+1):
                re=dot_bound(kr,sr[j])-dot_bound(ki,si[j])
                im=dot_bound(kr,si[j])+dot_bound(ki,sr[j])
                H[2*out][q+j]=H[2*out][q+j]+re
                H[2*out+1][q+j]=H[2*out+1][q+j]+im
        if q<Q:power=power*hr/(q+1)
    ip=B(-1,1,(kap*y).e+F(1,2**40));ipr=ip;ipi=ip
    prev_r=B(0);prev_i=B(0)
    for q in range(Q+1):
        H[0][q]=H[0][q]+ipr;H[1][q]=H[1][q]+ipi
        dr=(-kap*ipi-hh*prev_i)*yd;di=(kap*ipr+hh*prev_r)*yd
        H[2][q]=H[2][q]+dr;H[3][q]=H[3][q]+di
        if q<Q:
            prev_r,prev_i=ipr,ipi
            ipr,ipi=-prev_i*(hh*y)/(q+1),prev_r*(hh*y)/(q+1)
    # Actual real matrix product H@CONVERT. Exact nonnegative dyadic weights.
    C=ev.CONVERT
    converted=[];gam=2*L*u/(1-2*L*u)
    for row in H:
        rrout=[]
        for m in range(L):
            S=sum((row[n].mag()*F(float(C[n,m])) for n in range(L)),F(0))
            E=sum((row[n].e*F(float(C[n,m])) for n in range(L)),F(0))
            rrout.append(B(-S,S,E+gam*(S+E)+2*L*ETA/(1-2*L*u)))
        converted.append(rrout)
    errors=[]
    for out in range(2):
        # abs exact, l1 pair additions then arbitrary-order sum over14 terms.
        pairs=[B(0,converted[2*out][m].mag(),converted[2*out][m].e)+
               B(0,converted[2*out+1][m].mag(),converted[2*out+1][m].e) for m in range(L)]
        M=sum((a.mag() for a in pairs),F(0));E=sum((a.e for a in pairs),F(0))
        gamma=L*u/(1-L*u)
        errors.append(E+gamma*(M+E)+L*ETA/(1-L*u))
    rec=dict(status='EXACT_RATIONAL_C158_GROUPED_J9_Q14_FORWARD_ERROR_AUDIT',
             evaluator_sha256=sha(O/'ev_15.py'),
             input_sha256=hashlib.sha256(raw).hexdigest(),script_sha256=sha(Path(__file__)),
             chart_trig_source_sha256=sha(O/'certify_surface_002.py'),ball_audit_source_sha256=sha(O/'audit_ieee_002.py'),
             value_error_hex=hx(errors[0]),derivative_error_hex=hx(errors[1]),
             value_error_diagnostic=float(errors[0]),derivative_error_diagnostic=float(errors[1]),
             real_imag_coefficient_sums=[hx(a+b) for a,b in zip(sr,si)],
             arithmetic='IEEE real binary64 operations/sqrt; dot products gamma_(2N); every operation includes2^-1074; radius rounded upward100bits',
             exact_graph='unweighted q-kernel, exact orbit of8 summed with gamma8, grouped562-term real matrix products, power coefficient accumulation, exact dyadic Cheb conversion, final l1 sum',
             no_numpy_transcendental_contract=True,physical_claim='NONE')
    (O/'IEEE_15.json').write_text(json.dumps(rec,indent=2),encoding='utf8')
    print(json.dumps({k:rec[k] for k in ['status','value_error_diagnostic','derivative_error_diagnostic']}))

if __name__=='__main__':main()
