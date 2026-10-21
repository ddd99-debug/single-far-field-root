"""Exact-rational forward error audit for certify_surface_002.py.

Each Ball carries a range for an intended exact real expression and a
uniform bound for the absolute error of its binary64 evaluation.
Only IEEE basic operations and correctly rounded sqrt are assumed.
No empirical floating error measurement is used as a bound.
"""
from fractions import Fraction as F
from pathlib import Path
import json, math, hashlib

OUT=Path(__file__).resolve().parent
u=F(1,2**53)
ETA=F(1,2**1074)  # absolute allowance for every rounded basic operation
def sqrt_bounds(x):
    assert x>=0
    den=2**100
    m=math.isqrt(x.numerator*den*den//x.denominator)
    return F(m,den),F(m+1,den)
def sqrthi(x):return sqrt_bounds(x)[1]
def sqrtlo(x):return sqrt_bounds(x)[0]

class B:
    def __init__(self,l,h=None,e=0):
        self.l=F(l);self.h=F(l if h is None else h)
        ee=F(e);den=2**100
        self.e=F(-((-ee.numerator*den)//ee.denominator),den)
        assert self.l<=self.h and self.e>=0
    def mag(self):return max(abs(self.l),abs(self.h))
    def clip(self,l,h):
        self.l=max(self.l,F(l));self.h=min(self.h,F(h));assert self.l<=self.h
        return self
    def __add__(self,o):
        o=asb(o); l=self.l+o.l;h=self.h+o.h;e=self.e+o.e
        return B(l,h,e+u*(max(abs(l),abs(h))+e)+ETA)
    __radd__=__add__
    def __neg__(self):return B(-self.h,-self.l,self.e)
    def __sub__(self,o):return self+-asb(o)
    def __rsub__(self,o):return asb(o)+-self
    def __mul__(self,o):
        o=asb(o);vv=[self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h]
        e=self.mag()*o.e+o.mag()*self.e+self.e*o.e
        l,h=min(vv),max(vv)
        return B(l,h,e+u*(max(abs(l),abs(h))+e)+ETA)
    __rmul__=__mul__
    def __truediv__(self,o):
        o=asb(o);assert o.l>o.e
        vv=[self.l/o.l,self.l/o.h,self.h/o.l,self.h/o.h]
        l,h=min(vv),max(vv)
        e=(self.e+self.mag()*o.e/o.l)/(o.l-o.e)
        return B(l,h,e+u*(max(abs(l),abs(h))+e)+ETA)
    def __rtruediv__(self,o):return asb(o)/self
    def sqrt(self):
        assert self.l>self.e
        l,h=sqrtlo(self.l),sqrthi(self.h)
        e=self.e/(l+sqrtlo(self.l-self.e))
        return B(l,h,e+u*(h+e)+ETA)

def asb(x):return x if isinstance(x,B) else B(x)
def report(x):return dict(lo=str(x.l),hi=str(x.h),error=str(x.e),error_diagnostic=float(x.e))

def main():
    # Node generation: trig error <=2^-40; affine patch mapping error <2^-44.
    uv=B(-1,1,F(1,2**44));vv=B(-1,1,F(1,2**44))
    u2=(uv*uv).clip(0,1);v2=(vv*vv).clip(0,1)
    b=1+u2+v2;a=1+u2*u2+v2*v2
    disc=(b*b+4*a).clip(5,21)
    s=(2/(b+disc.sqrt())).sqrt().clip(F(513,1000),F(787,1000))
    s2=s*s;s3=s2*s;s4=s2*s2
    fs=4*a*s3+2*b*s
    su=-(4*u2*uv*s4+2*uv*s2)/fs
    sv=-(4*v2*vv*s4+2*vv*s2)/fs
    # Union of coordinate/component bounds; no correlations are presumed.
    xx=[s,s*uv,s*vv]
    xu=[su,su*uv+s,su*vv]
    xv=[sv,sv*uv,sv*vv+s]
    ey=max(z.e for z in xx); ed=max(z.e for z in xu+xv)
    # True REAL slice bounds: ||dy/du||,||dy/dv||<=s<.787<1.
    # If x=u^2,z=v^2, then b*x<=2*a; writing s_u=-s*u*c,
    # c=(2*u^2*s^2+1)/(2*a*s^2+b), gives 0<=c*b<=2 and
    # ||y_u||^2=s^2[1+u^2*c*(c*b-2)]<=s^2.
    # This sharpening is not used for the complex analytic bound.
    y=B(-F(89,100),F(89,100),ey);yd=B(-1,1,ed)
    source=B(-F(67,100),F(67,100))
    dif=y-source
    dif2=(dif*dif).clip(0,F(156,100)**2)
    rr2=(dif2+dif2+dif2).clip(F(196,1000)**2,F(156,100)**2)
    rr=rr2.sqrt()
    kap=B(F(19737,1600),e=13*u)
    phase=kap*rr
    trig=B(-1,1,phase.e+F(1,2**40))
    pi=B(F(3141592653589793,10**15),F(3141592653589794,10**15),F(1,2**51))
    denom=4*pi*rr
    vr=trig/denom;vi=trig/denom
    # Actual weighted-first graph, source by source. Coefficients are exact
    # dyadics. No unweighted/weighted graph identification or reorder
    # allowance is needed. Every operation gets the absolute ETA term.
    inv=1/rr
    dot=(dif*yd+dif*yd+dif*yd).clip(-F(156,100),F(156,100))
    input_bytes=(OUT/'FINITE_FIELD_EXACT_INPUT_001.json').read_bytes()
    data=json.loads(input_bytes)
    weights=[tuple(F(float.fromhex(v)) for v in row) for row in data['coefficients_hex']]
    C=F(2320);N=len(weights);assert N==2500
    mags=[F(0)]*4;errors=[F(0)]*4
    for cr,ci in weights:
        wr=vr*cr-vi*ci
        wi=vr*ci+vi*cr
        fr=(-wr*inv-wi*kap)/rr
        fi=(wr*kap-wi*inv)/rr
        outputs=(wr,wi,fr*dot,fi*dot)
        for j,z in enumerate(outputs):
            mags[j]+=z.mag();errors[j]+=z.e
    # For any binary addition tree with N leaves and depth <=N, errors from
    # precomputed leaves contribute sum(e); the addition roundoff is bounded
    # by gamma_N sum(M+e), and absolute underflow by N*ETA/(1-N*u).
    gam=N*u/(1-N*u)
    sums=[B(-m,m,e+gam*(m+e)+N*ETA/(1-N*u)) for m,e in zip(mags,errors)]
    # Incident field and its chart derivatives, with the same trig routine.
    iphase=kap*y
    ip=B(-1,1,iphase.e+F(1,2**40))
    ipd=kap*ip*yd
    outs=[ip+sums[0],ip+sums[1],ipd+sums[2],ipd+sums[3]]
    # abs is exact and 1-Lipschitz; the final l1 addition is rounded.
    val_e=outs[0].e+outs[1].e+u*(outs[0].mag()+outs[1].mag()+outs[0].e+outs[1].e)+ETA
    der_e=outs[2].e+outs[3].e+u*(outs[2].mag()+outs[3].mag()+outs[2].e+outs[3].e)+ETA
    diagnostic=dict(value_error=float(val_e),derivative_error=float(der_e),
                    coordinate_error=float(ey),chart_derivative_error=float(ed),
                    distance_error=float(rr.e),kernel_error=float(vr.e),weighted_derivative_sum_error=float(max(sums[2].e,sums[3].e)))
    print(json.dumps(diagnostic),flush=True)
    if not (val_e<F(1,10000) and der_e<F(1,10000)):
        (OUT/'IEEE_AUDIT_FAILURE_002.json').write_text(json.dumps(diagnostic,indent=2),encoding='utf8')
    assert val_e<F(1,10000)
    assert der_e<F(1,10000)
    csum=sum((abs(F(float.fromhex(a)))+abs(F(float.fromhex(b))) for a,b in data['coefficients_hex']),F(0))
    assert csum<C
    # A priori sin/cos error: m<=42, pi/2 error <2^-52, range-reduction
    # arithmetic <2^-44; Horner <=40 operations with intermediate |p|<2.
    # Rounded coefficient errors total <20u. Taylor remainder on |r|<.787.
    rem=F(787,1000)**18/F(math.factorial(18))
    trig_err=42*F(1,2**52)+F(1,2**44)+F(40)*u/(1-40*u)*4+20*u+rem+1000*ETA
    assert trig_err<F(1,2**40)
    res=dict(status='EXACT_RATIONAL_FORWARD_ERROR_AUDIT',
             assumptions=['IEEE-754 binary64 round-to-nearest basic arithmetic and square root with gradual underflow; no overflow','numpy real reductions use binary64 additions (arbitrary order covered)','sine/cosine from displayed Taylor routine only'],
             operation_order='EXACT_ACTUAL_WEIGHTED_FIRST_GRAPH_PER_SOURCE',
             per_operation_absolute_error='2^-1074; retained by upward 100-bit dyadic rounding',
             source_input_sha256=hashlib.sha256(input_bytes).hexdigest(),
             evaluated_script_sha256=hashlib.sha256((OUT/'certify_surface_002.py').read_bytes()).hexdigest(),
             audit_script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             coordinate_error=report(B(0,e=ey)),chart_derivative_error=report(B(0,e=ed)),
             distance=report(rr),phase=report(phase),kernel_real=report(vr),
             weighted_sum_errors=[str(z.e) for z in sums],
             value_l1_error_hex_rational=[hex(val_e.numerator),hex(val_e.denominator)],
             derivative_l1_error_hex_rational=[hex(der_e.numerator),hex(der_e.denominator)],
             value_l1_error_diagnostic=float(val_e),derivative_l1_error_diagnostic=float(der_e),
             coefficient_l1_components=[csum.numerator,csum.denominator],
             trig_error=[trig_err.numerator,trig_err.denominator],allowed_error=[1,10000])
    (OUT/'IEEE_ERROR_AUDIT_002.json').write_text(json.dumps(res,indent=2),encoding='utf8')
    print(json.dumps({k:v for k,v in res.items() if k in ['status','value_l1_error_diagnostic','derivative_l1_error_diagnostic','allowed_error']}))

if __name__=='__main__':main()
