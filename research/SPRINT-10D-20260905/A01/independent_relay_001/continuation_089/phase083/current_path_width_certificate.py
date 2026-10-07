"""Exact integer outward intervals; certifies origin-ray E+ width at beta2.
Only Python stdlib. No floating point enters any certificate assertion.
"""
from fractions import Fraction
from math import isqrt
from pathlib import Path
import json,time
S=1<<100
def rat(x):
 q=Fraction(x);p=q.numerator*S;d=q.denominator;return (p//d,-((-p)//d))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
 p=[x*y for x in a for y in b];return min(p)//S,-((-max(p))//S)
def div(a,b):
 assert b[0]>0
 p=[Fraction(x*S,y) for x in a for y in b]
 return min(p).numerator//min(p).denominator,-((-max(p).numerator)//max(p).denominator)
def sqrt(a):
 assert a[0]>=0
 lo=isqrt(a[0]*S);hi=isqrt(a[1]*S)
 if hi*hi<a[1]*S:hi+=1
 return lo,hi
ONE=rat(1);TWO=rat(2);FOUR=rat(4);SIX=rat(6)
ROOT=Path(__file__).resolve().parent
rows=json.loads((ROOT/'tasks/A2/CERT_INPUTS_EXTENDED.json').read_text(),parse_float=str)
bp_s=[str(max(Fraction(rec['beta'][i]) for rec in rows)) for i in range(9)]
bm_s=[str(min(Fraction(rec['beta'][i]) for rec in rows)) for i in range(9,18)]
bp=list(map(rat,bp_s));bm=list(map(rat,bm_s))
def F(s,mu,c,b):
 q=sqrt(sub(add(mul(s,s),FOUR),mul(mul(rat(2*c),s),mu)))
 local=div(sub(mul(s,mu),rat(c)),q);t=div(add(local,ONE),TWO)
 # This geometric local cosine is known analytically in [-1,1].
 t=(max(0,t[0]),min(S,t[1]));omt=sub(ONE,t);p=b[:]
 for j in range(8):p=[add(mul(omt,p[k]),mul(t,p[k+1])) for k in range(len(p)-1)]
 return sub(q,add(SIX,p[0]))
def root(mu,c,b):
 lo=3*S;hi=10*S
 assert F((lo,lo),mu,c,b)[1]<0
 assert F((hi,hi),mu,c,b)[0]>0
 for _ in range(38):
  mid=(lo+hi)//2;v=F((mid,mid),mu,c,b)
  if v[1]<0:lo=mid
  elif v[0]>0:hi=mid
  else:raise RuntimeError('Indeterminate interval sign: increase precision, never guess.')
 return lo,hi
start=time.time();upper=-100*S;arg=None;all_rows=[]
for j in range(2001):
 mu=rat(Fraction(j-1000,1000));rp=root(mu,2,bp);rm=root(mu,-2,bm);bound=rp[1]-rm[0]
 if bound>upper:upper=bound;arg=j
 assert Fraction(bound,S)<Fraction(14,5)
 all_rows.append([j,rp[0],rp[1],rm[0],rm[1],bound])
# |rho_+'|+|rho_-'| <=440; nearest grid node is at distance <=1/2000.
grid_error=Fraction(440,2000);global_bound=Fraction(upper,S)+grid_error
assert global_bound<Fraction(3,1)
record={'verdict_scope':'Exact origin-ray width upper bound ONLY; not original-class uniqueness','scale_denominator':S,'sample_count':2001,'exact_beta_plus':bp_s,'exact_beta_minus':bm_s,'max_grid_upper_numerator':upper,'max_grid_index':arg,'individual_radial_lipschitz_bound':220,'difference_lipschitz_bound':440,'nearest_grid_distance':'1/2000','global_bound_numerator':global_bound.numerator,'global_bound_denominator':global_bound.denominator,'proved_width_less_than':'3','scope_addendum':'Componentwise upper/lower local-radial envelope of ALL five current vertices; hence every coefficient segment and their whole componentwise hull. Old C081 raywise theorem reused, not new.','seconds_noncertificate':time.time()-start,'rows':all_rows}
Path(__file__).with_name('CURRENT_PATH_WIDTH_CERTIFICATE.json').write_text(json.dumps(record,indent=2))
print(json.dumps({k:v for k,v in record.items() if k!='rows'},indent=2))
