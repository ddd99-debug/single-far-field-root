"""Independent Fraction-arithmetic replay of all saved endpoint signs.
Does not import the producer or use its interval routines.
"""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import json,time
start=time.time();base=Path(__file__).parent
data=json.loads((base/'radial_width_certificate.json').read_text())
S=data['scale_denominator'];T=1<<140
bp=list(map(Q,data['exact_beta_plus']));bm=list(map(Q,data['exact_beta_minus']))
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def times(a,b):
 z=[x*y for x in a for y in b];return min(z),max(z)
def F(s,mu,c,b):
 q2=s*s+c*c-2*c*s*mu
 n=isqrt((q2.numerator*T*T)//q2.denominator)
 q=(Q(n,T),Q(n+1,T));assert q[0]*q[0]<=q2<=q[1]*q[1]
 numerator=s*mu-c
 z=[numerator/q[0],numerator/q[1]]
 local=(max(Q(-1),min(z)),min(Q(1),max(z)))
 t=((local[0]+1)/2,(local[1]+1)/2);omt=(1-t[1],1-t[0]);p=[(x,x) for x in b]
 while len(p)>1:p=[plus(times(omt,p[j]),times(t,p[j+1])) for j in range(len(p)-1)]
 return q[0]-6-p[0][1],q[1]-6-p[0][0]
maximum=Q(-100);index=None
for row in data['rows']:
 j,pl,pu,ml,mu_,bound=row;mu=Q(j-1000,1000)
 assert F(Q(pl,S),mu,2,bp)[1]<0
 assert F(Q(pu,S),mu,2,bp)[0]>0
 assert F(Q(ml,S),mu,-2,bm)[1]<0
 assert F(Q(mu_,S),mu,-2,bm)[0]>0
 assert bound==pu-ml
 if Q(bound,S)>maximum:maximum=Q(bound,S);index=j
 assert Q(bound,S)<Q(201,100)
global_bound=maximum+Q(440,2000)
assert global_bound==Q(data['global_bound_numerator'],data['global_bound_denominator'])
assert global_bound<Q(9,4)
result={'all_8004_endpoint_signs_rechecked':True,'arithmetic':'Python Fraction, independent 140-bit rational square-root enclosure','sample_count':len(data['rows']),'max_grid_index':index,'global_bound':str(global_bound),'less_than_9_over_4':True,'seconds_noncertificate':time.time()-start}
(base/'radial_width_replay.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
