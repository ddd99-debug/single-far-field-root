"""Nonauthor exact endpoint-sign and cell certificate reconstruction; stdlib only."""
from fractions import Fraction as Q
from pathlib import Path
from math import isqrt
import hashlib, json

OUT = Path(__file__).resolve().parent
ROOT = OUT.parent.parent
paths = [ROOT/'ESCAPE_CORRECTION.json', ROOT/'ESCAPE_ANGULAR_CERTIFICATE.json', ROOT/'escape_angular_certificate.py']
data = json.loads(paths[0].read_text(), parse_float=str)
cert = json.loads(paths[1].read_text())
add=lambda x,y:(x[0]+y[0],x[1]+y[1])
neg=lambda x:(-x[1],-x[0])
sub=lambda x,y:add(x,neg(y))
def mul(x,y):
    z=[a*b for a in x for b in y]
    return min(z),max(z)
def div(x,y):
    assert y[0]>0
    return mul(x,(1/y[1],1/y[0]))
def singleton(x):
    return Q(x),Q(x)
def sqrt_box(x):
    assert x[0]>=0
    den=1<<120
    def floor_sqrt(q):
        return isqrt((q.numerator*den*den)//q.denominator)
    a,b=floor_sqrt(x[0]),floor_sqrt(x[1])
    if Q(b*b,den*den)<x[1]: b+=1
    return Q(a,den),Q(b,den)
def signed_level(s,mu,c,beta):
    # Independently enclose the exact physical local radius on this origin ray.
    radicand=sub(singleton(s*s+4),mul(singleton(2*c*s),mu))
    radicand=(max(radicand[0],(s-2)**2), min(radicand[1],(s+2)**2))
    distance=sqrt_box(radicand)
    cosine=div(sub(mul(singleton(s),mu),singleton(c)),distance)
    cosine=(max(Q(-1),cosine[0]),min(Q(1),cosine[1]))
    t=mul(add(cosine,singleton(1)),singleton(Q(1,2)))
    one_t=sub(singleton(1),t)
    work=[singleton(v) for v in beta]
    while len(work)>1:
        work=[add(mul(one_t,a),mul(t,b)) for a,b in zip(work,work[1:])]
    radius=add(singleton(6),work[0])
    radius=max(radius[0],Q(29,5)),min(radius[1],Q(39,5))
    return sub(distance,radius)

plus=list(map(Q,data['beta_after'][:9])); minus=list(map(Q,data['beta_after'][9:]))
assert plus==list(map(Q,cert['beta_plus'])) and minus==list(map(Q,cert['beta_minus']))
assert all(Q(-1,5)<=b<=Q(9,5) for b in plus+minus)
atan=lambda x,n:sum(((-1)**j*x**(2*j+1)/Q(2*j+1) for j in range(n)),Q(0))
pi_lower=16*atan(Q(1,5),16)-4*atan(Q(1,239),15)
assert pi_lower==Q(cert['pi_lower']) and pi_lower>3
assert Q(cert['R_squared'])==Q(2401,25)
assert Q(cert['target'])==Q(1001,1000)
rows=sorted(cert['rows'],key=lambda r:Q(r['left']))
cursor=Q(-1); checks=[]
for row in rows:
    lo,hi=Q(row['left']),Q(row['right']); assert lo==cursor and hi>lo
    cursor=hi; mu=(lo,hi)
    endpoints=[]
    for name,c,b in [('rho_plus',2,plus),('rho_minus',-2,minus)]:
        a,z=map(Q,row[name]); assert 3<=a<z<=10
        inside=signed_level(a,mu,c,b); outside=signed_level(z,mu,c,b)
        assert inside[1]<0 and outside[0]>0
        endpoints.append((a,z))
    width=endpoints[0][1]-endpoints[1][0]
    assert width==Q(row['width_upper'])
    vertex=min(hi,max(lo,Q(-1,2)))
    potential=(4*vertex*vertex+4*vertex-4)/Q(2401,25)
    assert potential==Q(row['angular_lower'])
    bound=None if width<=0 else pi_lower*pi_lower/(width*width)+potential
    assert bound is None or bound==Q(row['spectral_lower'])>Q(1001,1000)
    checks.append({'cell':[str(lo),str(hi)],'certified_root_brackets':True,'spectral_lower':None if bound is None else str(bound)})
assert cursor==1 and len(rows)==cert['covered_cells']==13
assert cert['complete'] and cert['unresolved_cells']==0 and cert['unresolved']==[]
result={'status':'PASS_EXACT_ARITHMETIC_ONLY','inputs':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
        'method':'Independent exact Fraction interval arithmetic; square-root outward at 2^-120; no execution/import of author script.',
        'coverage':[-1,1],'cells':checks,
        'minimum_spectral_lower':str(min(Q(r['spectral_lower']) for r in checks if r['spectral_lower'] is not None)),
        'scope':'Physical variational and H01 return require separate nonauthor textual review.'}
(OUT/'angular_independent_checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='cells'},indent=2))
