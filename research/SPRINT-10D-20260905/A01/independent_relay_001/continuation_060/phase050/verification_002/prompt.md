Run_id: 20260918T043956Z_6fdd3625f961. Statement: # Exact rejection of two specified fixed-plane field/wall trials

This is a scoped construction audit, not an inverse-scattering uniqueness theorem, a counterpair, or a certification of the numerical optimizer. The exact coefficient data for the two named trials pa2 and pb3 are the complete `candidate_inputs.json` reproduced in the proof. Every decimal string is an EXACT rational number. No historical theorem or numerical convergence assertion is a premise.

Set k=1,d=e3, mu=x3/|x|. Let P_l(1)=1 be the Legendre polynomial and h_l=h_l^(1) the outgoing spherical Hankel function. For each of the two supplied records define

f(mu)=sum_(n=0)^6 f_n P_n(mu), g(mu)=sum_(n=0)^6 g_n P_n(mu), sigma(v)=1/(1+exp(-v)),
R_a(mu)=5+7 sigma(f(mu)), R_b(mu)=R_a(mu)+4/5+5 sigma(g(mu)),
U(r,mu)=exp(i r mu)+sum_(l=0)^24 c_l h_l(r)P_l(mu)/h_l(3).

Use the exact real logistic function, not a floating clipped implementation. Let D_j be the radial solid bounded by r=R_j(mu), including the origin.

(A) For BOTH records these are distinct nonempty bounded open one-sided real-analytic, hence C-infinity, obstacles with connected exteriors. For all real mu, 5<R_a<12, R_b<89/5 and R_b-R_a>4/5. The specified U solves the homogeneous Helmholtz equation throughout R3 minus{0}; U-exp(i x3) is outgoing. Its incident plane has coefficient exactly one. None of this asserts a Dirichlet trace condition.

(B) On the WHOLE outer-wall trace the following particular values are rigorously enclosed:

pa2: at mu=-1891/2048 and r=R_b(mu), 0.012<Re U<0.013 and -1.696<Im U<-1.695.

pb3: at mu=-1913/2048 and r=R_b(mu), -1.024<Re U<-1.023 and 1.571<Im U<1.572.

Thus each specified outer trace is nonzero, and the corresponding field/wall triple fails the exact second whole-zero-wall condition. The full plane and ALL25 outgoing terms are included. The standalone exact outward integer-interval program, full input and actual output are supplied. No sampled small residual, nonlinear solver, finite-difference Jacobian or quadrature is used to prove these inequalities.

(C) For either specified field and either specified wall, zero extension from its exterior G has the exact distributional formula

(Delta+1)(1_G U)=(partial_n U)delta_(partial D)+div(U n delta_(partial D)),

where n points from the solid into G. In particular the outer-wall second term cannot be dropped: its nonzero trace on an open patch is certified by (B). This is a retained-source statement, not a statement about a sound-soft scattering solution.

Scope: these conclusions reject the TWO SPECIFIED proposed common fields, not these two geometries paired with every possible different field. They do not exclude an infinite outgoing correction or another geometry, and do not prove the two actual Dirichlet far fields unequal. They supply no full-class uniqueness, exact original pair, physical sequence or global impossibility. The original Goal remains unresolved.
. Proof:
# Complete standalone proof of the specified trial rejection

## Exact input convention and dependencies

The appended complete JSON lists two arrays of25 complex coefficients and two arrays of7 real coefficients for each record. A string such as `-2.31e-5` means that rational number exactly. It does not mean an unknown interval around a floating result. The arrays DEFINE the two trials; the optimizer which suggested them is not needed to reconstruct or prove this statement. Likewise the selected rational angular points are part of the definition of the test, not a conjectured location of a maximum.

The appended script uses only Python standard-library integer arithmetic, fractions, factorials and JSON/text I/O. No transcendental library evaluation enters the certificate. Everything required to run it is reproduced below. The displayed interval output was actually produced by that program. There is no carrying external inverse theorem, no imported verdict and no hidden parent file. Elementary differentiation, the divergence theorem, and the definitions of the elementary exponential/trigonometric functions are used with their explicit remainder estimates below.

## Lemma 1: the intended geometry

For each finite real polynomial f,g the function sigma(t)=1/(1+e^-t) is real analytic for real t and strictly between0 and1. Composing it with P_n(mu) gives a real-analytic function on S2, since mu=omega3 is a globally analytic coordinate function on the sphere (no singular division is used at the poles). The stated strict bounds on R_a,R_b and their gap follow directly.

