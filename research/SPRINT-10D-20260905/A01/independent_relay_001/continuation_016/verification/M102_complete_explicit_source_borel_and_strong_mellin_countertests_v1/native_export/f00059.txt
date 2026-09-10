"""Exact rational sine-minus-x-cosine signs; no floating arithmetic."""
from fractions import Fraction as F
from math import factorial
import json,hashlib
from pathlib import Path
rows=[]
for x,sign in [(F(4),1),(F(9,2),-1),(F(77,10),-1),(F(8),1)]:
    N=80
    ss=sum(((-1)**k*x**(2*k+1)/factorial(2*k+1) for k in range(N)),F(0))
    cc=sum(((-1)**k*x**(2*k)/factorial(2*k) for k in range(N)),F(0))
    error=x**(2*N+1)/factorial(2*N+1)+x*x**(2*N)/factorial(2*N)
    lo=ss-x*cc-error;hi=ss-x*cc+error
    assert (lo>0 if sign>0 else hi<0)
    rows.append({'x':str(x),'terms_per_series':N,'lower':str(lo),'upper':str(hi),'sign':sign})
print(json.dumps({'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'proof':'After the retained Taylor terms, both alternating tails decrease in absolute value. Each remainder is bounded by its first omitted term. Fractions retain exact endpoints.','rows':rows},indent=2))
