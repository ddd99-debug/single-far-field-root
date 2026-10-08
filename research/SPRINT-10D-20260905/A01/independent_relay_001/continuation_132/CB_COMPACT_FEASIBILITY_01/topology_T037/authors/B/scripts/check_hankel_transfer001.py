"""Tiny exact identity check only: Hankel modulus recurrence l=0..6.
No PDE discretization, floating scattering, scan, continuation, or optimization.
The general-l proof remains B004/B005; these checks detect algebra mistakes.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import hashlib, json

ROOT = Path(__file__).resolve().parents[1]

def mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for j,x in enumerate(a):
        for m,y in enumerate(b): out[j+m]+=x*y
    return out

records=[]
for l in range(7):
    re=[F(0)]*(l+1); im=[F(0)]*(l+1)
    for j in range(l+1):
        a=F(factorial(l+j),factorial(j)*factorial(l-j)*2**j)
        if j%2==0: re[j]=a*(-1)**(j//2)
        else: im[j]=a*(-1)**((j-1)//2)
    rr,ii=mul(re,re),mul(im,im)
    modulus=[u+v for u,v in zip(rr,ii)]
    recurrence=[F(1)]
    for j in range(1,l+1):
        recurrence.append(recurrence[-1]*F((2*j-1)*(l*(l+1)-j*(j-1)),2*j))
    expected=[F(0)]*(2*l+1)
    for j,c in enumerate(recurrence): expected[2*j]=c
    assert modulus==expected
    for s in range(l):
        j=l-s
        assert recurrence[j-1]/recurrence[j] <= F(2,(l+1)*(s+1))
    records.append(dict(l=l,coefficients=[str(c) for c in recurrence],exact_identity=True,ratio_majorant=True))

# Exact rational identity underlying the infinite-tail point prefactor:
# sum_{l=m} (2l+1) z^(l+1) = z^(m+1)[(2m+1)/(1-z)+2z/(1-z)^2].
# Test the rational closed sum against an exact finite head plus the same tail.
z=F(1,4); m=4; stop=9
head=sum((2*l+1)*z**(l+1) for l in range(m,stop))
closed=lambda j:z**(j+1)*(F(2*j+1)/(1-z)+2*z/(1-z)**2)
assert closed(m)==head+closed(stop)
out=dict(question=__doc__,hankel_checks=records,geometric_series_check=dict(z=str(z),first_degree=m,split_degree=stop,lhs=str(closed(m)),rhs=str(head+closed(stop))),general_proof='B004_FULL_SOURCE_AND_TAIL.md and B005_ANTIPODAL_TRACE_AND_HIGH_OUTPUT_TRANSFER.md',source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),scope='Finite exact identity sanity checks; no full theorem verification and no numerical physical certificate.')
path=ROOT/'EXACT_ALGEBRA_001.json'
if path.exists(): raise RuntimeError('append-only output already exists')
path.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
