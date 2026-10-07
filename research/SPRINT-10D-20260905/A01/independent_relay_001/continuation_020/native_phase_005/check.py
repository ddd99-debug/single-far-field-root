from fractions import Fraction as F
from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
# Sphere moments divided by 4*pi. Dirichlet(1/2,1/2,1/2) moments.
def odddf(n):
    q=1
    for i in range(1,n+1,2): q*=i
    return q
def moment(exps):
    if any(i%2 for i in exps):return F(0)
    q=1
    for i in exps:q*=odddf(i-1)
    return F(q,odddf(sum(exps)+1))
basis=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
rows=[]
for i,j in basis:
    row=[]
    for k,l in basis:
        ex=[0,0,0]
        for u in [i,j,k,l]:ex[u]+=1
        row.append(moment(ex)*(1 if k==l else 2))
    rows.append(row)
expect=[[F(2*(i==k and j==l)+(i==j and k==l),15) for k,l in basis] for i,j in basis]
assert rows==expect
A=[r[:] for r in rows]
det=F(1)
for i in range(6):
    piv=next(j for j in range(i,6) if A[j][i])
    if piv!=i:A[i],A[piv]=A[piv],A[i];det=-det
    q=A[i][i];det*=q
    A[i]=[v/q for v in A[i]]
    for j in range(i+1,6):
        c=A[j][i];A[j]=[u-c*v for u,v in zip(A[j],A[i])]
assert det==F(5*2**5,15**6)
# The unused two-component rank-five direction is diagonal(-1,-1,4).
K=[[-1,0,0],[0,-1,0],[0,0,4]]
tr=sum(K[i][i] for i in range(3))
M=[[2*K[i][j]+tr*(i==j) for j in range(3)] for i in range(3)]
assert M==[[0,0,0],[0,0,0],[0,0,10]]
out={'arithmetic':'exact fractions','moment_matrix_divided_by_4pi':[[str(x) for x in r] for r in rows],'determinant':str(det),'rank':6,'rank_five_kernel_image':M,'passed':True,'scope':'moment normalization and six-control invertibility, not numerical solution of a spectral family'}
(p/'check.json').write_bytes(json.dumps(out,indent=2).encode())
print(json.dumps(out))
