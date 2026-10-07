from fractions import Fraction as Q
from math import factorial, comb
from pathlib import Path
from datetime import datetime, timezone
import json

def trim(p):
    p=list(p)
    while len(p)>1 and not p[-1]: p.pop()
    return p

def add(p,q):
    r=[Q(0)]*max(len(p),len(q))
    for i,a in enumerate(p): r[i]+=a
    for i,a in enumerate(q): r[i]+=a
    return trim(r)

def scale(p,a): return trim([x*a for x in p])
def mul(p,q):
    r=[Q(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): r[i+j]+=a*b
    return trim(r)

def power(p,n):
    r=[Q(1)]
    for _ in range(n): r=mul(r,p)
    return r

def deriv(p,n=1):
    for _ in range(n): p=[(i+1)*p[i+1] for i in range(len(p)-1)] or [Q(0)]
    return trim(p)

def poch(a,n):
    r=Q(1)
    for j in range(n): r*=a+j
    return r

def integral(p): return sum((2*a/Q(i+1) for i,a in enumerate(p) if i%2==0),Q(0))

C=[[Q(1)],[Q(0),Q(3)]]
for n in range(1,21):
    C.append(scale(add(scale([Q(0)]+C[n],2*n+3),scale(C[n-1],-(n+2))),Q(1,n+1)))
counts=dict(exponential_projection=0,angular_integral=0,weighted_rodrigues=0,orthogonal_norm=0,beta_generator=0)

for N in range(21):
    p=[Q(0)]
    for n in range(N%2,N+1,2):
        r=(N-n)//2
        a=Q(1)/(2**n*poch(Q(3,2),n)*4**r*factorial(r)*poch(Q(n)+Q(5,2),r))
        p=add(p,scale(C[n],a))
    assert p==[Q(0)]*N+[Q(1,factorial(N))]
    counts['exponential_projection']+=1

for n in range(21):
    p=[Q(0)]
    for r in range(n//2+1):
        term=mul([Q(0)]*(n-2*r)+[Q(1)],power([Q(-1),Q(0),Q(1)],r))
        p=add(p,scale(term,comb(n,2*r)*poch(Q(1,2),r)/poch(Q(2),r)))
    p=scale(p,poch(Q(3),n)/factorial(n))
    assert p==C[n]
    counts['angular_integral']+=1
    norm=integral(mul([Q(1),Q(0),Q(-1)],mul(C[n],C[n])))
    assert norm==Q(2*(n+1)*(n+2),2*n+3)
    counts['orthogonal_norm']+=1

for n in range(17):
    lhs=mul([Q(1),Q(0),Q(-1)],C[n])
    rhs=scale(deriv(power([Q(1),Q(0),Q(-1)],n+1),n),Q((-1)**n*(n+2),2**(n+1)*factorial(n)))
    assert lhs==rhs
    counts['weighted_rodrigues']+=1

for n in range(41):
    phi_coeff=Q((n+1)*(n+2),2*factorial(n))
    beta_moment=poch(Q(1),n)/poch(Q(3,2),n)
    assert phi_coeff*beta_moment==poch(Q(3),n)/(factorial(n)*poch(Q(3,2),n))
    counts['beta_generator']+=1

result=dict(timestamp_utc=datetime.now(timezone.utc).isoformat(),arithmetic='Python standard-library exact integers and Fraction',status='all finite normalization checks passed',counts=counts,total=sum(counts.values()),scope='Finite exact normalization cross-checks; the complete infinite-series and sector theorems are the written proof, not certified by these samples',native_request=False)
out=Path(__file__).resolve().with_suffix('.json')
assert not out.exists(), 'Preserve each actual output; do not overwrite'
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))

