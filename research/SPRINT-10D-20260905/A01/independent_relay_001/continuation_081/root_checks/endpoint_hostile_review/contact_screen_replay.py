from fractions import Fraction as Q
from math import comb, isqrt, gcd
from pathlib import Path
import json, re, hashlib

# Every decision is exact rational arithmetic. Floats below are display only.
S=10**45
def floorq(x): return Q(x.numerator*S//x.denominator,S)
def ceilq(x): return -floorq(-x)
class I:
    def __init__(self,a,b=None):
        self.a=Q(a); self.b=Q(a if b is None else b)
        assert self.a<=self.b
    def __add__(x,y):
        y=iv(y); return I(floorq(x.a+y.a),ceilq(x.b+y.b))
    __radd__=__add__
    def __neg__(x): return I(-x.b,-x.a)
    def __sub__(x,y): return x+-iv(y)
    def __rsub__(x,y): return iv(y)+-x
    def __mul__(x,y):
        y=iv(y); v=[x.a*y.a,x.a*y.b,x.b*y.a,x.b*y.b]
        return I(floorq(min(v)),ceilq(max(v)))
    __rmul__=__mul__
    def __truediv__(x,y):
        y=iv(y); assert y.a*y.b>0
        return x*I(floorq(1/y.b),ceilq(1/y.a))
    def sq(x):
        if x.a>=0:return I(floorq(x.a*x.a),ceilq(x.b*x.b))
        if x.b<=0:return (-x).sq()
        return I(0,ceilq(max(x.a*x.a,x.b*x.b)))
    def sqrt(x):
        assert x.a>=0
        lo=isqrt(x.a.numerator*S*S//x.a.denominator)
        hi=isqrt(x.b.numerator*S*S//x.b.denominator)+1
        return I(Q(lo,S),Q(hi,S))
    def out(x): return {'lo':str(x.a),'hi':str(x.b),'display':[float(x.a),float(x.b)]}
def iv(x):return x if isinstance(x,I) else I(x)

bp=list(map(Q,['-0.03787222063511271','0.8769244502230195','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2']))
bm=list(map(Q,['-0.2','0.6123484839476737','-0.2','-0.2','-0.2','-0.2','-0.2','1.6397690588037537','1.8']))
source=Path(__file__).parents[2]/'.runtime/c018_native_lead_001/generation/results/c018_original/C018_NATIVE_LEAD_001/phase_074/SUBMITTED_STATEMENT_REQ2.md'
source_bytes=source.read_bytes();source_text=source_bytes.decode('utf-8-sig')
for label,coeffs in [('beta+^2',bp),('beta-^2',bm)]:
    supplied=re.search(re.escape(label)+r'=\[([^\]]+)\]',source_text).group(1)
    assert list(map(Q,supplied.split(',')))==coeffs
def power(beta):
    # R(u)=6+sum beta_j C(8,j)((1+u)/2)^j((1-u)/2)^(8-j).
    c=[Q(0) for _ in range(9)]; c[0]=Q(6)
    for j,b in enumerate(beta):
        for a in range(j+1):
            for h in range(9-j):c[a+h]+=b*Q(comb(8,j)*comb(j,a)*comb(8-j,h)*(-1)**h,256)
    return c
cp,cm=power(bp),power(bm)
def poly(c,x):
    y=iv(0)
    for a in c[::-1]: y=y*x+a
    return y
def val(c,x):
    y=Q(0)
    for a in c[::-1]:y=y*x+a
    return y
def dr(c):return [i*c[i] for i in range(1,len(c))]
def A(c,u):return poly(c,u)+u*poly(dr(c),u)
def B(c,u):return u*poly(c,u)-(1-u.sq())*poly(dr(c),u)

# Own meridian branches: z=+/-2+u R(u). Certify monotonicity,
# so all inverse brackets refer to these actual radial surfaces.
branches=[(cp,Q(2),Q('-0.6'),Q('-0.1')),(cm,Q(-2),Q('0.1'),Q('0.6'))]
mon=[]
for c,center,a,b in branches:
    lower=Q(100)
    for j in range(100):
        u=I(a+(b-a)*Q(j,100),a+(b-a)*Q(j+1,100))
        lower=min(lower,A(c,u).a)
    assert lower>0; mon.append(str(lower))

def inverse(z,idx,bits=115):
    c,center,a,b=branches[idx]
    assert center+a*val(c,a)<z<center+b*val(c,b)
    for _ in range(bits):
        mid=(a+b)/2
        if center+mid*val(c,mid)<z:a=mid
        else:b=mid
    return I(a,b)
def radial_square(z,idx):
    u=inverse(z,idx);c,center,_,_=branches[idx]
    return poly(c,u).sq()-I(z-center).sq()
def difference(z):return radial_square(z,0)-radial_square(z,1)

za,zb=Q('0.5'),Q('1')
assert difference(za).b<0<difference(zb).a
initial=[difference(za).out(),difference(zb).out()]
for _ in range(75):
    m=(za+zb)/2; f=difference(m)
    if f.b<0:za=m
    elif f.a>0:zb=m
    else:break
z=I(za,zb)
up=I(inverse(za,0).a,inverse(zb,0).b)
um=I(inverse(za,1).a,inverse(zb,1).b)
rp,rm=poly(cp,up),poly(cm,um)
ap,am=A(cp,up),A(cm,um)
tp=rp*B(cp,up)/ap;tm=rm*B(cm,um)/am
q=rp.sq()-(z-2).sq()
assert q.a>0 and ap.a>0 and am.a>0 and tm.a>tp.b
# F_z =2(t_minus-t_plus)>0: transverse meridians and nonsingular
# polynomial system, as explained in the report.
fz=2*(tm-tp)
dot=q+tp*tm
assert dot.a>0
tan=(tm-tp)*q.sqrt()/dot
assert 0<tan.a<tan.b<1

def atan_interval(x,N=130):
    # Alternating power series, remainder <= x^(2N+1)/(2N+1), x in [0,1).
    def at(t):
        term=I(t);ans=I(0);tt=I(t).sq()
        for n in range(N):
            ans=ans+term*Q((-1)**n,2*n+1);term=term*tt
        rem=term/Q(2*N+1)
        return I(ans.a-rem.b,ans.b+rem.b)
    return I(at(x.a).a,at(x.b).b)
pi=16*atan_interval(I(Q(1,5)))-4*atan_interval(I(Q(1,239)))
ratio=atan_interval(tan)/pi

# If theta/pi=p/q reduced, cos(2theta) has degree phi(q)/2 for q>2.
# Our rational degree-(9,16) nonsingular intersection gives degree <=144.
# phi(q)<=288 and phi(q)^2>=q/2 imply q<=165888.
limit=2*288**2
phi=list(range(limit+1))
for p in range(2,limit+1):
    if phi[p]==p:
        for n in range(p,limit+1,p):phi[n]-=phi[n]//p
eligible=[n for n in range(1,limit+1) if phi[n]<=288]
assert (ratio.b-ratio.a)*limit<1
hits=[];nearest=None
for den in eligible:
    low=(ratio.a*den).numerator//(ratio.a*den).denominator
    for num in [low,low+1]:
        if not 0<num<den or gcd(num,den)!=1:continue
        rat=Q(num,den)
        if ratio.a<=rat<=ratio.b:hits.append([num,den])
        dist=max(ratio.a-rat,rat-ratio.b,Q(0))
        if nearest is None or dist<nearest[0]:nearest=(dist,num,den)
assert not hits
out={'status':'AUTHOR_EXACT_ARITHMETIC_SCREEN_NO_INDEPENDENT_VERIFIER',
 'source_sha256':hashlib.sha256(source_bytes).hexdigest(),
 'beta_plus':[str(a) for a in bp],'beta_minus':[str(a) for a in bm],
 'profile_power_plus':[str(a) for a in cp],'profile_power_minus':[str(a) for a in cm],
 'monotonicity_lower_bounds':mon,'initial_F_endpoint_signs':initial,
 'z':z.out(),'u_plus':up.out(),'u_minus':um.out(),'rho_squared':q.out(),
 'A_plus':ap.out(),'A_minus':am.out(),'t_plus':tp.out(),'t_minus':tm.out(),
 'F_z':fz.out(),'dot_numerator':dot.out(),'tan_angle':tan.out(),
 'pi':pi.out(),'angle_over_pi':ratio.out(),
 'bezout_degree_bound':144,'totient_bound':288,'denominator_bound':limit,
 'eligible_denominator_count':len(eligible),'maximum_eligible_denominator':max(eligible),
 'angle_candidates_in_interval':hits,'nearest_candidate':{'p':nearest[1],'q':nearest[2],'distance_lower':str(nearest[0]),'display':float(nearest[0])}}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2))
print(json.dumps({k:out[k] for k in ['status','z','u_plus','u_minus','rho_squared','F_z','angle_over_pi','eligible_denominator_count','maximum_eligible_denominator','angle_candidates_in_interval','nearest_candidate']},indent=2))
