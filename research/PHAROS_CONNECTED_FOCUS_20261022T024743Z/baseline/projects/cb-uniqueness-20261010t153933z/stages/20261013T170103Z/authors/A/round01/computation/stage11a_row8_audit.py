"""Exact finite local algebra audit, not a physical geometry or root search.

The written all-n proof is in authors/A/round01/DERIVATION.md.
This independent complex-monomial implementation checks the n=2,4
third-row signs and both full constant responses. All s primitives and
their subsequent derivatives are retained. Data are local polynomial
jets, not asserted periodic or physically realized.
"""
import json
from functools import lru_cache
from pathlib import Path
import sympy as S

s = S.Symbol("s", real=True)
ii = S.I
def p(x):
    if isinstance(x, S.Poly):
        return x
    return S.Poly(x, s, domain=S.QQ_I)
zero, one = p(0), p(1)

def clean(A):
    return {ab: p(v) for ab, v in A.items() if not p(v).is_zero}
def plus(*As):
    R = {}
    for A in As:
        for ab, v in A.items():
            R[ab] = R.get(ab, zero) + v
    return clean(R)
def times_scalar(A, v):
    v = p(v)
    return clean({ab: u*v for ab, u in A.items()})
def mul(A, B):
    R = {}
    for (a,b), u in A.items():
        for (c,d), v in B.items():
            ab = (a+c,b+d)
            R[ab] = R.get(ab,zero)+u*v
    return clean(R)
def power(A, a):
    R = {(0,0):one}
    for _ in range(a):
        R = mul(R,A)
    return R
def deriv(A):
    return clean({(a,b): v.diff()-ii*(a-b)*v for (a,b),v in A.items()})
def lap(A):
    return clean({(a-1,b-1):4*a*b*v for (a,b),v in A.items() if a and b})
def inv(A):
    return clean({(a+1,b+1):v.mul_ground(S.Rational(1,4*(a+1)*(b+1)))
                  for (a,b),v in A.items()})
def C(d):
    return {(d,0):p(S.Rational(1,2)),(0,d):p(S.Rational(1,2))}
def H(d):
    return {(d,0):p(-ii/2),(0,d):p(ii/2)}
def ray(A,i):
    return sum((v.mul_ground(1 if i==1 else ii**(a-b))
                for (a,b),v in A.items()),zero)

rho={(1,0):p((1-2*ii)/2),(0,1):p((1+2*ii)/2)}
beta=deriv(rho)
dbeta=deriv(beta)
Kc=S.Integer(5)
k2=S.Integer(3)

@lru_cache(None)
def coeff(a):
    ans=[]
    ans.append(((a+1),power(rho,a),2))
    ans.append(((a+1)*Kc/4,power(rho,a),0))
    if a:
        ans.append((a*(a+1),mul(power(rho,a-1),beta),1))
        ans.append((S.Rational(a*(a+1),4),mul(power(rho,a-1),dbeta),0))
    if a>=2:
        ans.append((S.Rational(5*a*(a-1)*(a+1),24),
                    mul(power(rho,a-2),mul(beta,beta)),0))
    if a==0:
        ans.append((k2,{(0,0):one},0))
    return ans
def Q(a,A):
    D=[A,deriv(A)]
    D.append(deriv(D[1]))
    return plus(*(times_scalar(mul(B,D[j]),c) for c,B,j in coeff(a)))

walls={
 1:{2:s,3:1+s,4:1-s,5:s*s,6:1+s,7:s,8:2*s,9:1+s*s},
 2:{2:1+s,3:-1-s,4:2*s,5:1+s,6:2-s,7:1+2*s,8:1-s,9:2+s}
}
@lru_cache(None)
def composition(i,m,h):
    if h==0:
        return one if m==0 else zero
    if m<h:
        return zero
    return sum((p(walls[i].get(v+1,0))*composition(i,m-v,h-1)
                for v in range(1,m-h+2)),zero)
@lru_cache(None)
def monomial_shift(a,b,i,m):
    ans=zero
    for h in range(1,m+1):
        vmin=max(0,h-b)
        vmax=min(a,h)
        factor=sum((S.binomial(a,v)*S.binomial(b,h-v)*ii**v*(-ii)**(h-v)
                    for v in range(vmin,vmax+1)),S.Integer(0))
        if i==2:
            factor*=ii**(a-b)
        if factor:
            ans+=composition(i,m,h).mul_ground(factor)
    return ans
def wall_shift(W,r,i):
    ans=zero
    for d,A in W.items():
        if d>=r:
            continue
        for (a,b),v in A.items():
            ans+=v*monomial_shift(a,b,i,r-d)
    return ans
def source(W,d,n):
    return plus(*(times_scalar(Q(a,W.get(d-2-a,{})),-1)
                  for a in range(max(0,d-1-n))))
