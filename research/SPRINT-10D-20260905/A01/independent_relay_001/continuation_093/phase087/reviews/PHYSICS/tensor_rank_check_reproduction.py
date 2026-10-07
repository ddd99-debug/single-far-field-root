"""Exact rational rank check for six physical angular tensor directions."""
from fractions import Fraction as F
from pathlib import Path
import json
v=[(1,0,-1),(-1,0,-1),(0,1,-1),(0,-1,-1),(F(2,3),F(2,3),F(-2,3)),(0,0,-2)]
d=(0,0,1)
for w in v:
    theta=[F(w[i])+d[i] for i in range(3)]
    assert sum(t*t for t in theta)==1
    assert w!=(0,0,0)
coords=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
M=[[F(w[i])*F(w[j]) for w in v] for i,j in coords]
A=[row[:] for row in M]
det=F(1)
for i in range(6):
    p=next(j for j in range(i,6) if A[j][i])
    if p!=i: A[p],A[i]=A[i],A[p]; det=-det
    x=A[i][i]; det*=x
    for j in range(i+1,6):
        c=A[j][i]/x
        for l in range(i,6): A[j][l]-=c*A[i][l]
assert det!=0
out={"status":"passed","arithmetic":"fractions.Fraction only","d":[0,0,1],
"vectors_theta_minus_d":[[str(x) for x in w] for w in v],
"symmetric_coordinate_order":["11","22","33","12","13","23"],
"determinant":str(det),"rank":6,
"scope":"rank of exact asymptotic target directions; actual finite-center matrices are made close by a proved asymptotic and remain independent"}
Path(__file__).with_name('TENSOR_RANK_CHECK.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out))
