"""Exact integer-polynomial check only; no approximate scattering claim."""
from pathlib import Path
from collections import defaultdict
from datetime import datetime, timezone
import json

def add(*ps):
    out=defaultdict(int)
    for p in ps:
        for key,v in p.items():out[key]+=v
    return {key:v for key,v in out.items() if v}
def scale(p,n):return {key:n*v for key,v in p.items()}
def mul(p,q):
    out=defaultdict(int)
    for (a,b),v in p.items():
        for (c,d),w in q.items():out[(a+c,b+d)]+=v*w
    return {key:v for key,v in out.items() if v}
FA={(3,0):1,(1,0):-15}; FB={(0,3):1,(0,1):-15}
GA={(2,0):6,(0,0):-15}; GB={(0,2):6,(0,0):-15}
lhs=add(mul(GB,FA),scale(mul(FB,GA),-1))
rhs=mul({(1,0):1,(0,1):-1},{(2,2):6,(1,1):75,(2,0):-15,(0,2):-15,(0,0):225})
assert lhs==rhs
# The second bracket is 3*(2*(AB)^2+15*AB+75-5*(B-A)^2).
inside=scale(add({(2,2):2,(1,1):15,(0,0):75},scale(mul({(0,1):1,(1,0):-1},{(0,1):1,(1,0):-1}),-5)),3)
assert inside=={(2,2):6,(1,1):75,(2,0):-15,(0,2):-15,(0,0):225}
out={'observed_utc':datetime.now(timezone.utc).isoformat(),'arithmetic':'exact integer bivariate polynomials','determinant_factorization':True,'product_difference_reduction':True,'scope':'Algebraic identities only; no numerical eigensolve, verifier verdict, nonlinear path or original scattering equality certified.'}
path=Path(__file__).with_name('ROOT_HIGH_MULTIPLICITY_EXACT_CHECK.json')
assert not path.exists()
path.write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
print(json.dumps(out,indent=2))
