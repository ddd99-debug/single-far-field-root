"""R2 fixed-object independent arithmetic checks; standard library only.
No model/service calls, new parameter choice, floating solve or external writes.
Full JSON is parsed; model semantic reading is separately recorded.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import factorial
from datetime import datetime, timezone
import json, hashlib

HERE=Path(__file__).resolve().parent
PACKET=HERE.parent.parent/'review_packet002'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def add(a,b):
    c=list(a)+[Q(0)]*max(0,len(b)-len(a))
    for j,v in enumerate(b): c[j]+=v
    while len(c)>1 and c[-1]==0: c.pop()
    return c
def scale(a,x): return [v*x for v in a]
def shift(a,n): return [Q(0)]*n+list(a)
def deriv(a): return [j*a[j] for j in range(1,len(a))] or [Q(0)]
def mul(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for j,x in enumerate(a):
        for k,y in enumerate(b): c[j+k]+=x*y
    return c
def integral(a): return sum((2*v/Q(j+1) for j,v in enumerate(a) if j%2==0),Q(0))
P=[[Q(1)],[Q(0),Q(1)]]
for l in range(1,35):
    P.append(scale(add(scale(shift(P[l],1),2*l+1),scale(P[l-1],-l)),Q(1,l+1)))

binding=read(PACKET/'FROZEN_BINDING.json')
assert sha(PACKET/'FROZEN_BINDING.json')=='ff1e627b0bffc2373875b7d44247460207560fe418774d2c28cfe4a211ad4321'
for row in binding['files']:
    p=PACKET/row['path']; assert len(p.read_bytes())==row['bytes'] and sha(p)==row['sha256']
source=read(PACKET/'SOURCE_BINDING.json')
for row in source:
    p=PACKET/row['packet']; assert len(p.read_bytes())==row['bytes'] and sha(p)==row['sha256']

mode_checks=[]
for n in range(18):
    rel=f'corpus/authors/A/MODE_{n:02}.json'
    original=PACKET/rel; replay=HERE/rel
    assert original.read_bytes()==replay.read_bytes()
    d=read(original)
    coeff={int(l):Q(v) for l,v in d['rational_P_coefficients'].items()}
    v=[Q(0)]
    for l,c in coeff.items(): v=add(v,scale(P[l],c))
    # Apply the differential operator itself, independently of Jacobi assembly.
    m=Q(d['center'])
    Av=add(scale(deriv(mul([Q(1),Q(0),Q(-1)],deriv(v))),-1),scale(shift(v,2),4))
    residual=add(Av,scale(v,-m))
    N=integral(mul(v,v)); R=integral(mul(residual,residual))
    assert N==Q(d['unnormalized_norm_squared'])
    assert R/N==Q(d['full_residual_squared'])
    rho=Q(d['full_residual_upper']); gap=Q(d['spectral_gap_lower'])
    assert rho*rho>=R/N and 4*rho<gap
    assert list(map(Q,d['full_eigenvalue_interval']))==[m-rho,m+rho]
    escaped=integral(mul(residual,P[max(coeff)+2]))/Q(2,2*(max(coeff)+2)+1)
    L=max(coeff)
    assert escaped==4*Q((L+1)*(L+2),(2*L+1)*(2*L+3))*coeff[L]
    mode_checks.append({'n':n,'mode_bytes_identical':True,'full_polynomial_residual_matches':True,
                        'escaped_degree':L+2,'sha256':sha(original)})

# Exact Gaussian-rational Laurent polynomial identities after dividing by exp(ix).
def ga(x,y): return x[0]+y[0],x[1]+y[1]
def gs(x,a): return x[0]*a,x[1]*a
def gi(x): return -x[1],x[0]
def pa(a,b):
    c=dict(a)
    for j,v in b.items(): c[j]=ga(c.get(j,(Q(0),Q(0))),v)
    return {j:v for j,v in c.items() if v!=(0,0)}
def ps(a,q): return {j:gs(v,q) for j,v in a.items() if q}
def dx(a):
    c={j:gi(v) for j,v in a.items()}
    for j,v in a.items(): c[j+1]=ga(c.get(j+1,(Q(0),Q(0))),gs(v,-j))
    return {j:v for j,v in c.items() if v!=(0,0)}
def fpoly(l):
    out={}
    for m in range(l+1):
        z=(Q(0),Q(-factorial(l+m),factorial(m)*factorial(l-m)*2**m))
        for _ in range(m%4): z=gi(z)
        out[m+1]=z
    return out
for l in range(64):
    Al=Q((l+1)*(l+2),(2*l+1)*(2*l+3))
    Cl=Q(l*(l-1),(2*l+1)*(2*l-1))
    Dl=Q((l+1)**2,(2*l+1)*(2*l+3))+Q(l*l,(2*l+1)*(2*l-1))
    r=pa(dx(dx(fpoly(l))),pa(ps(fpoly(l),Dl),ps(fpoly(l+2),Al)))
    if l>=2: r=pa(r,ps(fpoly(l-2),Cl))
    assert not r

# Ordinary multiplication matrix in the unnormalized P basis: all entries to22.
band_checks=0
for l in range(23):
    for j in range(23):
        v=integral(mul(mul(P[l],P[j]),[Q(1),Q(0),Q(-1)]))
        if l==j:
            b=lambda a: Q(a*a,(2*a-1)*(2*a+1)) if a else Q(0)
            assert v==Q(2,2*l+1)*(1-b(l)-b(l+1))
        elif j==l+2:
            assert v==-Q(2,2*j+1)*Q((l+1)*(l+2),(2*l+1)*(2*l+3))
        elif l==j+2:
            assert v==-Q(2,2*l+1)*Q((j+1)*(j+2),(2*j+1)*(2*j+3))
        else: assert v==0
        band_checks+=1

radial_checks=[]
for n in range(18):
    rel=f'corpus/lead/certificate002/RADIAL_MODE_{n:02}.json'
    assert (PACKET/rel).read_bytes()==(HERE/rel).read_bytes()
    d=read(PACKET/rel)
    for j,fields in d['fields'].items():
        lo,hi=map(Q,fields['radial_denominator_squared'])
        assert 0<lo<=hi
        radial_checks.append({'n':n,'body':j,'denominator_lower_positive':True})
orig=read(PACKET/'corpus/lead/certificate002/RESULT.json')
new=read(HERE/'corpus/lead/certificate002/RESULT.json')
diff=[key for key in orig if orig[key]!=new[key]]
assert set(diff)<= {'start_utc','end_utc'} and orig.keys()==new.keys()
lo,hi=map(Q,new['Theta_total']); K=Q(new['K4_upper'])
assert Q(352)<lo<=hi<Q(353) and K<Q(4940)
assert new['both_interfaces']==[19,20] and new['ordinary_output_N']==20
assert new['spheroidal_modes']==18 and new['radial_angular_cutoff']==64 and new['bits']==768
assert Q(352,2)-Q(4940,24)*Q(2,5)==Q(281,3)>88

# Independent fixed rational checks on the published geometry/high-n constants.
S=sum((m+1)*factorial(m)*16**m for m in range(7))
assert 3*S+42*factorial(7)*16**7==57078377648739
assert 53*S+742*factorial(7)*16**7==1008384671794389
assert Q(512*36,66*35*33)==Q(1024,4235)<Q(1,4)
assert Q(1,66)+Q(4,70)==Q(167,2310)<Q(1,8)
assert Q(87,32)<Q(11,4) and Q(11,4)**6<512
df=lambda n: factorial(2*n)//(2**n*factorial(n))
assert df(8)>=6**8 and df(7)>=6**6
assert Q(36,38)<1
assert Q(1,4)-Q(21,128)==Q(11,128)>0
assert 25-16*Q(9,8)**2==Q(19,4)>4
assert 2*(Q(2,5)-Q(4,9)*Q(3,8))==Q(7,15)>0
assert Q(11,2)**2<32 and Q(7,2)**2<32

def outward(s,places=24):
    x=Q(s); d=10**places
    lo=(x*d).__floor__(); hi=(x*d).__ceil__()
    def fmt(v):
        sign='-' if v<0 else ''; v=abs(v)
        return sign+str(v//d)+'.'+str(v%d).zfill(places)
    return [fmt(lo),fmt(hi)]
error_summary={key:({j:outward(s) for j,s in new[key].items()} if isinstance(new[key],dict)
                    else outward(new[key])) for key in
               ('high_spheroidal_tail_norms','ordinary_output_tail_norms','tail_tail_error')}

out={'completed_utc':datetime.now(timezone.utc).isoformat(),
     'frozen_files_checked':len(binding['files']),'source_bindings_checked':len(source),
     'angular_modes':mode_checks,'radial_checks':radial_checks,
     'hankel_derivative_identities_degrees':[0,63],
     'ordinary_band_entries_checked':band_checks,'result_only_differing_keys':diff,
     'Theta_decimal':new['Theta_decimal'],'K4_decimal':new['K4_decimal'],
     'growth_lower_coefficient_from_declared_bounds':'281/3 > 88',
     'geometry_and_high_mode_arithmetic_passed':True,
     'outward_error_summaries':error_summary,
     'new_proof_or_author_repair':False,
     'scope':'Arithmetic reproduction and independent implementation checks; analytic proof reviewed separately.'}
(HERE/'INDEPENDENT_EXACT_CHECKS.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k not in ('angular_modes','radial_checks')},indent=2))
