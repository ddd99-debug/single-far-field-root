"""Exact rational checks of the associated-Legendre raising connection identity."""
from fractions import Fraction as F
from pathlib import Path
import json

def add(a,b):
    c=[F(0)]*max(len(a),len(b))
    for j,v in enumerate(a): c[j]+=v
    for j,v in enumerate(b): c[j]+=v
    return trim(c)
def trim(p):
    while len(p)>1 and p[-1]==0: p.pop()
    return p
def scale(p,c): return trim([x*c for x in p])
def diff(p): return trim([j*p[j] for j in range(1,len(p))] or [F(0)])
def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for j,x in enumerate(a):
        for k,y in enumerate(b): c[j+k]+=x*y
    return trim(c)

P=[[F(1)],[F(0),F(1)]]
for ell in range(1,31):
    P.append(scale(add(scale([F(0)]+P[-1],2*ell+1),scale(P[-2],-ell)),F(1,ell+1)))
checks=[]
for ell in range(1,32):
    left=scale(mul([F(1),F(0),F(-1)],diff(diff(diff(P[ell])))),-1)
    right=scale(diff(P[ell]),(ell-1)*(ell-2))
    for j in range(1,ell-1):
        if (ell-j)%2==0: right=add(right,scale(diff(P[j]),-4*(2*j+1)))
    assert left==right
    checks.append(ell)
out={'scope':'exact polynomial identity after dividing associated functions by sqrt(1-mu²)',
     'orders_checked':checks,'all_assertions_passed':True,
     'all_order_proof':'See RESULT.md; finite checks are not the proof.'}
Path(__file__).with_name('EXACT_IDENTITIES_OUTPUT.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out))
