"""Exact algebra for the actual error-cost proof; not a PDE numerical certificate."""
from fractions import Fraction as Q
from pathlib import Path

def add(z,w): return (z[0]+w[0],z[1]+w[1])
def neg(z): return (-z[0],-z[1])
def scale(z,t): return (z[0]*t,z[1]*t)
def mul(z,w): return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def conj(z): return (z[0],-z[1])
def norm2(z): return z[0]**2+z[1]**2
def div(z,w): return scale(mul(z,conj(w)),1/norm2(w))
def d(l):
    ans=1
    for j in range(1,l+1): ans*=2*j-1
    return ans

lines=["Exact integers/rationals only. Scope: finite algebra, not physical scattering certification."]
for n in range(1,41):
    ha=(Q(n,3),Q(-2*n-1,5))
    hb=(Q(n+2,7),Q(-n-4,11))
    qa,qb=Q(n+1,2),Q(n+3,4)
    u,v=div((-qa,Q(0)),ha),div((qb,Q(0)),hb)
    det=mul(conj(u),v)[1]
    assert det
    C=(Q(n-7,13),Q(2*n-9,17))
    z=mul(C,add(div((ha[0],Q(0)),ha),neg(div((hb[0],Q(0)),hb))))
    xstar=-mul(C,conj(ha))[0]/qa
    ystar=-mul(C,conj(hb))[0]/qb
    assert add(scale(u,xstar),scale(v,ystar))==z
    x,y,eps=Q(n-5,19),Q(3*n+1,23),Q(7,29)
    E=(Q(n+1,31),Q(-n,37))
    # This is the exact phase-normalized nonzero ACTUAL-data Taylor algebra.
    actual=add(add(scale(u,x),scale(v,y)),add(scale(z,-eps),E))
    assert norm2(actual)>0 and norm2(E)>0
    noise=add(actual,neg(E))
    row_noise=(v[1]*noise[0]-v[0]*noise[1])/det
    assert x==eps*xstar+row_noise
    invnorm2=norm2(v)/(det*det)
    assert (x-eps*xstar)**2<=invnorm2*norm2(noise)
lines.append("PASS: 40 nonzero-discrepancy real two-wall identities and inverse-row Cauchy bounds.")

gammas=(Q(7,10),Q(3,4),Q(4,5),Q(9,10),Q(99,100))
for gamma in gammas:
    for tau in (Q(1,100),Q(1,3)):
        s=min((3*gamma-2)/4,tau/8)
        a=1-gamma+s
        assert a>0 and 0<s<min((3*gamma-2)/2,tau/4)
        powers=(gamma-1+a,2*gamma-1-a,gamma-a)
        assert powers==(s,3*gamma-2-s,2*gamma-1-s)
        assert min(powers)>0
        assert 1+2*a+(tau-2*s)==3-2*gamma+tau
    lines.append(f"PASS gamma={gamma}: all normalized remainder powers and final lower-bound exponent.")

K,CG,C0=5,Q(3),Q(2)
for gamma in gammas:
    numerator,denominator=gamma.numerator,gamma.denominator
    for size in (1,2,3,5,8):
        eta=Q(1,10**(denominator*size))
        budget_eta=Q(1,10**(numerator*size))
        T=C0/CG*10**((denominator-numerator)*size)
        N=0
        while K**(N+1)*d(N+1)<=T:
            N+=1
        assert K**N*d(N)<=T<K**(N+1)*d(N+1)
        assert T/(K**(N+1)*(2*N+1))<d(N)<=T/K**N
        assert CG*eta*K**N*d(N)<=C0*budget_eta
        tail=eta*K**N/(d(N)**2)
        upper=eta*K**(3*N+2)*(2*N+1)**2/(T*T)
        assert tail<upper
        eta_power=Q(1,10**((3*denominator-2*numerator)*size))
        assert eta/(T*T)==(CG/C0)**2*eta_power
    lines.append(f"PASS gamma={gamma}: five literal-budget integer cutoffs and complete-tail upper algebra.")

assert 3*Q(2,3)-2==0 # the strict margin fails at the excluded critical endpoint
assert 3-2*Q(3,4)==Q(3,2)
for gamma in gammas:
    t=(1-gamma)/2
    lower_power=3-2*(gamma+t)+t/2
    upper_power=3-2*gamma-t/2
    assert lower_power<upper_power
lines.append("PASS: excluded critical margin, E exponent3/2, and witness cost-log contradiction signs.")
lines.append("ALL EXACT CHECKS PASSED. The complete analytic/PDE argument is in ACTUAL_ERROR_COST_PROOF.md.")
output="\n".join(lines)+"\n"
(Path(__file__).resolve().parent/"ACTUAL_ERROR_COST_EXACT_CHECKS.log").write_text(output,encoding="utf-8",newline="\n")
print(output,end="")