Define D_R={0} union {r omega:0<r<R(omega)}. Since min R>5, this is open also at0. It is bounded and star shaped, with smooth compact boundary r=R(omega). Near that boundary F(x)=|x|-R(x/|x|) is analytic and its radial derivative is1, so its differential is nonzero. F<0 is precisely the solid side locally; hence the boundary is one-sided and analytic. The exterior is connected: move radially from any exterior point to a sphere of radius greater than max R and then along that sphere. The boundary radii are separated by more than4/5, so the solids are distinct; in fact, closure(D_a) is contained in D_b. The solid closures overlap. Only a construction subclass is being examined; this is not an asserted reduction of arbitrary original obstacles.

## Lemma 2: the complete field and radiation

One may define h_0(r)=-i e^(ir)/r, h_1(r)=-e^(ir)(1+i/r)/r and
h_(l+1)=(2l+1)h_l/r-h_(l-1).
These are the outgoing spherical Hankel functions in the convention used throughout. The first two solve r2 h''+2r h'+[r2-l(l+1)]h=0 for l=0,1. Differentiating the recurrence gives, by induction,
h_l'=l h_l/r-h_(l+1).
For clarity, when this is known at l and l-1, differentiate h_(l+1)=(2l+1)h_l/r-h_(l-1), substitute those derivative identities and replace h_(l-1) by (2l+1)h_l/r-h_(l+1). The result is h_(l+1)'=h_l-(l+2)h_(l+1)/r, which equals (l+1)h_(l+1)/r-h_(l+2) by the next recurrence. Another differentiation of h_l'=l h_l/r-h_(l+1), followed by that same identity and recurrence, gives the radial ODE for every l.

