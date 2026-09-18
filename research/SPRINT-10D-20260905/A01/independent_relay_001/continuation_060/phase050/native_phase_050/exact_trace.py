"""Exact integer outward intervals for the specified finite trial fields.
No floating arithmetic, platform trig, nonlinear solver or external package.
Input decimal strings mean EXACT rational numbers. All raw interval endpoints
are integers divided by 2**BITS; displayed decimals are outward, too.
"""
import json,math,pathlib
from fractions import Fraction

BITS=256
Q=1<<BITS


def ceildiv(a,b):return -((-a)//b)


class I:
    def __init__(self,lo,hi=None):
        self.lo=lo;self.hi=lo if hi is None else hi
        assert self.lo<=self.hi
    @staticmethod
    def rational(x):
        f=Fraction(x);return I(f.numerator*Q//f.denominator,ceildiv(f.numerator*Q,f.denominator))
    def __add__(a,b):
        if not isinstance(b,I):b=I.rational(b)
        return I(a.lo+b.lo,a.hi+b.hi)
    __radd__=__add__
    def __neg__(a):return I(-a.hi,-a.lo)
    def __sub__(a,b):return a+-b if isinstance(b,I) else a+-I.rational(b)
    def __rsub__(a,b):return I.rational(b)+-a
    def __mul__(a,b):
        if not isinstance(b,I):b=I.rational(b)
        v=[a.lo*b.lo,a.lo*b.hi,a.hi*b.lo,a.hi*b.hi]
        return I(min(v)//Q,ceildiv(max(v),Q))
    __rmul__=__mul__
    def reciprocal(a):
        assert a.lo>0 or a.hi<0,'division interval contains zero'
        return I(Q*Q//a.hi,ceildiv(Q*Q,a.lo))
    def __truediv__(a,b):
        if not isinstance(b,I):b=I.rational(b)
        return a*b.reciprocal()
    def __rtruediv__(a,b):return I.rational(b)*a.reciprocal()
    def widen(a,e):return I(a.lo-e,a.hi+e)


ZERO=I(0);ONE=I(Q)


def cmul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cadd(a,b):return (a[0]+b[0],a[1]+b[1])
def cscale(a,b):return (a[0]*b,a[1]*b)
def cdiv(a,b):
    den=b[0]*b[0]+b[1]*b[1]
    assert den.lo>0
    return ((a[0]*b[0]+a[1]*b[1])/den,(a[1]*b[0]-a[0]*b[1])/den)


def sincos(x):
    assert max(abs(x.lo),abs(x.hi))<=20*Q
    xx=x*x
    ts=x;tc=ONE;ss=ts;cc=tc
    for m in range(1,101):
        ts=-ts*xx/((2*m)*(2*m+1));tc=-tc*xx/((2*m-1)*(2*m))
        ss=ss+ts;cc=cc+tc
    # Taylor remainder with |all real sine/cosine derivatives|<=1.
    es=ceildiv(Q*20**202,math.factorial(202))
    ec=ceildiv(Q*20**201,math.factorial(201))
    return ss.widen(es),cc.widen(ec)


def exp_pos(x):
    assert 0<=x.lo<=x.hi<=101*Q
    term=ONE;total=ONE
    for n in range(1,501):
        term=term*x/n;total=total+term
    nextterm=term*x/501
    tail=nextterm/(ONE-x/502)
    return I(total.lo,total.hi+tail.hi)


def exponential(x):
    if x.lo>=0:return exp_pos(x)
    if x.hi<=0:return exp_pos(-x).reciprocal()
    t=exp_pos(I(0,max(-x.lo,x.hi)))
    return I(t.reciprocal().lo,t.hi)


def sigmoid(x):
    # e>2 gives e^-100<2^-100. These are outward mathematical intervals,
    # unlike the exploratory binary64 exponent clipping.
    error=ceildiv(Q,1<<100)
    if x.lo>=100*Q:return I(Q-error,Q)
    if x.hi<=-100*Q:return I(0,error)
    assert x.lo>=-101*Q and x.hi<=101*Q
    return (ONE+exponential(-x)).reciprocal()


def legendre(n,x):
    p=[Fraction(1)]
    if n:p.append(x)
    for l in range(1,n):p.append(((2*l+1)*x*p[-1]-l*p[-2])/(l+1))
    return p


def hankel(n,r):
    ss,cc=sincos(r)
    h=[(ss/r,-cc/r)]
    if n:
        h.append((-cc/r+ss/(r*r),-ss/r-cc/(r*r)))
    for l in range(1,n):
        f=(2*l+1)/r
        h.append((f*h[-1][0]-h[-2][0],f*h[-1][1]-h[-2][1]))
    return h


def decimal_fixed(n,places=12):
    sign='-' if n<0 else '';s=str(abs(n)).rjust(places+1,'0')
    return sign+s[:-places]+'.'+s[-places:]


def output(x):
    return {'lo_integer':str(x.lo),'hi_integer':str(x.hi),'denominator_power_of_two':BITS,
            'decimal_lower':decimal_fixed(x.lo*10**12//Q),
            'decimal_upper':decimal_fixed(ceildiv(x.hi*10**12,Q))}


def run(data):
    records=[]
    for item in data['candidates']:
        M=item['M'];mu=Fraction(item['mu_numerator'],item['mu_denominator']);p=legendre(M,mu)
        f=sum((I.rational(v)*p[l] for l,v in enumerate(item['f'])),ZERO)
        g=sum((I.rational(v)*p[l] for l,v in enumerate(item['g'])),ZERO)
        ra=5+7*sigmoid(f);rb=ra+Fraction(4,5)+5*sigmoid(g)
        rr=[ra,rb][item['side']]
        hr=hankel(M,rr);h0=hankel(M,I.rational(3))
        ss,cc=sincos(rr*mu);u=(cc,ss)
        for l,(cr,ci) in enumerate(item['c']):
            z=(I.rational(cr),I.rational(ci))
            u=cadd(u,cscale(cdiv(cmul(z,hr[l]),h0[l]),p[l]))
        # A nonzero real or imaginary component suffices to reject the proposed whole trace.
        distances=[max(v.lo,-v.hi,0) for v in u]
        assert max(distances)>Q//2
        records.append({'case':item['case'],'mu':[item['mu_numerator'],item['mu_denominator']],
                        'side':item['side'],'radius':output(rr),'real_trace':output(u[0]),'imag_trace':output(u[1]),
                        'max_component_strictly_greater_than_half':True,
                        'all_25_normalizing_denominators_positive':True})
    return {'arithmetic':'exact outward integer intervals','BITS':BITS,'sine_cosine_terms':101,'positive_exp_terms':501,
            'status':'EXACT_REJECTION_OF_SPECIFIED_FINITE_FIELD_WALL_TRIPLES_ONLY','records':records}


if __name__=='__main__':
    base=pathlib.Path(__file__).resolve().parent
    data=json.loads((base/'candidate_inputs.json').read_text(encoding='utf8'))
    result=run(data)
    (base/'exact_trace.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    print(json.dumps(result,indent=2))
