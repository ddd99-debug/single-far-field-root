"""Exact scalar test of the actual fully reduced system; evidence, not proof.
Question: does the proposed all-gap O(p^2) law survive the full a=epsilon=0,
kappa=1,k^2=K symbolic, alpha=2pi/3 subcase after the actual phi?
No parameter/root/physical-mode search. b stays symbolic. Every PDE and wall
term through the selected cutoff and both nonresonant characters are retained.
"""
import sys,time,json
from pathlib import Path
import sympy as sp
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
N=int(sys.argv[1]) if len(sys.argv)>1 else 3
R,p,b,K=ring("p,b,K",QQ)
F=R.to_field()
p,b,K=F.gens
zero,one=F.zero,F.one
t0=time.monotonic()
def c(x): return F.ground_new(QQ.convert(x))
def trim(a):
    while len(a)>1 and not a[-1]: a.pop()
    return a
def add(a,z):
    out=[zero]*max(len(a),len(z))
    for i,v in enumerate(a): out[i]+=v
    for i,v in enumerate(z): out[i]+=v
    return trim(out)
def scale(a,s): return trim([v*s for v in a])
def mul(a,z):
    out=[zero]*(len(a)+len(z)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(z): out[i+j]+=v*w
    return trim(out)
def ev(a,x):
    out=zero
    for v in reversed(a): out=out*x+v
    return out
def div(a,x): # a = quotient*(L-x)+remainder
    if len(a)==1:return [zero],a[0]
    q=[zero]*(len(a)-1)
    q[-1]=a[-1]
    for j in range(len(q)-2,-1,-1):q[j]=a[j+1]+x*q[j+1]
    return trim(q),a[0]+x*q[0]
def binom(x,j):
    out=one
    for i in range(j):out=out*(x-i)/(i+1)
    return out
def sine(n): return [0,1,-1][n%3] # divided by zeta
def cosine(n): return [c(1),c(-1)/2,c(-1)/2][n%3]
def traceweight(P,t,a,e,j):
    alt=sum(((-1)**(j-v))*binom(P+a,v)*binom(c(e),j-v)
            for v in range(j+1))
    if j%2==0:
        fac=(-1)**(j//2)*(-b/8)**j*c(QQ(3,4))**(j//2)*sine(t+a-e)
    else:
        fac=(-1)**((j-1)//2)*(-b/8)**j*c(QQ(3,4))**((j-1)//2)*cosine(t+a-e)
    return fac*alt
top=3*(N+1)
W=[[ [zero] for j in range(top+1)] for i in range(top+1)]
for t in range(top+1):
    P=p+t
    V=[{} for _ in range(top-t+1)]
    V[0][0,0]=[one]
    for s in range(2,top-t+1):
        out={}
        for h in range(s-1):
            Q=[K,one] if h==0 else [zero,c(h+1)/2**h]
            for (a,e),v in V[s-2-h].items():
                for j in range(h+1):
                    aa,ee=a+j+1,e+h-j+1
                    val=scale(mul(Q,v),-c(sp.binomial(h,j))/(4*(P+aa)*ee))
                    out[aa,ee]=add(out.get((aa,ee),[zero]),val)
        V[s]=out
    for s in range(top-t+1):
        val=[zero]
        for j in range(s//3+1):
            for (a,e),v in V[s-3*j].items():
                val=add(val,scale(v,traceweight(P,t,a,e,j)))
        W[t+s][t]=val
    print("wall_column",t,"elapsed",round(time.monotonic()-t0,3),flush=True)
H=[[ [zero] for i in range(N+2)] for t in range(top+1)]
for t in range(top+1):
    if t%3==0:H[t][t//3]=[one]
    else:
        for i in range(t//3+1):
            total=[zero]
            for u in range(3*i,t):total=add(total,mul(W[t][u],H[u][i]))
            H[t][i]=scale(total,-c(1)/sine(t))
raw=[[ [zero] for i in range(N+1)] for j in range(N+1)]
for j in range(N+1):
    d=3*j+3
    K=(p+3*j)/(8*(p+3*j+1)*(p+3*j+2))
    for i in range(j+1):
        total=[zero]
        for u in range(3*i,d):total=add(total,mul(W[d][u],H[u][i]))
        if i==j:
            diag=scale(total,-1/K)
            expected=[b*(p+3*j+1)*(p+3*j+2),one]
            assert trim(add(diag,scale(expected,-1)))==[zero],("diag",j)
        else:raw[j][i]=scale(total,1/K)
    print("raw_row",j,"elapsed",round(time.monotonic()-t0,3),flush=True)
red=[[zero]*(N+1) for j in range(N+1)]
Z=[[ [zero] for i in range(N+1)] for j in range(N+1)]
for j in range(1,N+1):
    for i in range(j-1,-1,-1):
        total=raw[j][i]
        for k in range(i+1,j):total=add(total,scale(Z[j][k],red[k][i]))
        lam=-b*(p+3*i+1)*(p+3*i+2)
        Z[j][i],red[j][i]=div(total,lam)
    print("reduced_row",j,"elapsed",round(time.monotonic()-t0,3),flush=True)
u=-(b-1)/48
T=[[zero]*(N+1) for j in range(N+1)]
Ti=[[zero]*(N+1) for j in range(N+1)]
for j in range(N+1):
    for i in range(j+1):T[j][i]=binom(p+3*i,j-i)*u**(j-i)
    Ti[j][j]=one
    for i in range(j-1,-1,-1):
        Ti[j][i]=-sum(T[j][k]*Ti[k][i] for k in range(i,j))
M=[[zero]*(N+1) for j in range(N+1)]
for j in range(N+1):
    for i in range(j):M[j][i]=red[j][i]
    M[j][j]=-b*(p+3*j+1)*(p+3*j+2)
Mp=[[zero]*(N+1) for j in range(N+1)]
for j in range(N+1):
    for i in range(j+1):
        Mp[j][i]=sum(T[j][k]*M[k][l]*Ti[l][i]
                     for k in range(i,j+1) for l in range(i,k+1))
def lead(x):
    if not x:return {"degree":None,"coefficient":"0"}
    nd=max(a[0] for a in x.numer.keys());dd=max(a[0] for a in x.denom.keys())
    nn=sum(sp.Rational(v.numerator,v.denominator)*sp.Symbol("b")**a[1]*sp.Symbol("K")**a[2]
           for a,v in x.numer.items() if a[0]==nd)
    de=sum(sp.Rational(v.numerator,v.denominator)*sp.Symbol("b")**a[1]*sp.Symbol("K")**a[2]
           for a,v in x.denom.items() if a[0]==dd)
    return {"degree":nd-dd,"coefficient":str(sp.factor(nn/de))}
report={"scope":"exact scalar a=epsilon=0,kappa=1,k^2=K symbolic,alpha=2pi/3; b symbolic",
        "cutoff_gap":3*N,"elapsed":time.monotonic()-t0,"rows":[]}
for j in range(1,N+1):
    item={"gap":3*j,"old":lead(red[j][0]),"new":lead(Mp[j][0]),
          "old_exact":str(red[j][0]),"new_exact":str(Mp[j][0])}
    report["rows"].append(item)
    print({k:v for k,v in item.items() if not k.endswith("_exact")},flush=True)
def high_coefficients(x,minimum=3):
    if not x:return {}
    bs=sp.Symbol("b")
    nd=max(a[0] for a in x.numer.keys());dd=max(a[0] for a in x.denom.keys())
    def collect(poly):
        ans={}
        for a,v in poly.items():
            ans[a[0]]=ans.get(a[0],0)+sp.Rational(v.numerator,v.denominator)*bs**a[1]*sp.Symbol("K")**a[2]
        return ans
    nn,de=collect(x.numer),collect(x.denom)
    ans={}
    for e in range(nd-dd,minimum-1,-1):
        val=nn.get(dd+e,0)-sum(v*de.get(dd+e-j,0) for j,v in ans.items())
        ans[e]=sp.factor(val/de[dd])
    return {str(e):str(v) for e,v in ans.items()}
lam=-b*(p+1)*(p+2)
if N>=3:
    pieces={"raw3_at_lambda":ev(raw[3][0],lam),
            "quotient1_times_R2":ev(Z[3][2],lam)*red[2][0],
            "quotient2_times_R1":ev(Z[3][1],lam)*red[1][0]}
    assert sum(pieces.values())==red[3][0]
    report["cubic_audit"]={name:high_coefficients(v,3) for name,v in pieces.items()}
    print("cubic_audit",report["cubic_audit"],flush=True)
# Independent full canonical-column recurrence, before any polynomial right division.
canon=[zero]*(3*N+1);canon[0]=one
for d in range(1,3*N+1):
    if d%3:
        canon[d]=-sum(ev(W[d][j],lam)*canon[j] for j in range(d))/sine(d)
    else:
        t=d+3
        # degree d+1 may enter t through a PDE step2; it is independent of canon[d].
        hp1=-sum(ev(W[d+1][j],lam)*canon[j] for j in range(d))/sine(d+1)
        known=sum(ev(W[t][j],lam)*canon[j] for j in range(d))
        known+=ev(W[t][d+1],lam)*hp1
        denom=ev(W[t][d],lam)
        assert denom
        canon[d]=-known/denom
cp=[zero]*(3*N+1)
for d in range(3*N+1):
    cp[d]=sum(canon[d-3*j]*binom(p+d-3*j,j)*u**j for j in range(d//3+1))
report["canonical_leading"]={str(d):{"old":lead(canon[d]),"new":lead(cp[d])}
                                for d in range(1,3*N+1)}
print("canonical_leading",report["canonical_leading"],flush=True)
if N>=3:
    recovered=(-b*(p+1)*(p+2)+b*(p+10)*(p+11))*canon[9]
    recovered-=red[3][2]*canon[6]+red[3][1]*canon[3]
    assert recovered==red[3][0],"independent full-column recovery failed"
    report["independent_column_recovery_R3"]=True
out=Path(__file__).with_name("max2_round19_scalar_closure_k2_h%d.json"%N)
out.write_text(json.dumps(report,indent=2)+"\n")
print("output",out,flush=True)