The real polynomials P_0=1,P_1=mu and (l+1)P_(l+1)=(2l+1)mu P_l-l P_(l-1) obey
((1-mu2)P_l')'+l(l+1)P_l=0.
This identity can be checked directly from Rodrigues' formula P_l=(2^l l!)^-1 d^l/dmu^l (mu2-1)^l, which also yields the displayed recurrence and normalization. Consequently separation in spherical coordinates gives (Delta+1)[h_l(r)P_l(mu)]=0. The plane exp(i r mu)=exp(i x3) solves the same equation exactly.

Induction in the h recurrence writes each h_l as e^(ir)/r times a finite polynomial in1/r with leading constant (-i)^(l+1). Hence h_l=O(r^-1) and h_l'-i h_l=O(r^-2), uniformly in angle after multiplication by fixed P_l. A finite sum is therefore outgoing with the usual Sommerfeld condition. Its angular dependence has no artificial truncation of the INCIDENT plane: exp(i x3) remains exact. The source singularity0 lies inside both trial solids.

All h_l(3), l=0,...,24, are nonzero. This is also certified directly, without importing a Bessel zero theorem: in each complex division the appended program encloses Re(h_l(3))^2+Im(h_l(3))^2 in a strictly positive interval and asserts that its lower endpoint is positive. The induction establishing the validity of these intervals is given next. Thus every normalization in the stated field is well-defined.

## Lemma 3: exact arithmetic enclosures

Put Q=2^256. An interval (a,b) in the script means [a/Q,b/Q], with integer a<=b. Exact rational conversion floors the lower endpoint and ceilings the upper endpoint. Addition/subtraction and sign reversal are exact outward operations. Multiplication takes the minimum/maximum of the four integer products and divides by Q with outward rounding. Reciprocal of an interval not containing0 reverses its endpoints and divides Q2 by them with the same floor/ceiling rules; the formula works on either side of0. All division is multiplication by this enclosed reciprocal. These rules prove inclusion by induction through the entire code. Complex multiplication/division is expressed in these real interval operations; a complex denominator is divided using its strictly positive squared modulus, explicitly checked before division. An interval product of a quantity with itself may overestimate its square, but this cannot invalidate inclusion, and the positivity assertion actually succeeds in every required case.

Trigonometry: all calls have |x|<=20, checked by the enclosing interval endpoints. The script sums101 sine terms, through degree201, and101 cosine terms, through degree200, by their exact Taylor recurrences. Real derivatives of sine/cosine have absolute value at most1, so Taylor's theorem bounds the remainders respectively by20^202/202! and20^201/201!. Their ceilings in units of1/Q are added to both sides of the interval result. This is a bound for the complete transcendental functions, not a finite trigonometric replacement.

Exponential: for0<=x<=101, exp_pos sums terms n=0,...,500, each by its exact positive recurrence. Beginning at n=501, subsequent term ratios are bounded by x/502<1. Therefore the entire omitted positive tail is at most term_501/(1-x/502). The interval implementation includes that upper bound and retains the finite sum as a lower bound. For negative x, use e^x=1/e^-x. If the input interval straddles0, monotonicity gives an enclosure from the positive calculation at the largest absolute endpoint and its reciprocal.

For the logistic function, arguments certified >=100 give 1-2^-100<sigma(x)<1, and arguments <=-100 give 0<sigma(x)<2^-100. This follows from e>2 and 1/(1+e^x)<e^-x. The code rounds these intervals outward. In the remaining case it uses the just-proved exponential enclosure in1/(1+e^-x); the interval magnitude is checked to be at most101. Thus the intended UNCLIPPED logistic graph is enclosed even for extremely large coefficients. The binary64 clipping used in exploratory optimization is absent here.

Legendre values at the rational test point are computed by the exact rational recurrence. Exact coefficient strings are converted to outward intervals, and the finite polynomial f,g are evaluated with those exact P_l values. The resulting radial intervals enclose the exact graph point. The h recurrence with enclosed sine and cosine encloses every h_l there and at3. Complex interval arithmetic then encloses the entire specified U, retaining all25 terms and the exact plane through the trigonometric enclosure of r mu.

No infinite outgoing tail is claimed: the proposed fields in this statement are DEFINED by25 outgoing terms. The entire incoming plane and the transcendental functions do have complete Taylor/exponential remainders, as just proved. No finite optimizer or sampled quadrature is part of this arithmetic argument.

## Lemma 4: interpretation of the actual output

For pa2 the code evaluates mu=-1891/2048 on the outer wall and returns outward decimal intervals
r in[8.479497452721,8.479497452722],
Re U in[0.012272686039,0.012272686040],
Im U in[-1.695385182027,-1.695385182026].

For pb3 at mu=-1913/2048 it returns
r in[11.114025671049,11.114025671050],
Re U in[-1.023076110280,-1.023076110279],
Im U in[1.571659915063,1.571659915064].

The complete integer endpoints, not just these displays, are supplied below. Display conversion floors the lower endpoint times10^12 and ceilings the upper endpoint times10^12, then formats those integers without rounding. Hence these decimal displays are outward too. They imply every strict coarser inequality in the statement. The script additionally asserts that at least one component has absolute value strictly greater than1/2. In particular neither whole outer trace is zero. Continuity makes the corresponding trace nonzero on a relatively open outer-wall patch.

## Lemma 5: retained surface distributions

For a trial wall with exterior G, U is smooth through a neighborhood of the wall and homogeneous in G. For a compactly supported smooth test function phi, integration by parts in G (an outer sphere beyond its support adds nothing) gives

< (Delta+1)(1_G U),phi > = integral_G U(Delta+1)phi
= integral_(partial D) [phi partial_n U-U partial_n phi].

The exterior domain's outward normal on the obstacle is -n. By the definition of distributional divergence this is exactly
(partial_n U)delta_(partial D)+div(U n delta_(partial D)).

On an open patch where U is nonzero the second distribution cannot be discarded. Choose a test function with zero value on the wall and an arbitrary prescribed smooth compactly supported normal derivative there; the first distribution pairs to0 and the second pairs to the nonzero functional -integral U partial_n phi. Such tests exist in a tubular coordinate patch. This argument retains the complex signs and does not declare a moment condition to remove a source.

## Conclusion and first unsupported physical implication

Lemmas1--5 prove exactly(A)--(C). They reject the two specific finite-field/common-wall proposals, with unchanged coefficient-one incidence. They do not identify either finite field with the actual Dirichlet solution of an old wall whose trace is nonzero. In particular they do not prove that the actual two Dirichlet far fields of the proposed geometries differ: that would require their actual solutions. Another infinite response on those geometries, or another geometry, is not excluded.

The first unsupported physical implication in the exploratory construction is the passage from optimized finite trace equations to an actual common outgoing field with both complete zero traces. In these two trials even the specified finite outer trace fails by the explicit inequalities, so no infinite-correction theorem is applied or asserted. This exact rejection is a construction audit only; it closes no original general uniqueness gap. No final original-problem audit or formalization is claimed.

## Reproduction

Place the complete appended JSON as candidate_inputs.json and the complete appended Python as exact_trace.py in one directory. Execute with an installed Python3 interpreter. It writes exact_trace.json and prints the same object. Only standard-library exact integer operations are required. Compare every mathematical field of the actual appended output. The preceding optimizer is unnecessary and is expressly outside this verification candidate.


# Complete exact candidate definitions

```json
{
  "definition": "Exact decimal-rational coefficients; unclipped real logistic graphs; pure coefficient-one plane",
  "candidates": [
    {
      "case": "pa2",
      "M": 24,
      "N": 6,
      "side": 1,
      "mu_numerator": -1891,
      "mu_denominator": 2048,
      "c": [
        [
          "0.1835131937004628",
          "-0.17288767190250673"
        ],
        [
          "-0.5878635941591349",
          "-0.5080786477962543"
        ],
        [
          "1.8118283462832063",
          "-0.5546684270378528"
        ],
        [
          "0.48957927161941306",
          "-0.07245823553209378"
        ],
        [
          "0.41110008934722114",
          "5.893599704895984"
        ],
        [
          "-12.889156327864669",
          "-7.806403356305762"
        ],
        [
          "33.59030714690415",
          "-18.44949580913073"
        ],
        [
          "-32.90354410127394",
          "90.22283516132303"
        ],
        [
          "-28.234365451773826",
          "-212.81387197788567"
        ],
        [
          "246.8171044751339",
          "336.70649143881974"
        ],
        [
          "-669.5507737694024",
          "-211.42647844878752"
        ],
        [
          "1129.3477882076033",
          "-612.8520058292146"
        ],
        [
          "-933.1698383838755",
          "2662.713244728238"
        ],
        [
          "-1031.5824498151353",
          "-5836.687546894917"
        ],
        [
          "5916.459881586155",
          "8843.732943422352"
        ],
        [
          "-13522.167944616958",
          "-7853.93528808347"
        ],
        [
          "20177.565964845668",
          "-2339.9131220848894"
        ],
        [
          "-19038.196004229954",
          "27501.82864494796"
        ],
        [
          "-896.4891067914773",
          "-67971.38001656458"
        ],
        [
          "41917.777599165485",
          "116632.23741610469"
        ],
        [
          "-102589.25304231983",
          "-156659.246903775"
        ],
        [
          "151242.49533731915",
          "168420.17198309398"
        ],
        [
          "-173963.64646442872",
          "-144396.46077795836"
        ],
        [
          "132704.75014845628",
          "89299.90304646576"
        ],
        [
          "-75441.88118688419",
          "-37264.49077514648"
        ]
      ],
      "f": [
        "-11.562969559631233",
        "-9.791664308821655",
        "11.910773265125563",
        "15.505351678574582",
        "0.6026259091733404",
        "-6.479871575456428",
        "-3.325761987159478"
      ],
      "g": [
        "-738.5418989146938",
        "-312.26851401902985",
        "877.4641187101761",
        "-29.76956406019466",
        "-845.3599253832792",
        "-381.0786819258352",
        "-16.48603091125569"
      ]
    },
    {
      "case": "pb3",
      "M": 24,
      "N": 6,
      "side": 1,
      "mu_numerator": -1913,
      "mu_denominator": 2048,
      "c": [
        [
          "0.6517935021808868",
          "-0.39578070747250743"
        ],
        [
          "-1.4145395441453232",
          "-0.47285759055736"
        ],
        [
          "1.7572691709746275",
          "0.06987226553101071"
        ],
        [
          "2.953307946943895",
          "0.29886846362129016"
        ],
        [
          "-1.8492750380942398",
          "0.044329482114852645"
        ],
        [
          "-16.573991652822478",
          "11.808391892258118"
        ],
        [
          "1.8056604657681206",
          "-67.6573905996785"
        ],
        [
          "349.10979322429057",
          "63.149034139322126"
        ],
        [
          "-1034.347554190297",
          "1160.9474291111749"
        ],
        [
          "-2829.772020348397",
          "-4167.501524313458"
        ],
        [
          "15738.455626855543",
          "-7879.684554717074"
        ],
        [
          "12990.902673323115",
          "45979.92126605853"
        ],
        [
          "-100102.62354408641",
          "36316.71366540419"
        ],
        [
          "-30722.997548206036",
          "-153425.3309378193"
        ],
        [
          "-15981.980122237974",
          "66727.96899203716"
        ],
        [
          "-298860.14443311037",
          "-862215.4311515741"
        ],
        [
          "5577986.674953425",
          "-1096407.3306149563"
        ],
        [
          "3914205.6916862507",
          "22481520.22000399"
        ],
        [
          "-63699694.32357966",
          "36669620.92434351"
        ],
        [
          "-75037297.08365221",
          "-108382563.94151111"
        ],
        [
          "281069966.3714351",
          "-194640696.53174978"
        ],
        [
          "375685431.04332405",
          "516237861.0748916"
        ],
        [
          "-1087521056.323848",
          "1619109295.4798234"
        ],
        [
          "-2649125200.6353316",
          "1462341207.5931823"
        ],
        [
          "-1629021660.7604618",
          "393164006.12557596"
        ]
      ],
      "f": [
        "0.10411203726530169",
        "0.6682913564016499",
        "-0.8830212676899738",
        "0.3542062418225454",
        "-0.16834418512389943",
        "0.22607507548696767",
        "0.5738526081898078"
      ],
      "g": [
        "-301.67419206194376",
        "-505.29715956861827",
        "-108.48756324902648",
        "310.76490068732795",
        "362.4301140279916",
        "187.04171805605847",
        "45.65267356583812"
      ]
    }
  ]
}
```


# Complete exact interval program

```python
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

```


# Actual exact certificate output

```json
{
  "arithmetic": "exact outward integer intervals",
  "BITS": 256,
  "sine_cosine_terms": 101,
  "positive_exp_terms": 501,
  "status": "EXACT_REJECTION_OF_SPECIFIED_FINITE_FIELD_WALL_TRIPLES_ONLY",
  "records": [
    {
      "case": "pa2",
      "mu": [
        -1891,
        2048
      ],
      "side": 1,
      "radius": {
        "lo_integer": "981858725733169197330817914518432516662171452817042717867036432670428655529211",
        "hi_integer": "981858725733169197330817914518432516662171452817042717867036432670428655529564",
        "denominator_power_of_two": 256,
        "decimal_lower": "8.479497452721",
        "decimal_upper": "8.479497452722"
      },
      "real_trace": {
        "lo_integer": "1421079957049871404633136886479251180411915973092715103176340989935547154454",
        "hi_integer": "1421079957049871404633136886479251180411915973510063092298317264553905414060",
        "denominator_power_of_two": 256,
        "decimal_lower": "0.012272686039",
        "decimal_upper": "0.012272686040"
      },
      "imag_trace": {
        "lo_integer": "-196312192288778347148820093999871443527794277346247608155794760467715276281245",
        "hi_integer": "-196312192288778347148820093999871443527794277346040370359081506864330444634356",
        "denominator_power_of_two": 256,
        "decimal_lower": "-1.695385182027",
        "decimal_upper": "-1.695385182026"
      },
      "max_component_strictly_greater_than_half": true,
      "all_25_normalizing_denominators_positive": true
    },
    {
      "case": "pb3",
      "mu": [
        -1913,
        2048
      ],
      "side": 1,
      "radius": {
        "lo_integer": "1286916252287974964782556340198206292060827963456746279895961901781969971950573",
        "hi_integer": "1286916252287974964782556340198206292060827963456746279895961901781969971950800",
        "denominator_power_of_two": 256,
        "decimal_lower": "11.114025671049",
        "decimal_upper": "11.114025671050"
      },
      "real_trace": {
        "lo_integer": "-118464120258058661456211591286852509911330050021198100521254753534259419596568",
        "hi_integer": "-118464120258058661456211591286852509911330050014672911638723939637740068025630",
        "denominator_power_of_two": 256,
        "decimal_lower": "-1.023076110280",
        "decimal_upper": "-1.023076110279"
      },
      "imag_trace": {
        "lo_integer": "181985785135727628736769556531121012835095006104039460933071313783690046084788",
        "hi_integer": "181985785135727628736769556531121012835095006105630373097988399750529231858981",
        "denominator_power_of_two": 256,
        "decimal_lower": "1.571659915063",
        "decimal_upper": "1.571659915064"
      },
      "max_component_strictly_greater_than_half": true,
      "all_25_normalizing_denominators_positive": true
    }
  ]
}
```


Use AGENTS.md to verify the above proof for the statement.