def build(n,last,amplitudes):
    W={n:H(n)}
    for d in range(n+1,last+1):
        F=source(W,d,n)
        P=inv(F)
        A=-wall_shift(W,d,1)-ray(P,1)
        P=plus(P,times_scalar(C(d),A))
        if d%2:
            # H_d(v2)=sin(d*pi/2), real and equal to i^(d-1).
            B=(-wall_shift(W,d,2)-ray(P,2)).mul_ground(ii**(1-d))
        else:
            B=amplitudes.get(d,zero)
        W[d]=plus(P,times_scalar(H(d),B))
    return W
def raw(W,r,n):
    P=inv(source(W,r,n))
    sigma=(-1)**(r//2)
    return (ray(P,1)-sigma*ray(P,2)+wall_shift(W,r,1)
            -sigma*wall_shift(W,r,2)).mul_ground(r)
def primitive(R,d):
    # c_(d,1)=d(d+2)/(d+1), tau=h_d=1 for these local data.
    z=R.mul_ground(-S.Rational(d+1,d*(d+2))).integrate()
    return z-p(z.eval(0))
def chain(n,C0=0,C4=0):
    W=build(n,n+3,{})
    R1=raw(W,n+4,n)
    z=primitive(R1,n+2)+p(C0)
    W=build(n,n+5,{n+2:z})
    R2=raw(W,n+6,n)
    y=primitive(R2,n+4)+p(C4)
    W=build(n,n+7,{n+2:z,n+4:y})
    R3=raw(W,n+8,n)
    return {"W":W,"R1":R1,"R2":R2,"R3":R3,"z":z,"y":y}
def all_lower_checks(n,result):
    W=result["W"]
    out={}
    for d in range(n+1,n+8):
        out["pde_"+str(d)]=not plus(lap(W[d]),times_scalar(source(W,d,n),-1))
        for i in (1,2):
            out["wall_"+str(i)+"_"+str(d)]=(ray(W[d],i)+wall_shift(W,d,i)).is_zero
    return out
def explicit_E3(W,n):
    F=source(W,n+8,n)
    # Read cosine coefficients at |m|, adding coincident signed modes.
    # For n=2 some tags coincide: evaluate projection per monomial instead.
    bulk=zero
    r=n+8
    for (a,b),v in F.items():
        m=a-b
        if (r-m)%4==2:
            bulk+=v.mul_ground(S.Rational(2,r*r-m*m))
    return wall_shift(W,r,1)-(-1)**(n//2)*wall_shift(W,r,2)+bulk

report={"scope":"Exact local polynomial audit; no periodic geometry, P-root or physical claim.",
        "data":{str(i):{str(r):str(v) for r,v in wall.items()}
                for i,wall in walls.items()},
        "frame":{"x":1,"y":2,"tau":1,"k_squared":3,"delta":0},
        "cases":{}}
for n in (2,4):
    base=chain(n)
    changeC=chain(n,1,0)
    changeC4=chain(n,0,1)
    shifted2=chain(n+2)
    shifted4=chain(n+4)
    checks=all_lower_checks(n,base)
    checks["delta_C_y_equals_shifted_z"]=(changeC["y"]-base["y"]-shifted2["z"]).is_zero
    checks["delta_C_raw_equals_shifted_second"]=(changeC["R3"]-base["R3"]-shifted2["R2"]).is_zero
    checks["delta_C4_raw_equals_shifted_first"]=(changeC4["R3"]-base["R3"]-shifted4["R1"]).is_zero
    checks["explicit_projection"]=(base["R3"]-explicit_E3(base["W"],n).mul_ground(n+8)).is_zero
    for wall_id,order,expected in (
            (1,8,6*n*(n+8)*(1+s)),
            (2,8,6*n*(n+8)*s),
            (1,9,n*(n+8)),
            (2,9,-n*(n+8))):
        old=walls[wall_id][order]
        walls[wall_id][order]=old+1
        composition.cache_clear()
        monomial_shift.cache_clear()
        changed=chain(n)
        checks["wall_"+str(wall_id)+"_jet_"+str(order)+"_response"]=(
            changed["R3"]-base["R3"]-p(expected)).is_zero
        walls[wall_id][order]=old
        composition.cache_clear()
        monomial_shift.cache_clear()
    report["cases"][str(n)]={"checks":checks,
        "all_pass":all(checks.values()),
        "z":str(base["z"].as_expr()),
        "y":str(base["y"].as_expr()),
        "raw_third":str(base["R3"].as_expr())}
    print(json.dumps({"n":n,"all_pass":all(checks.values()),"checks":checks}),flush=True)

out=Path(__file__).with_name("stage11a_row8_audit_output.json")
out.write_text(json.dumps(report,indent=2)+"\n")
print("output="+str(out),flush=True)
if not all(x["all_pass"] for x in report["cases"].values()):
    raise SystemExit(1)
