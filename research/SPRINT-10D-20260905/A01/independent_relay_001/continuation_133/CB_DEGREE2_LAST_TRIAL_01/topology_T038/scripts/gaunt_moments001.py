from fractions import Fraction as F
import json
from pathlib import Path
p=Path(__file__).resolve().parents[1]
def add(a,b):
 r=[F(0)]*max(len(a),len(b))
 for i,v in enumerate(a):r[i]+=v
 for i,v in enumerate(b):r[i]+=v
 while len(r)>1 and not r[-1]:r.pop()
 return r
def scale(a,s):return [v*s for v in a]
def mul(a,b):
 r=[F(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):r[i+j]+=x*y
 return r
def pjcoef(m):
 r=[F(1)]
 for q in range(m):r=mul(r,[F(-q*(q+1)),F(2)])
 import math
 return scale(r,F(1,2**m*math.factorial(m)**2))
def endpoint_jets(l,order):
 fixed={0:[F(1)],1:[F(1),F(1)],2:[F(1),F(3),F(3,2)]}[l]
 return [sum_poly([scale(pjcoef(m-r),v) for r,v in enumerate(fixed) if r<=m]) for m in range(order+1)]
def sum_poly(items):
 r=[F(0)]
 for a in items:r=add(r,a)
 return r
def action(jets):
 return [add(scale(jets[m+1],(m+1)**2),mul(jets[m],[F(m*(m+1),2),F(-1)])) for m in range(len(jets)-1)]
res={}
for l in [0,1,2]:
 jets=endpoint_jets(l,6)
 moments=[]
 for r in range(7):
  moments.append([str(c) for c in jets[0]])
  if r<6:jets=action(jets)
 res[str(l)]=moments
out={"question":"Exact degree0,1,2 Gaunt central moments E[(c_s-c_j)^r], r<=6, polynomial in c_j. No PDE truncation.","coefficient_order":"ascending powers of c_j; c_j=j(j+1)/2","moments":res}
dest=p/"calculations/GAUNT_CENTRAL_MOMENTS_001.json";dest.parent.mkdir(parents=True,exist_ok=True)
if dest.exists():raise RuntimeError("append-only collision")
dest.write_text(json.dumps(out,indent=2),encoding="utf-8")
print(json.dumps(out,indent=2))

