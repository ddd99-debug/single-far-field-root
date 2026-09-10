"""Exact rational check of complete Taylor central/overflow reindexing."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as F
from math import factorial
import json,hashlib
import transform_checks as t
N=9;ps=t.q.poly_basis(2*N+4);ss=[[abs(v) for v in p] for p in ps]
def vector_wall(offset):
    U=[F(l+offset,l+1) for l in range(N+1)]
    V=[F(l*l-offset,l+2) for l in range(N+1)]
    DD=[F(2*l-offset,l+3) for l in range(N+1)]
    TT=[F(l**3+offset,l+4) for l in range(N+1)]
    U[:2]=V[:2]=[F(0),F(0)]
    return [t.combo(v,ss[:N+1]) for v in (U,V,DD,TT)]
def at(v,n):return v[n] if 0<=n<len(v) else F(0)
def J(w,m,q):
    u,v,d,z=w
    return m*(m-1)*at(v,m)*at(d,q)-(q+2)*(q+1)*at(u,q+2)*at(z,m-2)
def source(w,A):
    u,v,d,z=w;u2=t.der(t.der(u));v2=t.der(t.der(v))
    p=t.add(t.add(t.mul(t.minus(v2),d),t.mul(v2,t.minus(d))),
            [-x for x in t.add(t.mul(t.minus(u2),z),t.mul(u2,t.minus(z)))])
    return [x/A for x in p]
a,b=vector_wall(3),vector_wall(7);Aa,Ab=F(-2,3),F(5,7)
ca,cb=source(a,Aa),source(b,Ab)
qs=[F((l+3)**2,2**l*(l+1)) for l in range(len(ps))]
direct=t.add(cb,[-v for v in t.newton(ca,qs)])
rows=[]
for n in range(0,2*N,2):
    central=overflow=F(0)
    for m in range(2,2*N+2):
        amp=J(b,m,n+2-m)/Ab if m<=n+2 else F(0)
        jmin=max(0,(m-n-1)//2)
        for j in range(jmin,(len(ca)-1-n)//2+1):
            nodes=list(range(n+1,n+2*j+2,2))
            amp-=F(factorial(n+2*j),factorial(n))*t.dd(nodes,qs)*J(a,m,n+2*j+2-m)/Aa
        if m<=n+2:central+=2*(-1)**m*amp
        else:overflow+=2*(-1)**m*amp
    assert central+overflow==at(direct,n),(n,central,overflow,at(direct,n))
    rows.append({'n':n,'central':str(central),'overflow':str(overflow),'direct':str(at(direct,n))})
coefficient_checks=0
for n in range(14):
    rising=F(1)
    for s in range(6):
        if s:rising*=F(2*n+2*s-1,2)
        l=n+2*s
        if l>=len(ss):continue
        assert ss[l][n]/ss[n][n]==rising/factorial(s)
        coefficient_checks+=1
out={'kind':'EXACT_RATIONAL_COMPLETE_REDUCTION_CHECK','rows':rows,
     'angular_coefficient_cases':coefficient_checks,
     'scope':'Algebraic identities for arbitrary finite vectors, not physical or QTAIL evidence.',
     'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
dest=Path(__file__).resolve().parents[3]/'logs/relay001/continuation_016_signed_transform/reduction_checks.json'
if dest.exists():raise FileExistsError(dest)
dest.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
