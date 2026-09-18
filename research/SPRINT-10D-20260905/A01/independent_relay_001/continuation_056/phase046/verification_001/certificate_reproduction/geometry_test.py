"""Exact rational certificate for the actual saved finite trial, not a PDE certificate."""
from pathlib import Path
from fractions import Fraction as F
from math import comb,isqrt
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
snap=p/'TRIAL_SNAPSHOT.json'
if not snap.exists():
    run=json.loads((p/'n64_source_repair.json').read_text())
    ev=next(e for e in run['events'] if e['t']=='1E-40' and 'independent' in e)
    snap.write_text(json.dumps({'origin':'n64_source_repair.json, first finite step-tolerance point t=1e-40','status':'NOT_PHYSICAL_ZERO; exact decimal coefficients define a separate exact trial geometry','N':64,'h':ev['y'][:65],'u':ev['y'][-2],'theta':ev['y'][-1],'diagnostic':ev['independent']},indent=2))
v=json.loads(snap.read_text());h=list(map(F,v['h']));N=64
S=sum(map(abs,h));L=abs(h[-1])*F(comb(128,64),4**64)
assert len(h)==65 and S<F(1,10**22) and abs(h[-1])>F(3,10**30)
assert L*4**64>1
def atan_interval(q,n):
    s=sum(((-1)**j*F(1,(2*j+1)*q**(2*j+1)) for j in range(n)),F(0));t=F(1,(2*n+1)*q**(2*n+1))
    return (s,s+t) if n%2==0 else (s-t,s)
l1,u1=atan_interval(5,20);l2,u2=atan_interval(239,8)
pil,piu=16*l1-4*u2,16*u1-4*l2
assert F(314159,100000)<pil<piu<F(314160,100000)
def sqrt_interval(x):
    scale=10**80;n=isqrt(x.numerator*scale**2//x.denominator)
    return F(n,scale),F(n+1,scale)
sl,su=sqrt_interval(160*pil**2-375)[0],sqrt_interval(160*piu**2-375)[1]
tl,tu=(-15+sl)/4,(-15+su)/4
al=-piu+sqrt_interval(pil**2+tl)[0];au=-pil+sqrt_interval(piu**2+tu)[1]
assert F(7,10)<al<au<F(71,100)
bl,bu=al+2*pil,au+2*piu
assert bl/au>9
out={'status':'EXACT_RATIONAL_CHECKS_PASSED','N':N,'sum_abs_h_less_than':'1e-22','abs_h64_greater_than':'3e-30','leading_laurent_times_4pow64_greater_than':'1','radius_bounds':'0.7<a<0.71; b/a>9','sum_abs_h_exact':str(S),'leading_laurent_exact':str(L),'L_times_4pow64_exact':str(L*4**64)}
(p/'GEOMETRY_CERT.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
