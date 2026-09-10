"""Finite exact diagnostics for the independent AUTHOR audit; no tail certificate."""
from pathlib import Path
from fractions import Fraction as F
from math import factorial,comb
import hashlib,json

D=Path(__file__).resolve().parent
values={}
def add(category,data):
    values.setdefault(category,[]).append(data)
def rf(x,m):
    result=F(1)
    for j in range(m): result*=x+j
    return result
def ycoeff(n,k):
    result=F(1,factorial(k))
    for j in range(1,k+1): result/=F(2*n+1,2)-j
    return result

for n in range(1,21):
    for k in range(0,41):
        lhs=ycoeff(n+1,k)
        rhs=ycoeff(n,k)-(F(4,(2*n+1)*(2*n-1))*ycoeff(n-1,k-1) if k else 0)
        assert lhs==rhs,(n,k,lhs,rhs)
        add("integer_Y_recurrence", [n,k,str(lhs)])
for p in range(1,5):
    for s in range(1,9):
        for n in range(1,21):
            lhs=rf(F(2*n+1,2),s)/rf(F(2*n+3,2),2*s)**p
            rhs=F(2*n+1,2)/(rf(F(2*n+2*s+1,2),s+1)*rf(F(2*n+3,2),2*s)**(p-1))
            assert lhs==rhs,(p,s,n,lhs,rhs)
            add("K11_angular_cancellation",[p,s,n,str(lhs)])

for n in range(0,14):
    for j in range(1,8):
        nodes=[(n+2*h+1)*(n+2*h+2) for h in range(j+1)]
        for t in (F(1,5),F(1,2),F(4,5)):
            dd=F(0)
            for h,node in enumerate(nodes):
                den=1
                for k,other in enumerate(nodes):
                    if k!=h: den*=node-other
                dd+=t**(n+2*h+2)/den
            integral=F(0)
            for h in range(j):
                for k in range(j):
                    integral+=F((-1)**(h+k)*comb(j-1,h)*comb(j-1,k),1)*t**(2*k)*F(2,2*n+5+2*h+2*k)
            beta=F((-1)**j,4**j*factorial(j)*factorial(j-1))*t**(n+2)*(1-t*t)*integral
            assert dd==beta,(n,j,t,dd,beta)
            add("B7_barycentric_vs_full_beta",[n,j,str(t),str(dd)])

for c in (F(1,4),F(1,3),F(9,25)):
    for b in (F(7),F(31,4),F(8)):
        for n in range(1,41):
            exact=-2*(1-c)/(c*b)*F(2*n+1,2*n+3)+F(8*n,b*(2*n+1)*(2*n+3))
            remainder=(-(12+4*c)*n-6)/(c*b*n*(2*n+1)*(2*n+3))
            claimed=-2*(1-c)/(c*b)+2/(c*b*n)+remainder
            assert exact==claimed
            add("B12_exact_first_subleading",[str(c),str(b),n,str(remainder)])

for a,b in ((F(4),F(8)),(F(9,2),F(31,4)),(F(17,4),F(63,8))):
    c=(a/b)**2
    for r in (a,b):
        gamma=b*b/r
        Cr=a*a/(2*b**3*r*(1-c))
        leading_spectral=256*(a/r)**2*Cr/(1-c)*b**(-3)*gamma**(-2)
        claim_spectral=128*a**4/(b**10*r*(1-c)**2)
        assert leading_spectral==claim_spectral
        # Coefficients below are normalized by pi.
        leading_taylor=leading_spectral/F(8)
        tau=b**4/(4*r)
        derivative_core=leading_taylor*tau**2
        claim_derivative=a**4/(b*b*r**3*(1-c)**2)
        assert derivative_core==claim_derivative
        add("B13_scale_constants_without_pi",[str(a),str(b),str(r),str(leading_spectral),str(derivative_core)])

report={
 "status":"EXACT_FINITE_CROSSCHECK_PASS",
 "scope":"Finite rational identities only; the infinite estimates and B17 lower are mathematical arguments, not certified by these tests.",
 "source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 "groups":[],
 "total_cases":sum(map(len,values.values())),
}
for name,rows in values.items():
    raw=json.dumps(rows,separators=(",",":")).encode()
    report["groups"].append({"name":name,"cases":len(rows),"full_exact_values_sha256":hashlib.sha256(raw).hexdigest(),"first":rows[0],"last":rows[-1]})
out=json.dumps(report,indent=2).encode()+b"\n"
(D/"EXACT_OUTPUT.json").write_bytes(out)
print(out.decode(),end="")
print("EXACT_OUTPUT_SHA256="+hashlib.sha256(out).hexdigest())

