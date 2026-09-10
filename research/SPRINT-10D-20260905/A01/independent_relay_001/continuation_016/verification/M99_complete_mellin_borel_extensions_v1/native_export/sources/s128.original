"""Exact checks of the full conjugate product and Newton radial transfer."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as F
from math import factorial
import json,hashlib
import quadratic_base as q

def add(a,b):
    z=list(a)+[F(0)]*max(0,len(b)-len(a))
    for i,v in enumerate(b): z[i]+=v
    return z
def mul(a,b):
    z=[F(0)]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b): z[i+j]+=v*w
    return z
def der(a): return [i*a[i] for i in range(1,len(a))]
def minus(a): return [(-1)**i*v for i,v in enumerate(a)]
def combo(coef,basis):
    z=[F(0)]*max(map(len,basis))
    for v,p in zip(coef,basis):
        for i,w in enumerate(p): z[i]+=v*w
    return z
def trim(p):
    p=list(p)
    while len(p)>1 and p[-1]==0:p.pop()
    return p
def project(p,basis):
    rem=list(p); out=[F(0)]*(len(p)+1)
    for n in range(len(p)-1,-1,-1):
        v=rem[n]/basis[n+1][n];out[n+1]=v
        for k,c in enumerate(basis[n+1]):rem[k]-=v*c
    assert all(v==0 for v in rem)
    return out
def dd(ns,qs):
    vals=[qs[n] for n in ns]
    xs=[n*(n+1) for n in ns]
    for j in range(1,len(ns)):
        vals=[(vals[i+1]-vals[i])/(xs[i+j]-xs[i]) for i in range(len(vals)-1)]
    return vals[0]
def newton(p,qs):
    z=[F(0)]*len(p)
    for n,v in enumerate(p):
        for j in range(n//2+1):
            ns=list(range(n+1,n-2*j,-2))
            z[n-2*j]+=v*F(factorial(n),factorial(n-2*j))*dd(ns,qs)
    return z

def main():
    N=10; ps=q.poly_basis(2*N+4)
    ss=[[abs(v) for v in p] for p in ps]
    derivs=[der(p) for p in ss]
    U=[F(2*l+1,l+1) for l in range(N+1)]
    V=[F(l*l-3,l+2) for l in range(N+1)]
    DD=[F(3*l-2,l+3) for l in range(N+1)]
    TT=[F(l**3-5,l+4) for l in range(N+1)]
    U[:2]=V[:2]=[F(0),F(0)]
    Fu,Fv,Fd,Ft=[combo(v,ss[:N+1]) for v in (U,V,DD,TT)]
    dU,dV=der(der(Fu)),der(der(Fv))
    transformed=add(add(mul(minus(dV),Fd),mul(dV,minus(Fd))),
                    [-v for v in add(mul(minus(dU),Ft),mul(dU,minus(Ft)))])
    # Independently form E*(t)B(t), take 2 Im, then rotate t=iw and evenize.
    phases=[(F(1),F(0)),(F(0),F(-1)),(F(-1),F(0)),(F(0),F(1))]
    Er=[F(0)]*(N+1);Ei=Er.copy();Br=Er.copy();Bi=Er.copy()
    for l in range(N+1):
        pr,pi=phases[l%4]
        xr,xi=pr*U[l]-pi*V[l],pr*V[l]+pi*U[l]
        br,bi=pr*DD[l]-pi*TT[l],pr*TT[l]+pi*DD[l]
        for k,v in enumerate(der(der(ps[l]))):Er[k]+=xr*v;Ei[k]+=xi*v
        for k,v in enumerate(ps[l]):Br[k]+=br*v;Bi[k]+=bi*v
    actual=add(mul(Er,Bi),[-v for v in mul(Ei,Br)])
    rotated=[2*(-1)**(k//2)*v if k%2==0 else F(0) for k,v in enumerate(actual)]
    assert trim(rotated)==trim(transformed)
    tests=[]
    for selector in range(3):
        qs=[F((i+2)**selector,3**i*(i+1)) for i in range(len(ps))]
        for n in range(19):
            p=[F(0)]*n+[F(1)]
            spectral=project(p,derivs)
            back=combo([v*qs[l] for l,v in enumerate(spectral)],derivs[:len(spectral)])
            result=newton(p,qs)
            assert trim(back)==trim(result)
            tests.append([selector,n])
    # Explicit failure of treating the spectral power multiplier as dilation.
    alpha=F(2,3);qs=[alpha**(l+1) for l in range(len(ps))]
    example=newton([F(0),F(0),F(1)],qs)
    assert example==[(alpha**4-alpha**2)/5,F(0),alpha**4]
    out={'kind':'EXACT_RATIONAL_IDENTITIES','product_degree':N,
         'odd_product_identity':True,'newton_cases':tests,
         'power_multiplier_on_w_squared':[str(v) for v in example],
         'scope':'Polynomial identity checks supporting all-degree proofs; not an actual QTAIL certificate.',
         'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    dest=Path(__file__).resolve().parents[3]/'logs/relay001/continuation_016_signed_transform/transform_checks.json'
    if dest.exists(): raise FileExistsError(dest)
    dest.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
