"""Specialized finite-field whole-surface enclosure, candidate certificate.

The mathematical and IEEE-754 error proof is SURFACE_CERTIFICATE_PROOF.md.
No numpy transcendental function is used for certified evaluations.
All finite field data are exact dyadics from FINITE_FIELD_EXACT_INPUT_001.json.
Run time is intentionally finite; progress is persisted per face stripe.
"""
import numpy as np
from fractions import Fraction as F
from pathlib import Path
import json, math, hashlib, time, os, sys

OUT=Path(__file__).resolve().parent
PI2=float.fromhex('0x1.921fb54442d18p+0')
PI=2*PI2
U=F(1,2**53)
def sincos(t):
    """Range reduction plus degree-17/16 Taylor polynomials; error <2^-40.
    Input domain |t|<=64. Constant pi/2 is a frozen dyadic.
    """
    t=np.asarray(t,dtype=np.float64)
    assert np.max(np.abs(t))<=64
    m=np.rint(t/PI2).astype(np.int64)
    r=t-m*PI2
    assert np.max(np.abs(r))<.787
    z=r*r
    ps=np.full_like(r,float(F(1,math.factorial(17))))
    for j in range(7,-1,-1):
        ps=ps*z+float(F((-1)**j,math.factorial(2*j+1)))
    sn=r*ps
    pc=np.full_like(r,float(F(1,math.factorial(16))))
    for j in range(7,-1,-1):
        pc=pc*z+float(F((-1)**j,math.factorial(2*j)))
    cs=pc
    q=m%4
    ss=np.where(q==0,sn,np.where(q==1,cs,np.where(q==2,-sn,-cs)))
    cc=np.where(q==0,cs,np.where(q==1,-sn,np.where(q==2,-cs,sn)))
    return ss,cc

