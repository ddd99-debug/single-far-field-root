"""Nonauthor corroboration: rational oracles, not a universal library proof.

Read only the captured sources; write this audit's own evidence. The analytic
reasoning establishing universal enclosure is documented in RESULT.md.
"""
from pathlib import Path
from fractions import Fraction as Q
from decimal import Decimal
from math import factorial
import random, sys, json, hashlib

BASE = Path(__file__).resolve().parent
SNAP = BASE / 'snapshot_20260909_01'
sys.path.insert(0, str(SNAP))
sys.dont_write_bytecode = True
from interval_core_v1 import I, sincos

count = {}
def encloses(v, lo, hi):
    assert Q(v.a) <= lo <= hi <= Q(v.b), (v.aslist(), str(lo), str(hi))

rng = random.Random(20260909)
def decimal_random():
    return Decimal(f'{rng.randrange(-10**65, 10**65)}e{rng.randrange(-70, -30)}')

for _ in range(1000):
    a,b = sorted([decimal_random(), decimal_random()])
    c,d = sorted([decimal_random(), decimal_random()])
    x,y = I(a,b),I(c,d)
    aq,bq,cq,dq = map(Q,[a,b,c,d])
    encloses(x+y, aq+cq, bq+dq)
    encloses(x-y, aq-dq, bq-cq)
    products=[s*t for s in [aq,bq] for t in [cq,dq]]
    encloses(x*y,min(products),max(products))
    squares=[aq*aq,bq*bq]
    encloses(x.sq(), 0 if aq<=0<=bq else min(squares), max(squares))
    if not cq<=0<=dq:
        quotients=[s/t for s in [aq,bq] for t in [cq,dq]]
        encloses(x/y,min(quotients),max(quotients))
        count['division_cases']=count.get('division_cases',0)+1
    p=I(min(a.copy_abs(),b.copy_abs()),max(a.copy_abs(),b.copy_abs()))
    r=p.sqrt()
    assert 0<=Q(r.a) and Q(r.a)**2<=Q(p.a) and Q(r.b)**2>=Q(p.b)
count['random_interval_cases']=1000

def oracle_sincos(x):
    """Exact rational Taylor coefficients through degrees 359 and 358."""
    s=sum(((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(180)),Q(0))
    c=sum(((-1)**j*x**(2*j)/factorial(2*j) for j in range(180)),Q(0))
    rs=abs(x)**360/factorial(360)
    rc=abs(x)**359/factorial(359)
    return ((s-rs,s+rs),(c-rc,c+rc))

intervals=[I(str(n)) for n in range(-19,20)]
intervals += [I('-4.81898640609269','-4.81896640609269'),
              I('1.75465366726817','1.75467366726817'),
              I('1.'+'1'*70,'1.'+'1'*69+'2'),I('-1e-60','1e-60')]
for v in intervals:
    s,c=sincos(v)
    for point in {Q(v.a),Q(v.b),(Q(v.a)+Q(v.b))/2}:
        so,co=oracle_sincos(point)
        encloses(s,*so);encloses(c,*co)
        count['sincos_oracle_points']=count.get('sincos_oracle_points',0)+1
count['sincos_intervals']=len(intervals)

def cmul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
ipowers=[(1,0),(0,1),(-1,0),(0,-1)]
for ell in range(81):
    p=[]
    for m in range(ell+1):
        coef=Q(factorial(ell+m),2**m*factorial(m)*factorial(ell-m))
        p.append(tuple(coef*v for v in ipowers[m%4]))
    convolution=[(Q(0),Q(0)) for _ in range(2*ell+1)]
    for i,x in enumerate(p):
        for j,y in enumerate(p):
            z=cmul(x,(y[0],-y[1]));old=convolution[i+j]
            convolution[i+j]=(old[0]+z[0],old[1]+z[1])
    for exponent,value in enumerate(convolution):
        if exponent%2: expected=Q(0)
        else:
            m=exponent//2
            expected=Q(factorial(2*m)*factorial(ell+m),2**(2*m)*factorial(m)**2*factorial(ell-m))
        assert value==(expected,0), (ell,exponent)
    for s in range(ell+1):
        ratio=Q(2**s*factorial(ell)*factorial(2*ell-s),factorial(ell-s)*factorial(s)*factorial(2*ell))
        assert ratio<=Q(1,factorial(s))
count['exact_hankel_square_polynomial_degrees']=81

data=json.loads((SNAP/'multipoles_v1.json').read_text())
assert data['n']==50 and len(data['coefficients'])==102
strings=[v for pair in data['coefficients'] for v in pair]+data['center']+[data['a'],data['c'],data['box_radius']]+[v for row in data['preconditioner'] for v in row]
assert all(isinstance(v,str) and Q(v)==Q(Decimal(v)) for v in strings)
count['exact_decimal_rational_inputs']=len(strings)

agreement={}
for rel in ['vortex_certificate_v1.json','complete_certificate_v2.json','phase_countertest/sphere_extension_bounds.json']:
    left=(SNAP/rel).read_bytes();right=(BASE/'rerun_01'/rel).read_bytes()
    agreement[rel]={'parsed_json_equal':json.loads(left)==json.loads(right),'bytes_equal':left==right,
                    'snapshot_sha256':hashlib.sha256(left).hexdigest(),'rerun_sha256':hashlib.sha256(right).hexdigest()}
    assert agreement[rel]['parsed_json_equal']
report={'status':'INDEPENDENT_CORROBORATION_PASS','counts':count,'rerun_agreement':agreement,
        'limits':'Finite corroboration only. Universal interval enclosure and infinite-tail validity are separate analytic arguments in RESULT.md. Not a native verifier or a Lean proof.'}
(BASE/'independent_checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
