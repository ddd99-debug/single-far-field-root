"""Exact finite diagnostics for the subsequent root-proposed type extension.
The all-degree and entire-function proof is Section 7 of NOTE.md.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import hashlib,json

def dd(ls,q):
 nodes=[l*(l+1) for l in ls];v=F(0)
 for h,l in enumerate(ls):
  d=1
  for k,x in enumerate(nodes):
   if k!=h:d*=nodes[h]-x
  v+=q[l]/d
 return v
def T(n,q):
 return {n-2*j:F(factorial(n),factorial(n-2*j))*dd(list(range(n+1,n-2*j,-2)),q) for j in range(n//2+1)}
def compose(n,q,r):
 v={}
 for h,c in T(n,q).items():
  for k,d in T(h,r).items():v[k]=v.get(k,F(0))+c*d
 return {k:c for k,c in v.items() if c}
maxn=24;bounds=0;inverse_bounds=0;compositions=0
for alpha in (F(1,3),F(2,3),F(4,5)):
 for mode in ('positive','alternating_within_parity','periodic_rational'):
  amplitude={l:(F(1) if mode=='positive' else F((-1)**((l-1)//2)) if mode=='alternating_within_parity' else F((-1)**l*(1+l%7),3)) for l in range(1,maxn+2)}
  M=max(abs(v) for v in amplitude.values());m=min(abs(v) for v in amplitude.values())
  q={l:amplitude[l]*alpha**(l+1) for l in amplitude};r={l:1/q[l] for l in q}
  for n in range(maxn+1):
   assert compose(n,q,r)=={n:F(1)};compositions+=1
   for j in range(n//2+1):
    h=n-2*j;ls=list(range(n+1,h,-2));dq=abs(dd(ls,q));dr=abs(dd(ls,r))
    assert dq<=M*alpha**(h+2)/F(5**j*factorial(j));bounds+=1
    assert dr<=alpha**(-(n+2))/F(m*5**j*factorial(j));inverse_bounds+=1
    for sigma in (F(1,2),F(1),F(5)):
     assert dq*sigma**n/(alpha*sigma)**h<=M*alpha**2*sigma**(2*j)/F(5**j*factorial(j))
     assert dr*sigma**n/(sigma/alpha)**h<=alpha**(-2)*sigma**(2*j)/F(m*alpha**(2*j)*5**j*factorial(j))
alpha=F(2,3);q={l:alpha**(l+1) for l in range(1,maxn+2)}
sample=T(2,q);assert sample=={2:alpha**4,0:-alpha**2*(1-alpha**2)/5}
out={'status':'EXACT_DECAY_EXTENSION_FINITE_DIAGNOSTIC_PASS_NOT_NATIVE_VERIFICATION','source':'Subsequent root-proposed extension; Section 7 of NOTE.md is the independent general proof.',
 'max_degree':maxn,'alpha_values':['1/3','2/3','4/5'],'multiplier_amplitude_patterns':3,
 'exact_decay_divided_difference_bounds':bounds,'exact_reciprocal_divided_difference_bounds':inverse_bounds,
 'exact_inverse_compositions':compositions,'exact_changed_Taylor_norm_term_bounds':(bounds+inverse_bounds)*3,
 'sample_alpha_2_over_3_T_w2':{str(k):str(v) for k,v in sample.items()},
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'scope':'Finite tests support formula bookkeeping only; no native fresh verdict, nonlinear noncancellation, QTAIL or original-obstacle conclusion.'}
print(json.dumps(out,indent=2))
