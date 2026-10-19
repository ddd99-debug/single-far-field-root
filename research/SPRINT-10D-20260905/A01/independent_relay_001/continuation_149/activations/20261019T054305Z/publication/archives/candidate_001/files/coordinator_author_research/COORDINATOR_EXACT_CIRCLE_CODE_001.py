from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
from datetime import datetime,timezone
import json
# Exact bivariate polynomial; no numerical geometry or sampling.
def add(a,b):
 d=defaultdict(F,a)
 for k,v in b.items():d[k]+=v
 return {k:v for k,v in d.items() if v}
def mul(a,b):
 d=defaultdict(F)
 for (i,j),x in a.items():
  for (k,l),y in b.items():d[i+k,j+l]+=x*y
 return {k:v for k,v in d.items() if v}
def scale(a,c):return {k:v*c for k,v in a.items() if v*c}
def power(a,n):
 o={(0,0):F(1)}
 for _ in range(n):o=mul(o,a)
 return o
x={(1,0):F(1)};y={(0,1):F(1)};z=scale(add(x,y),-1)
s2=add(add(power(x,2),power(y,2)),power(z,2));s4=add(add(power(x,4),power(y,4)),power(z,4))
res=add(s4,scale(power(s2,2),-F(1,2)));assert res=={}
A=Path(__file__).resolve().parents[1];out={'at':datetime.now(timezone.utc).isoformat(),'claim':'sum u_j^4=one_half(sum u_j^2)^2 for u1+u2+u3=0','exact_residual_coefficients':res,'arithmetic':'rational polynomial identity, standard library only','scope':'Only the elementary identity used in coordinator finite-cut argument; not a source surgery, target certificate or independent proof verification'}
(A/'native/generation/data/c149.refs/COORDINATOR_CIRCLE_EXACT_OUTPUT.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
