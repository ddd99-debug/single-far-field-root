"""Exact rational check of the leading small-ball wall-Gram coefficient.
No scattering solve, floating-point evaluation, packages, or model calls.
All sphere integrals are normalized by 4*pi.
"""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path

Z=(0,0,0)
def add(p,q):
    r=p.copy()
    for m,c in q.items(): r[m]=r.get(m,F(0))+c
    return {m:c for m,c in r.items() if c}
def scale(p,c): return {m:c*v for m,v in p.items() if c*v}
def mul(p,q):
    r={}
    for a,c in p.items():
        for b,d in q.items():
            m=tuple(a[i]+b[i] for i in range(3))
            r[m]=r.get(m,F(0))+c*d
    return r
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def lin(v): return {tuple(int(i==j) for i in range(3)):F(v[j]) for j in range(3) if v[j]}
def df(n):
    out=1
    while n>0: out*=n; n-=2
    return out
def integral(p):
    out=F(0)
    for m,c in p.items():
        if any(n%2 for n in m): continue
        out+=c*F(df(m[0]-1)*df(m[1]-1)*df(m[2]-1),df(sum(m)+1))
    return out

E=[tuple(int(i==j) for i in range(3)) for j in range(3)]
tests=[]
for i in range(3):
    tests.append(E[i])
    for j in range(i+1,3): tests.append(tuple(E[i][r]+E[j][r] for r in range(3)))
count=0
for e in tests:
    ew=lin(e)
    # Degree-zero / degree-two phase term, for every symmetric Hessian basis.
    for i in range(3):
        for j in range(i,3):
            H=[[0]*3 for _ in range(3)]
            H[i][j]=H[j][i]=1
            hww={}
            for l,m in product(range(3),repeat=2):
                hww=add(hww,scale(mul(lin(E[l]),lin(E[m])),H[l][m]))
            ehw=lin([sum(e[l]*H[l][m] for l in range(3)) for m in range(3)])
            got=5*integral(mul(ew,add(ehw,scale(mul(ew,hww),-1))))
            expected=F(sum(e[l]*H[l][m]*e[m] for l,m in product(range(3),repeat=2)))-F(dot(e,e)*sum(H[l][l] for l in range(3)),3)
            assert got==expected,(e,H,got,expected)
            count+=1
    # Degree-one self term: coefficient matrix is real symmetric, so its
    # contraction with conjugate(g_l)*g_m has identically zero imaginary part.
    K=[[F(0)]*3 for _ in range(3)]
    for l,m in product(range(3),repeat=2):
        term=add({Z:F(e[m])},scale(mul(ew,lin(E[m])),-1))
        K[l][m]=integral(mul(mul(ew,lin(E[l])),term))
    assert all(K[l][m]==K[m][l] for l,m in product(range(3),repeat=2))
    count+=9
    # All would-be O(1) phase terms are odd.
    for m in range(3):
        term=add({Z:F(e[m])},scale(mul(ew,lin(E[m])),-1))
        assert integral(mul(ew,term))==0
        count+=1
    # Pressure cross term: 6 integral (e.omega)(g.omega)=2 e.g.
    for m in range(3):
        assert 6*integral(mul(ew,lin(E[m])))==2*e[m]
        count+=1

result={"status":"passed","arithmetic":"fractions.Fraction only","universal_coefficient_checks":count,
"normalization":"sphere integral divided by 4*pi",
"identity":"Q_ball(e)=4*pi*a*Im(conj(A)*(H[e,e]-2*i*k*(e.d)*(g.e)))+O(a^2), using tr(H)=-k^2*A",
"scope":"exact coefficient algebra only; the analytic all-mode remainder and physical feedback are proved in PROOF_OR_ATTEMPT.md"}
out=Path(__file__).with_name('SPHERE_MOMENT_CHECK.json')
out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result))
