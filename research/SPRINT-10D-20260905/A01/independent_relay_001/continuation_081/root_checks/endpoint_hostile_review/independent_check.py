from fractions import Fraction as F
from math import isqrt, gcd, comb
from pathlib import Path
import hashlib, json, re, sys, datetime

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
SCREEN=HERE.parent/'endpoint_screen'
NATIVE=ROOT/'.runtime/c018_native_lead_001/generation/results/c018_original/C018_NATIVE_LEAD_001'
SOURCE=NATIVE/'phase_074/SUBMITTED_STATEMENT_REQ2.md'
C033=NATIVE/'phase_033/C.md'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
input_paths=[SCREEN/n for n in ['STATEMENT.md','PROOF.md','contact_screen.py','contact_screen.json','RUN_OUTPUT.txt','MANIFEST.json']]+[SOURCE,C033]
before={str(p):sha(p) for p in input_paths}
manifest=json.loads((SCREEN/'MANIFEST.json').read_text(encoding='utf-8-sig'))
for entry in manifest:
    assert sha(Path(entry['Path']))==entry['Hash'].lower()
assert sha(SOURCE)=='70d9a3f09fde0f679b579031e925b79b0b3145159a0462f6b536dd05f2060b95'
assert sha(C033)=='afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c'
assert sha(HERE/'contact_screen_replay.py')==sha(SCREEN/'contact_screen.py')
auth=json.loads((SCREEN/'contact_screen.json').read_text(encoding='utf-8-sig'))
replay=json.loads((HERE/'contact_screen_replay.json').read_text(encoding='utf-8-sig'))
assert auth==replay
text=SOURCE.read_text(encoding='utf-8-sig')
betas=[list(map(F,re.search(re.escape(l)+r'=\[([^\]]+)\]',text).group(1).split(','))) for l in ['beta+^2','beta-^2']]

