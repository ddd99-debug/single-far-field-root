from __future__ import annotations
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal, localcontext
import json,hashlib,sys
from dyadic import R,C,I,S,BITS,expc,from_record,rat
sys.set_int_max_str_digits(0)
VERSION='inner_phase_continuous_v001'

def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    return h.hexdigest()
def show(x):
    x=F(x)
    with localcontext() as ctx:
        ctx.prec=48;s=str(Decimal(x.numerator)/Decimal(x.denominator))
    return {'numerator':str(x.numerator),'denominator':str(x.denominator),'decimal_display':s}
def load(paths):return json.loads(Path(paths).read_text())
def outdir(p):
    if p.exists() and any(p.iterdir()):raise ValueError('output directory must be empty: '+str(p))
    p.mkdir(parents=True,exist_ok=True)
def inputs(web,aliases=None):
    spec=load(Path(__file__).resolve().parents[1]/'INPUT_FILES.json');p={};h={}
    for row in spec['files']:
        if aliases is not None and row['alias'] not in aliases:continue
        f=web/row['web_relative_path']
        if not f.is_file() or f.stat().st_size!=row['bytes'] or sha(f)!=row['sha256']:
            raise ValueError('missing/changed input: '+str(f))
        p[row['alias']]=f;h[row['web_relative_path']]=row['sha256']
    if aliases is not None and set(p)!=set(aliases):raise ValueError('unresolved input aliases')
    return p,h

def cmat(p):
    t=Path(p).read_text().split();m,n=map(int,t[:2]);a=list(map(F,t[2:]));
    if len(a)!=2*m*n:raise ValueError('complex array shape')
    return [[(a[2*(k*n+j)],a[2*(k*n+j)+1]) for j in range(n)] for k in range(m)]
def rmat(p):
    t=Path(p).read_text().split();m,n=map(int,t[:2]);a=list(map(F,t[2:]));
    if len(a)!=m*n:raise ValueError('real array shape')
    return [a[k*n:(k+1)*n] for k in range(m)]
def phi_coeff(l,a,degree=25):
    f=[R(0),R(1)]
    for n in range(degree-1):
        z=2*a*(n+1)**2*f[n+1]+(n*(n+1)+a*a-l*(l+1))*f[n]
        if n>=1:z=z+2*a*f[n-1]
        if n>=2:z=z+f[n-2]
        f.append(-z/(a*a*(n+2)*(n+1)))
    return f

def evalphi(coef,d,tail_radius,tail_majorant):
    degree=len(coef)-1; val=R(0); der=R(0)
    for k in range(degree,-1,-1):
        val=val*d+coef[k]
        if k:der=der*d+k*coef[k]
    t=R(d.upperabs())/tail_radius
    if t.hi>=S:raise ValueError('phi tail radius')
    tail=(tail_majorant*t**(degree+1)/(1-t)).upper()
    dtail=(tail_majorant/tail_radius*t**degree*((degree+1)-degree*t)/(1-t)**2).upper()
    return val.widen(tail),der.widen(dtail)

def interval(o):
    if 'lower' in o and 'upper' in o:
        return R(rat(o['lower']),rat(o['upper']))
    return from_record(o)

def expup(x):
    return expc(C(R(x))).r.upper()

def scalar_params(web):
    p,hs=inputs(web,['generator','source192','b5'])
    g=list(map(F,p['generator'].read_text().split()))
    if len(g)!=519:raise ValueError('generator shape')
    j=load(p['b5']);src=j['source_intervals']
    a=from_record(src['a']);b=from_record(src['b']);alpha=from_record(src['alpha'])
    sc=[[C(*t) for t in row] for row in cmat(p['source192'])]
    if len(sc)!=192 or any(len(t)!=3 for t in sc):raise ValueError('source shape')
    return p,hs,g,j,a,b,alpha,sc

def cmag(c):
    return c.upperabs()

def scaled_dump(z,bits=192):
    den=1<<bits
    def q(r):
        lo=(r.lo*den)//S;hi=-((-r.hi*den)//S)
        return [str(lo),str(hi)]
    return q(z.r)+q(z.i)

def exp_pi(a,b,k):
    # b-a=2*pi is an inherited exact identity; interval subtraction is outward.
    return expc(I*(b-a)*F(k,1024))
