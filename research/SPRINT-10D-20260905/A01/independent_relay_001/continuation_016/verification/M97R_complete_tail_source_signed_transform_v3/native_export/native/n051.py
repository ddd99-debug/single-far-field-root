"""Exact rational check of direct complex multiplication vs all-shell reindexing.
Arbitrary rational test vectors check algebra only, not physical solvability.
"""
import sys
sys.dont_write_bytecode=True
from fractions import Fraction as F
from pathlib import Path
import json,hashlib
import matched_source as m

def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a): return (a[0],-a[1])
def scale(a,b): return (a[0]*b,a[1]*b)
ph=[(F(1),F(0)),(F(0),F(-1)),(F(-1),F(0)),(F(0),F(1))]
N=9
ps=m.q.poly_basis(2*N+4)
U=[F(2*i+1,i+1) for i in range(N+1)]
V=[F(i*i-3,i+2) for i in range(N+1)]
D=[F(3*i-2,i+3) for i in range(N+1)]
T=[F(i**3-5,i+4) for i in range(N+1)]
U[0]=U[1]=V[0]=V[1]=F(0)
E=[(F(0),F(0)) for _ in range(N+1)]
B=[(F(0),F(0)) for _ in range(N+1)]
for i in range(N+1):
    x=mul(ph[i%4],(U[i],V[i])); z=mul(ph[i%4],(D[i],T[i]))
    for k,v in enumerate(m.deriv(m.deriv(ps[i]))): E[k]=add(E[k],scale(x,v))
    for k,v in enumerate(ps[i]): B[k]=add(B[k],scale(z,v))
pol=[F(0)]*(2*N+1)
for i,x in enumerate(E):
    for j,y in enumerate(B): pol[i+j]+=2*mul(conj(x),y)[1]
def get(v,i): return v[i] if 0<=i<=N else F(0)
checks=[]
for l in range(1,2*N,2):
    direct=F(2*l+1,2*l*(l+1))*m.moment(m.product(m.product(pol,[F(1),F(0),F(-1)]),m.deriv(ps[l])))
    paired=F(0)
    for s in range(N+1):
        total=l+1+2*s
        for j in range(2,total+1):
            n=total-j
            a=(m.kernel_integral(l,n+2,j-2,ps)*get(U,n+2)*get(T,j-2)
               if n+2<=N and j-2<=N else F(0))
            b=(m.kernel_integral(l,j,n,ps)*get(V,j)*get(D,n)
               if j<=N and n<=N else F(0))
            paired+=2*(-1)**((l+1)//2+s+j)*(a-b)
    assert direct==paired,(l,direct,paired)
    checks.append({'odd_degree':l,'direct_exact':str(direct),'all_shell_reindexed_exact':str(paired)})
out={'kind':'EXACT_RATIONAL_ALGEBRA_TEST','N':N,'checks':checks,
     'scope':'Independent polynomial complex product vs signed shifted kernel; arbitrary vectors, not an infinite-tail certificate.',
     'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
dest=Path(__file__).resolve().parents[3]/'logs/relay001/continuation_016_signed_transform/algebra_checks.json'
if dest.exists(): raise FileExistsError(dest)
dest.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