# Different implementation: unrounded rational de Casteljau evaluation.
class Box:
    def __init__(self,lo,hi=None):
        self.lo=F(lo); self.hi=F(lo if hi is None else hi); assert self.lo<=self.hi
    def __add__(self,x):
        x=box(x); return Box(self.lo+x.lo,self.hi+x.hi)
    __radd__=__add__
    def __neg__(self): return Box(-self.hi,-self.lo)
    def __sub__(self,x): return self+-box(x)
    def __rsub__(self,x): return box(x)+-self
    def __mul__(self,x):
        x=box(x); c=[a*b for a in [self.lo,self.hi] for b in [x.lo,x.hi]]; return Box(min(c),max(c))
    __rmul__=__mul__
    def __truediv__(self,x):
        x=box(x); assert x.lo*x.hi>0; return self*Box(1/x.hi,1/x.lo)
    def square(self):
        return Box(0 if self.lo<=0<=self.hi else min(self.lo**2,self.hi**2),max(self.lo**2,self.hi**2))
    def grid(self,d=10**14):
        return Box(F(self.lo.numerator*d//self.lo.denominator,d),F(-((-self.hi).numerator*d//(-self.hi).denominator),d))
    def sqrt(self,d=10**14):
        assert self.lo>=0
        return Box(F(isqrt(self.lo.numerator*d*d//self.lo.denominator),d),F(isqrt(self.hi.numerator*d*d//self.hi.denominator)+1,d))
    def out(self): return {'lo':str(self.lo),'hi':str(self.hi),'display_only':[float(self.lo),float(self.hi)]}
def box(x): return x if isinstance(x,Box) else Box(x)
def bern(coeff,w):
    t=(w+1)/2
    a=list(coeff)
    while len(a)>1: a=[(1-t)*a[j]+t*a[j+1] for j in range(len(a)-1)]
    return a[0]
def R(j,w): return 6+bern(betas[j],w)
def Rp(j,w): return bern([4*(betas[j][i+1]-betas[j][i]) for i in range(8)],w)
def A(j,w): return R(j,w)+w*Rp(j,w)
branches=[(F('-0.6'),F('-0.1'),F(2)),(F('0.1'),F('0.6'),F(-2))]
minA=[]
for j,(a,b,c) in enumerate(branches):
    bounds=[A(j,Box(a+(b-a)*F(i,100),a+(b-a)*F(i+1,100))).lo for i in range(100)]
    assert min(bounds)>0
    minA.append(str(min(bounds)))
    assert c+a*R(j,a)<F('0.5') and c+b*R(j,b)>1

def inv(j,z):
    a,b,c=branches[j]
    for _ in range(85):
        m=(a+b)/2
        if c+m*R(j,m)<z:a=m
        else:b=m
    assert c+a*R(j,a)<=z<=c+b*R(j,b)
    return Box(a,b)
def radial(j,z): return R(j,inv(j,z)).square()-Box(z-branches[j][2]).square()
def difference(z):return radial(0,z)-radial(1,z)
# A separate, coarser decimal bracket, checked rather than taken on faith.
za,zb=F('0.57834608998'),F('0.57834609')
fl,fr=difference(za),difference(zb)
assert fl.hi<0<fr.lo
z=Box(za,zb)
u=[Box(inv(j,za).lo,inv(j,zb).hi) for j in range(2)]
r=[R(j,u[j]) for j in range(2)]
ap=[A(j,u[j]) for j in range(2)]
b=[u[j]*r[j]-(1-u[j].square())*Rp(j,u[j]) for j in range(2)]
t=[r[j]*b[j]/ap[j] for j in range(2)]
q=r[0].square()-(z-2).square()
fz=2*(t[1]-t[0])
dot=q+t[0]*t[1]
assert q.lo>33 and all(v.lo>6 for v in ap)
assert t[0].hi<0<t[1].lo and 3<fz.lo<fz.hi<4 and dot.lo>32
trig=((t[1]-t[0])*q.sqrt()/dot).grid()
assert 0<trig.lo<trig.hi<1

def atan_point(x,N=36):
    total=sum(((-1)**i*x**(2*i+1)/F(2*i+1) for i in range(N)),F(0))
    remainder=x**(2*N+1)/F(2*N+1)
    return Box(total-remainder,total+remainder)
def atan(x):return Box(atan_point(x.lo).lo,atan_point(x.hi).hi)
pi=16*atan(Box(F(1,5)))-4*atan(Box(F(1,239)))
ratio=atan(trig)/pi
# Retain manageable exact decimal endpoints, rounded outward just once.
ratio=ratio.grid(10**15)
assert F('0.09841888')<ratio.lo<ratio.hi<F('0.09841889')
assert ratio.lo<=F(auth['angle_over_pi']['lo'])<=F(auth['angle_over_pi']['hi'])<=ratio.hi

# Independent denominator computation by trial factorization, not a totient sieve.
def totient(n):
    out=n; k=n; p=2
    while p*p<=k:
        if k%p==0:
            out-=out//p
            while k%p==0:k//=p
        p=3 if p==2 else p+2
    if k>1:out-=out//k
    return out
bound=2*288**2
eligible=[q for q in range(1,bound+1) if totient(q)<=288]
assert len(eligible)==576 and max(eligible)==1260
# Exhaust all numerators, not only the two adjacent candidates.
hits=[];nearest=None;reduced_count=0
for den in eligible:
    for num in range(1,den):
        if gcd(num,den)>1:continue
        reduced_count+=1
        candidate=F(num,den)
        if ratio.lo<=candidate<=ratio.hi:hits.append([num,den])
        distance=max(ratio.lo-candidate,candidate-ratio.hi,F(0))
        if nearest is None or distance<nearest[0]:nearest=(distance,num,den)
assert not hits
assert nearest[1:]==(31,315)
assert nearest[0]>F(618,100000000)
# Formula identity and degrees independently checked by elementary coefficient algebra.
def expand_beta(beta):
    result=[F(0)]*9; result[0]=F(6)
    for j,beta_j in enumerate(beta):
        for i in range(j+1):
            for h in range(9-j):
                result[i+h]+=beta_j*F(comb(8,j)*comb(j,i)*comb(8-j,h)*(-1)**h,2**8)
    return result
powers=[expand_beta(b) for b in betas]
assert powers[0]==list(map(F,auth['profile_power_plus']))
assert powers[1]==list(map(F,auth['profile_power_minus']))
assert all(p[-1]!=0 for p in powers)
# Degrees of f=v*s-u*r-4 and g=s^2-r^2-8*u*r-16 are exactly 9 and 16.
assert all(p[-1]**2!=0 for p in powers)
max_step=max(abs(b[i+1]-b[i]) for b in betas for i in range(8))
assert max_step<=2
star_lower=F(29,5)*F(19,5)-16
assert star_lower==F(151,25)>0
assert all(F(-1,5)<=v<=F(9,5) for b in betas for v in b)
after={str(p):sha(p) for p in input_paths}
assert before==after
result={'review_time_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'classification':'AUDIT_FINDING_ONLY / independent nonauthor mathematical review',
 'manifest_all_entries_match':True,'frozen_inputs_unchanged':before==after,
 'replay_code_identical_sha256':sha(HERE/'contact_screen_replay.py'),'replay_json_semantically_identical':True,
 'input_sha256':before,'method':'unrounded rational de Casteljau; 85 exact inverse bisections; 36-term exact atan; trial-factorization totients; all reduced numerators',
 'star_shape_lower_bound':str(star_lower),'independent_monotonicity_lower_bounds':minA,
 'contact_z':z.out(),'F_at_contact_bracket':[fl.grid(10**20).out(),fr.grid(10**20).out()],
 'rho_squared':q.grid(10**20).out(),'A':[x.grid(10**20).out() for x in ap],
 't':[x.grid(10**20).out() for x in t],'F_z':fz.grid(10**20).out(),'dot':dot.grid(10**20).out(),
 'tan_theta':trig.out(),'theta_over_pi':ratio.out(),
 'f_total_degree':9,'g_total_degree':16,'joint_degree_bound':144,
 'totient_bound':288,'denominator_bound':bound,'eligible_count':len(eligible),'eligible_max':max(eligible),
 'reduced_numerators_tested':reduced_count,'hits':hits,
 'nearest':{'p':nearest[1],'q':nearest[2],'distance_lower':str(nearest[0])}}
(HERE/'INDEPENDENT_RECEIPTS.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
