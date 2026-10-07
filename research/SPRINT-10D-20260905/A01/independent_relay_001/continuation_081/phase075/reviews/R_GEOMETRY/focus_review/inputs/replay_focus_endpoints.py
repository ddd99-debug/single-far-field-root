"""Independent Fraction replay of all beta3/escape/repair/A2 endpoint signs."""
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
import json,time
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
started=time.time();out=[];count=0
for filename in ['beta3_width_certificate.json','escape_width_certificate.json','repair_width_certificate.json','quadrupole_width_certificate.json']:
    data=json.loads((base/filename).read_text());S=data['scale_denominator'];n=len(data['rows'])
    if filename.startswith('quadrupole'):
        bp=list(map(Q,data['frozen_base_plus']));bm=list(map(Q,data['frozen_base_minus']));hp=list(map(Q,data['H_plus_degree8_Bernstein']));hm=list(map(Q,data['H_minus_degree8_Bernstein']))
        cases=[(2,[b-2*h for b,h in zip(bp,hp)]),(2,[b+2*h for b,h in zip(bp,hp)]),(-2,[b-2*h for b,h in zip(bm,hm)]),(-2,[b+2*h for b,h in zip(bm,hm)])]
        maximum=Q(-100)
    else:cases=[(2,list(map(Q,data['exact_beta_plus']))),(-2,list(map(Q,data['exact_beta_minus'])))];plus=minus=Q(-100)
    for row in data['rows']:
        eta=Q(row[0]-1000,1000)
        for j,(c,b) in enumerate(cases):
            lo,hi=Q(row[1+2*j],S),Q(row[2+2*j],S)
            assert F(lo,eta,c,b)[1]<0;assert F(hi,eta,c,b)[0]>0;count+=2
        if len(cases)==4:maximum=max(maximum,Q(max(row[2],row[4])-min(row[5],row[7]),S))
        else:plus=max(plus,Q(row[2]-row[3],S));minus=max(minus,Q(row[4]-row[1],S))
    if len(cases)==4:
        assert maximum+Q(276,2000)==Q(data['global_positive_width_upper'])
        assert Q(data['global_positive_width_upper'])<Q(11,5)
    else:
        assert plus+Q(440,2000)==Q(data['positive_width_upper'])
        assert minus+Q(440,2000)==Q(data['reverse_width_upper'])
    record={'file':filename,'all_signs_passed':True,'endpoint_signs':n*len(cases)*2};out.append(record);print(json.dumps(record),flush=True)
result={'scope':'Independent rational endpoint-sign replay; not an independent mathematical verifier request','records':out,'total_endpoint_signs':count,'all_passed':True,'seconds_noncertificate':time.time()-started}
(base/'FOCUS_REPLAY.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