def fraction_checks(data):
    z=[[F(float.fromhex(v)) for v in row] for row in data['sources_hex']]
    alpha=F(750001,1000000)
    maximum=max(sum((v/alpha)**4+(v/alpha)**2 for v in row) for row in z)
    assert maximum<1
    # Independent rational upper bound for coefficient l1 using 48-bit ceilings.
    total=F(0)
    for row in data['coefficients_hex']:
        re,im=(F(float.fromhex(v)) for v in row)
        sq=re*re+im*im
        den=2**48
        m=math.isqrt((sq.numerator*den*den)//sq.denominator)+1
        upper=F(m,den)
        assert upper*upper>=sq
        total+=upper
    assert total<1640
    # Machin's identity and alternating arctangent series certify pi constant.
    def atan_bounds(x,n):
        s=sum(((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(n)),F(0))
        nxt=(-1)**n*x**(2*n+1)/F(2*n+1)
        return min(s,s+nxt),max(s,s+nxt)
    l1,u1=atan_bounds(F(1,5),30);l2,u2=atan_bounds(F(1,239),10)
    pl,pu=16*l1-4*u2,16*u1-4*l2
    assert pl>3 and pu<F(22,7)
    assert max(abs(F(PI2)-pl/2),abs(F(PI2)-pu/2))<F(1,2**52)
    # Analytic chart and source constants, all rational.
    tau=F(1,20); h=F(1,64); t=F(7,100); Amax=F(191,500)
    da=tau+F(3,2)*tau**2+F(4,3)*tau**3+tau**4
    db=tau+tau**2
    lower=F(12,5)*t-(1+5*Amax)*t**2-4*Amax*t**3-Amax*t**4
    perturb=da*(1+t)**4+db*(1+t)**2
    assert lower>perturb
    assert t*F(89,100)+(1+t)*F(787,1000)*tau<F(105,1000)
    Aerr=Amax*((1+t)**4-1)+da*(1+t)**4
    assert 1+F(1,5)-Aerr>1
    smax=F(843,1000)
    sy=((4*F(21,20)**3*smax**4+2*F(21,20)*smax**2)/(2/smax))
    assert sy<F(163,100)
    assert sy*F(177,100)+smax<4
    assert (1-alpha)*F(785,1000)>F(196,1000)
    eps=F(105,1000);D=F(196,1000)
    assert D*D/2-eps*eps>F(9,100)**2
    assert (D+eps)**2<F(34,10)**2*(D*D/2-eps*eps)
    # exp(13*.105)<4, positive Taylor series remainder geometric.
    x=13*eps
    epart=sum((x**j/F(math.factorial(j)) for j in range(21)),F(0))
    erem=x**21/F(math.factorial(21))/(1-x/22)
    assert epart+erem<4
    M0=F(7000);M1=F(2100000)
    assert 4+1640*4/(12*F(9,100))<M0
    assert 13*4*4+1640*4/12*(13/F(9,100)+1/F(9,100)**2)*(4*F(34,10))<M1
    # Exact tensor interpolation remainder, Lebesgue factor <=3 separately checked.
    E0=4*(2*tau/(tau-h))*M0*(h/(2*(tau-h)))**16
    E1=4*(2*tau/(tau-h))*M1*(h/(2*(tau-h)))**16
    return dict(source_polynomial_max=[maximum.numerator,maximum.denominator],
                coefficient_l1_upper=[total.numerator,total.denominator],
                E0=[E0.numerator,E0.denominator],E1=[E1.numerator,E1.denominator],
                analytic_M0=int(M0),analytic_M1=int(M1),rouche_gap=float(lower-perturb))

def lebesgue_check(n=16):
    theta=(2*np.arange(n)+1)*PI/(2*n)
    c=np.column_stack([sincos(k*theta)[1] for k in range(n)])
    x=np.linspace(-1,1,10001)
    T=np.empty((len(x),n));T[:,0]=1;T[:,1]=x
    for k in range(2,n): T[:,k]=2*x*T[:,k-1]-T[:,k-2]
    ll=(1+2*T[:,1:]@c[:,1:].T)/n
    maximum=float(np.max(np.sum(abs(ll),axis=1)))
    # Each computed grid value differs by <1e-8 (large explicit roundoff allowance).
    # Markov: Lambda <= (samplemax+err)/(1-(n-1)^2/10000).
    upper=(F(maximum)+F(1,10**8))/(1-F((n-1)**2,10000))
    assert upper<3
    return dict(n=n,grid_points=10001,computed_max_hex=maximum.hex(),
                exact_upper=[upper.numerator,upper.denominator],bound=3)

def face_chart(u,v,axis,sign):
    u2=u*u;v2=v*v
    b=1+u2+v2; a=1+u2*u2+v2*v2
    s=np.sqrt(2/(b+np.sqrt(b*b+4*a)))
    s2=s*s;s3=s2*s;s4=s2*s2
    fs=4*a*s3+2*b*s
    su=-(4*u2*u*s4+2*u*s2)/fs
    sv=-(4*v2*v*s4+2*v*s2)/fs
    x=np.column_stack((sign*s,s*u,s*v))
    xu=np.column_stack((sign*su,su*u+s,su*v))
    xv=np.column_stack((sign*sv,sv*u,sv*v+s))
    return np.roll(x,axis,axis=1),np.roll(xu,axis,axis=1),np.roll(xv,axis,axis=1)

def evaluate_batch(x,xu,xv,src,coef,kap):
    dx=x[:,None,0]-src[None,:,0]
    dy=x[:,None,1]-src[None,:,1]
    dz=x[:,None,2]-src[None,:,2]
    rr=np.sqrt(dx*dx+dy*dy+dz*dz)
    assert np.min(rr)>.195
    sn,cs=sincos(kap*rr)
    den=4*PI*rr
    vr=cs/den;vi=sn/den
    wr=vr*coef.real-vi*coef.imag
    wi=vr*coef.imag+vi*coef.real
    inv=1/rr
    fr=(-wr*inv-wi*kap)/rr
    fi=(wr*kap-wi*inv)/rr
    pu,pc=sincos(kap*x[:,0]);p=pc+1j*pu
    gr=pc+np.sum(wr,axis=1);gi=pu+np.sum(wi,axis=1)
    du=dx*xu[:,None,0]+dy*xu[:,None,1]+dz*xu[:,None,2]
    dv=dx*xv[:,None,0]+dy*xv[:,None,1]+dz*xv[:,None,2]
    gur=-kap*pu*xu[:,0]+np.sum(fr*du,axis=1)
    gui=kap*pc*xu[:,0]+np.sum(fi*du,axis=1)
    gvr=-kap*pu*xv[:,0]+np.sum(fr*dv,axis=1)
    gvi=kap*pc*xv[:,0]+np.sum(fi*dv,axis=1)
    # l1 complex magnitudes avoid trusting hypot; >= complex modulus exactly,
    # with a separate 1e-4 total forward-error allowance in the final proof.
    return [float(np.max(abs(re)+abs(im))) for re,im in ((gr,gi),(gur,gui),(gvr,gvi))]

def main():
    t0=time.time(); inp=OUT/'FINITE_FIELD_EXACT_INPUT_001.json'
    raw=inp.read_bytes();data=json.loads(raw)
    exact=fraction_checks(data);leb=lebesgue_check()
    src=np.array([[float.fromhex(x) for x in row] for row in data['sources_hex']])
    coef=np.array([complex(*(float.fromhex(x) for x in row)) for row in data['coefficients_hex']])
    kap=19737/1600
    nodes=sincos((2*np.arange(16)+1)*PI/32)[1]
    grid=((np.arange(64)+.5)*2/64-1)[:,None]+nodes[None,:]/64
    vals=grid.ravel()
    progress=OUT/'SURFACE_RUN_002.jsonl'
    header=dict(event='START',pid=os.getpid(),python=sys.executable,numpy=np.__version__,
                source_input_sha256=hashlib.sha256(raw).hexdigest(),exact=exact,lebesgue=leb,
                patches=64,nodes=16,total_nodes=6*len(vals)**2,
                evaluation_error_allowance='1/10000 each complex output',started_unix=t0)
    progress.write_text(json.dumps(header)+'\n',encoding='utf8')
    print(json.dumps(header),flush=True)
    maximum=[0.,0.,0.]
    for axis in range(3):
      for sign in [-1,1]:
        fm=[0.,0.,0.]
        for stripe in range(64):
            us=np.repeat(grid[stripe],len(vals));vs=np.tile(vals,16)
            for start in range(0,len(us),256):
                x,xu,xv=face_chart(us[start:start+256],vs[start:start+256],axis,sign)
                bb=evaluate_batch(x,xu,xv,src,coef,kap)
                fm=[max(a,b) for a,b in zip(fm,bb)]
            ev=dict(event='STRIPE',axis=axis,sign=sign,stripe=stripe,
                    maxima_l1=fm,seconds=time.time()-t0)
            with progress.open('a',encoding='utf8') as f:f.write(json.dumps(ev)+'\n')
            if stripe%8==7: print(json.dumps(ev),flush=True)
        maximum=[max(a,b) for a,b in zip(maximum,fm)]
    rec=dict(status='COMPUTED_ENCLOSURE_PENDING_PROOF_REVIEW',node_maxima_l1=maximum,
             node_maxima_hex=[x.hex() for x in maximum],roundoff_allowance=[1,10000],
             exact=exact,lebesgue=leb,seconds=time.time()-t0,pid=os.getpid(),
             source_input_sha256=hashlib.sha256(raw).hexdigest(),
             script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (OUT/'SURFACE_ENCLOSURE_002.json').write_text(json.dumps(rec,indent=2),encoding='utf8')
    print(json.dumps(rec),flush=True)

if __name__=='__main__': main()
