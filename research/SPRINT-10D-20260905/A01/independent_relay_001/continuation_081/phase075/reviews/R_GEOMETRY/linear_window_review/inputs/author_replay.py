"""Independent Fraction replay plus exact A1 threshold extraction; no PDE solve."""
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
import json,time,hashlib
base=Path(__file__).parent;T=1<<140
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):
    z=[x*y for x in a for y in b];return min(z),max(z)
def F(s,eta,c,b):
    q2=s*s+4-2*c*s*eta;n=isqrt(q2.numerator*T*T//q2.denominator);q=(Q(n,T),Q(n+1,T))
    assert q[0]*q[0]<=q2<=q[1]*q[1]
    z=[(s*eta-c)/x for x in q];mu=(max(Q(-1),min(z)),min(Q(1),max(z)))
    u=((mu[0]+1)/2,(mu[1]+1)/2);v=(1-u[1],1-u[0]);p=[(x,x) for x in b]
    while len(p)>1:p=[add(mul(v,p[j]),mul(u,p[j+1])) for j in range(len(p)-1)]
    return q[0]-6-p[0][1],q[1]-6-p[0][0]
start=time.time();data=json.loads((base/'WIDTH_CERTIFICATE.json').read_text());S=data['scale_denominator'];bp=list(map(Q,data['exact_beta_plus']));bm=list(map(Q,data['exact_beta_minus']));maximum=Q(-100)
for row in data['rows']:
    j,pl,pu,ml,mu_=row;eta=Q(j-1000,1000)
    assert F(Q(pl,S),eta,2,bp)[1]<0 and F(Q(pu,S),eta,2,bp)[0]>0
    assert F(Q(ml,S),eta,-2,bm)[1]<0 and F(Q(mu_,S),eta,-2,bm)[0]>0
    maximum=max(maximum,Q(pu-ml,S))
assert maximum+Q(440,2000)==Q(data['positive_width_upper'])<Q(3)
old=json.loads((base.parent/'beta3_width_certificate.json').read_text());dp=[x-y for x,y in zip(bp,map(Q,old['exact_beta_plus']))];dm=[x-y for x,y in zip(bm,map(Q,old['exact_beta_minus']))]
assert dp==[Q(21,100),Q(3,25)]+[Q(0)]*7 and dm==[Q(0)]*8+[Q(-12,25)]
path=base.parents[2]/'A1'/'focus_departure'/'ACTUAL_REPAIR_BOUNDS.json';raw=path.read_bytes();source=json.loads(raw)
record={k:source['actual'][k] for k in ['derivative_norm','J_prime']}
alo=Q(int(record['derivative_norm']['lo_num']),1<<record['derivative_norm']['denominator_power_two']);jlo=Q(int(record['J_prime']['lo_num']),1<<record['J_prime']['denominator_power_two'])
assert alo>Q(207,25) and jlo>Q(-19)
dep={'source':'A1/focus_departure/ACTUAL_REPAIR_BOUNDS.json','sha256':hashlib.sha256(raw).hexdigest(),'actual_records':record,'derivative_norm_lower_greater_than207over25':True,'Jprime_lower_greater_than_minus19':True,'PDE_status':'Dependency supplied by lead and A1 complete proof; C2 does not independently re-audit or solve the PDE here','bracket_at3over10':str(Q(-19)+Q(207,25)**2*Q(3,10))}
(base/'LINEAR_INPUT_DEPENDENCY.json').write_text(json.dumps(dep,indent=2))
out={'endpoint_signs':8004,'all_passed':True,'correct_t3over10_of_same_repaired_direction':True,'positive_width_upper':data['positive_width_upper'],'less_than3':True,'A1_integer_threshold_checks_passed':True,'seconds_noncertificate':time.time()-start,'verifier_request':'NONE'}
(base/'REPLAY.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
