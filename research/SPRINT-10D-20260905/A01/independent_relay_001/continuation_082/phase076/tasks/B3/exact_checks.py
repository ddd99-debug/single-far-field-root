"""Small exact rational/symbolic checks. These do not certify a physical pair."""
from fractions import Fraction
from math import prod
import json
from pathlib import Path

# Polynomials in sa,ca,sb,cb,a,b, represented by integer coefficient dictionaries.
N=6
def var(i):
    p=[0]*N;p[i]=1;return {tuple(p):1}
def add(p,q):
    r=dict(p)
    for m,c in q.items():r[m]=r.get(m,0)+c
    return {m:c for m,c in r.items() if c}
def neg(p):return {m:-c for m,c in p.items()}
def sub(p,q):return add(p,neg(q))
def mul(p,q):
    r={}
    for m,c in p.items():
        for n,d in q.items():
            e=tuple(x+y for x,y in zip(m,n));r[e]=r.get(e,0)+c*d
    return {m:c for m,c in r.items() if c}
one={(0,)*N:1}
sa,ca,sb,cb,a,b=[var(i) for i in range(N)]
jb=sub(sb,mul(b,cb)); ya=neg(add(ca,mul(a,sa)))
yb=neg(add(cb,mul(b,sb)));ja=sub(sa,mul(a,ca))
lhs=sub(mul(jb,ya),mul(yb,ja))
sin_delta=sub(mul(sb,ca),mul(cb,sa))
cos_delta=add(mul(cb,ca),mul(sb,sa))
rhs=sub(mul(sub(b,a),cos_delta),mul(add(one,mul(a,b)),sin_delta))
assert lhs==rhs
wrong=sub(mul(sub(a,b),cos_delta),mul(add(one,mul(a,b)),sin_delta))
assert lhs!=wrong

bounds=[]
for n in [10,20,40,80]:
    q=Fraction(5**(2*n),prod(range(1,2*n,2))**2)
    bounds.append({'n':n,'a':5,'numerator':q.numerator,'denominator':q.denominator,'float_for_reading_only':float(q)})
    if n>=20:assert q < Fraction(1,10**(n//2))
result={'scope':'exact polynomial sign check and rational upper bounds; no original-goal certificate','spherical_T1_identity':'exact dictionary equality passed','preserved_v1_cosine_sign':'rejected by exact dictionary inequality','real_control_radiation_bounds':bounds}
print(json.dumps(result,indent=2))
Path(__file__).with_name('exact_checks.json').write_text(json.dumps(result,indent=2))
