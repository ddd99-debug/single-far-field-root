from pathlib import Path
from fractions import Fraction as F
from math import comb
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def rank(a):
 a=[[F(x) for x in row] for row in a]; row=0
 for col in range(len(a[0])):
  z=next((j for j in range(row,len(a)) if a[j][col]),None)
  if z is None: continue
  a[row],a[z]=a[z],a[row]; d=a[row][col]; a[row]=[x/d for x in a[row]]
  for j in range(row+1,len(a)):
   if a[j][col]:
    d=a[j][col]; a[j]=[x-d*y for x,y in zip(a[j],a[row])]
  row+=1
  if row==len(a): break
 return row
out=[]
for n in range(2,42,2):
 N=n+4
 A=[[0]*(N-1) for _ in range(N-1)]
 for i in range(1,N):
  j=N-i
  if i>=2: A[i-2][i-1]+=i*(i-1)
  if j>=2: A[i][i-1]+=j*(j-1)
 b=[0]*(N-1)
 for j in range(1,n+1,2): b[n-j+1]=comb(n,j)*(-1)**((j-1)//2)
 r=rank(A); ra=rank([row+[bb] for row,bb in zip(A,b)])
 # Exact integral via product-to-sum, independently of displayed simplification.
 def sinint(m): return F(1-(-1)**(m//2),m) if m else F(0)
 def sc(m,q): return (sinint(m+q)+sinint(m-q))/2
 I=(sc(n+4,n-2)-sc(n+4,n+2))/4
 expected=-F(n*(n+4),12*(n+1)*(n+3))
 assert I==expected and I<0 and r==N-2 and ra==N-1
 out.append(dict(n=n,laplacian_rank=r,augmented_rank=ra,integral=str(I)))
result={'arithmetic':'exact Fraction and integer binomial coefficients','test_scope':'finite cross-check only; arbitrary even n is proved symbolically in P.md','rows':out,'kelvin_Vxy_at_k_a_b_z_1':str(F(24,3**4))}
(p/'check.json').write_bytes(json.dumps(result,indent=2).encode())
print(json.dumps(result,indent=2))
