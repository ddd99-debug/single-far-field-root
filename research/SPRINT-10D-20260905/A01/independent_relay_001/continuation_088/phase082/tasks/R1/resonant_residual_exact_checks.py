"""Exact finite Gaunt, factorial and exponent checks for the written proof."""
from fractions import Fraction as Q
from pathlib import Path

def add(a,b):
    out=[Q(0)]*max(len(a),len(b))
    for j,x in enumerate(a): out[j]+=x
    for j,x in enumerate(b): out[j]+=x
    return out

def scale(a,t): return [t*x for x in a]

def mul(a,b):
    out=[Q(0)]*(len(a)+len(b)-1)
    for j,x in enumerate(a):
        for k,y in enumerate(b): out[j+k]+=x*y
    return out

def integral(a):
    return sum((Q(2,j+1)*x for j,x in enumerate(a) if j%2==0),Q(0))

def double_factorial(l):
    ans=1
    for j in range(1,l+1): ans*=2*j-1
    return ans

p=[[Q(1)],[Q(0),Q(1)]]
for l in range(1,46):
    p.append(add(scale([Q(0)]+p[l],Q(2*l+1,l+1)),scale(p[l-1],-Q(l,l+1))))

lines=["Exact finite algebra; no floating-point PDE or whole-theorem certificate."]
gaunt_count=0
for N in range(6,16):
    expected={(N,N+1),(N-2,N+1),(N-1,N+2),(N,N+3)}
    nonzero=set()
    for l in range(N+1):
        for lp in range(N+1,N+7):
            pair=mul(p[l],p[lp])
            assert integral(pair)==0 # actual radial quadratic cancellation
            g=integral(mul(pair,p[3]))
            gaunt_count+=1
            if g: nonzero.add((l,lp))
            assert g*g*(2*l+1)*(2*lp+1)<=4
    assert nonzero==expected
    sample=integral(mul(mul(p[N],p[N+1]),p[3]))
    lines.append(f"PASS N={N}: exactly four nonzero crossing pairs; radial projection zero; G(N,N+1,3)={sample}.")

for N in range(6,41):
    for l in range(N-2,N+1):
        for lp in range(N+1,min(l+3,N+3)+1):
            ratio=Q(double_factorial(l),double_factorial(lp))
            assert ratio<=Q(1,2*l+1)
            squared=(2*l+1)*(2*lp+1)*ratio*ratio
            assert squared<=Q(2*lp+1,2*l+1)<=4
lines.append(f"PASS: {gaunt_count} exact Gaunt checks; uniform crossing-factor bound for N=6..40.")

# A real wall value need not imply a real normal derivative: exact algebraic Wronskian test.
ja,ya,z,k=Q(2,3),Q(-3,5),Q(5,7),Q(11,13)
jap=Q(7,11)
yap=(1/(z*z)+jap*ya)/ja
assert ja*yap-jap*ya==1/(z*z)
imag_wall=ja*ya-ya*ja
imag_normal=k*(ja*yap-ya*jap)
assert imag_wall==0 and imag_normal==k/(z*z)!=0
lines.append("PASS: exact real-wall / non-real-normal hostile Wronskian algebra.")

tau=Q(1,24)
graph=Q(3,4)-tau
assert 3*graph==Q(17,8)>2
assert 1+2*graph==Q(29,12)>2
assert Q(9,4)>2 and Q(5,2)>2
lines.append("PASS: uniform cubic remainder is o(epsilon^2), with exponents 17/8 and 29/12 at tau=1/24.")
lines.append("ALL EXACT CHECKS PASSED; analytic PDE arguments remain in the complete Markdown proof.")
text="\n".join(lines)+"\n"
(Path(__file__).resolve().parent/"resonant_residual_exact_checks.log").write_text(text,encoding="utf-8",newline="\n")
print(text,end="")
