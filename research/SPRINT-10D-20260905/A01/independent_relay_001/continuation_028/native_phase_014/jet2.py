from pathlib import Path
from fractions import Fraction as F
from math import comb,factorial
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
ZMAX=12
def add(d,key,value):
 if value:
  d[key]=d.get(key,F(0))+value
  if not d[key]: del d[key]
def potential(k2):
 E={(1,0,0):F(2),(2,0,0):F(1),(0,2,0):F(1,3),(0,0,2):F(1,3)}
 power={(0,0,0):F(1)}; V={}
 for h in range(17):
  for key,v in power.items(): add(V,key,F(k2,9)*(-1)**h*(h+1)*v)
  nxt={}
  for a,v in power.items():
   for b,w in E.items():
    c=tuple(x+y for x,y in zip(a,b))
    if c[0]+c[1]<=4 and c[2]<=ZMAX: add(nxt,c,v*w)
  power=nxt
 return V
def reducer(N,parity):
 ij=[(N-j,j) for j in range(parity,N+1,2)]
 low=[(N-2-j,j) for j in range(parity,N-1,2)]
 M=[[F(0) for _ in ij] for _ in range(len(low)+1)]
 for col,(i,j) in enumerate(ij):
  if i>=2: M[low.index((i-2,j))][col]+=F(i*(i-1),3)
  if j>=2: M[low.index((i,j-2))][col]+=j*(j-1)
  M[-1][col]=1 # Trace at t=s; other trace follows from fixed parity.
 rows=len(M); cols=len(ij)
 A=[row+[F(int(i==j)) for j in range(rows)] for i,row in enumerate(M)]
 piv=[]; r=0
 for c in range(cols):
  q=next((j for j in range(r,rows) if A[j][c]),None)
  if q is None: continue
  A[r],A[q]=A[q],A[r]; d=A[r][c]; A[r]=[v/d for v in A[r]]
  for j in range(rows):
   if j!=r and A[j][c]:
    d=A[j][c]; A[j]=[v-d*w for v,w in zip(A[j],A[r])]
  piv.append(c); r+=1
  if r==rows: break
 return ij,low,A,piv
def run(n,k2=1):
 parity=0 if (n//3)%2 else 1
 P={}; Q={}
 for j in range(parity,n+1,2):
  i=n-j
  c=F(comb(n,j)*(-1)**((j-parity)//2)*3**((i-1)//2))
  for z in range(ZMAX+1): add(Q,(i,j,z,(z,0)),c/F(factorial(z)))
 P[n]=Q; V=potential(k2); stages=[]
 for N in range(n+1,n+7):
  target=N-2; rhs={}
  for (i,j,z,a),v in P.get(target,{}).items():
   if z>=2: add(rhs,(i,j,z-2,a),-v*z*(z-1))
  for (i,j,z),v in V.items():
   for (h,l,w,a),q in P.get(target-i-j,{}).items():
    if z+w<=ZMAX: add(rhs,(i+h,j+l,z+w,(a[0],a[1]+1)),-v*q)
  ij,low,A,piv=reducer(N,parity); nr=len(A); nc=len(ij)
  raw=[{} for _ in range(nr)]
  for (i,j,z,a),v in rhs.items(): add(raw[low.index((i,j))],(z,a),v)
  transformed=[]
  for row in A:
   d={}
   for h in range(nr):
    for key,v in raw[h].items(): add(d,key,row[nc+h]*v)
   transformed.append(d)
  constraints=[]
  for row in transformed[len(piv):]:
   c={str(a):str(v) for (z,a),v in sorted(row.items()) if z==0 and v}
   constraints.append(c)
  stages.append({'degree':N,'rank':len(piv),'unknowns':nc,'constraints_at_Z0':constraints})
  if len(piv)<nc:
   assert N==n+6
   return {'n':n,'k_squared':'K, a formal indeterminate','potential':'k²/[3(s+1)²+t²+Z²]²','operator':'(1/3)partial_s²+partial_t²+partial_Z²','boundary':'t=+s and t=-s','A_derivative_convention':'key (j,h) means A^(j)(0)*K^h; full Z jets retained with margin12','stages':stages}
  Q={}
  for row,c in enumerate(piv):
   i,j=ij[c]
   for (z,a),v in transformed[row].items(): add(Q,(i,j,z,a),v)
  P[N]=Q
out=[run(n) for n in (3,6,9,12)]
(p/'jet2.json').write_bytes(json.dumps({'scope':'exact finite formal-jet diagnostic of the ACTUAL exceptional spherical Kelvin potential; not a convergent physical field or an arbitrary-n theorem','calculations':out},indent=2).encode())
print(json.dumps(out,indent=2))
