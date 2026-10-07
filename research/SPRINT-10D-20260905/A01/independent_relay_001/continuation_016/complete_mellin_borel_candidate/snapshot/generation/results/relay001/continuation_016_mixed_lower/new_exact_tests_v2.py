"""Fresh exact tests for the Borel algebra and actual degree-two head response."""
from pathlib import Path
from fractions import Fraction as F
from math import factorial
import json,hashlib,datetime,sys
import certify_blocks as ci
ROOT=Path.cwd(); PID="relay001/continuation_016_mixed_lower"; LOG=ROOT/"logs"/PID
def add(a,b):
    c=dict(a)
    for k,v in b.items():c[k]=c.get(k,F(0))+v
    return {k:v for k,v in c.items() if v}
def scale(a,s):return {k:v*s for k,v in a.items() if v*s}
def shift(a,d):return {k+d:v for k,v in a.items()}
def diff(a):return {k-1:k*v for k,v in a.items() if k*v}
def prod(a,b):
    c={}
    for k,v in a.items():
        for l,w in b.items(): c[k+l]=c.get(k+l,F(0))+v*w
    return {k:v for k,v in c.items() if v}
def borel(a):return {-n-1:factorial(n)*v for n,v in a.items() if v}
cases=[]
for n in range(16):
    p={j:F((j+1)**2+(-1)**j,j+2) for j in range(n+1)}
    L=add(add(prod({0:F(1),2:F(1)},diff(diff(p))),scale(shift(diff(p),1),4)),scale(p,2))
    B=borel(p)
    rhs=add(shift(add(diff(diff(B)),B),2),{1:-p.get(0,0),0:-p.get(1,0)})
    assert borel(L)==rhs
    e={m:F((-1)**m*(m+3),m+1) for m in range(7)}
    applied={}
    for m,v in e.items():
        dm=B
        for _ in range(m):dm=diff(dm)
        applied=add(applied,scale(dm,(-1)**m*v))
    assert borel(prod(e,p))==applied
    # Reflection uses -Bf(-zeta), not +Bf(-zeta).
    reflected={j:(-1)**j*v for j,v in p.items()}
    br={k:-(1 if k%2==0 else -1)*v for k,v in B.items()}
    assert borel(reflected)==br
    cases.append({"degree":n,"B_L_identity":True,"B_product_identity":True,"B_reflection_identity":True})
a,_=ci.root_interval("4.4934094579090641753078809272803220822155838722900408028958239619269503")
b,_=ci.root_interval("7.7252518369377071641950689330629866263781593046107911866493282167296450")
ja,ya,ha=ci.bessel(a,4);jb,yb,hb=ci.bessel(b,4)
Aa,Ab=ja[0],jb[0];alpha=a/b;c=alpha*alpha
q2=hb[2]/ha[2]
sigma_b=ci.I(1)/(b*b*(jb[2]*jb[2]+yb[2]*yb[2]))
C_b=a*a/(ci.I(2)*b*b*(ci.I(1)-c))
K=ci.I(24)*C_b*sigma_b*q2.i/(Ab*b*b)
assert Aa.hi<0<Ab.lo
assert q2.i.lo>0
assert K.lo>0
za=ci.I(3)/(a**3)+ci.I(2)/a
zb=ci.I(3)/(b**3)+ci.I(2)/b
explicit=(Ab/Aa)*(zb-za)/(ci.I(1)+za*za)
assert max(explicit.lo,q2.i.lo)<=min(explicit.hi,q2.i.hi)
assert (za-zb).lo>0
# Actual recurrence excludes the finite perturbation: p2 != 0.
q4=hb[4]/ha[4];d2=q4.conj()-q2.conj()
p2=(q2-q2.conj())*ci.I(F(1,5))/d2
assert p2.r.lo>0 or p2.r.hi<0 or p2.i.lo>0 or p2.i.hi<0
def lower_magnitude(z):
    def bound(i):
        if i.lo<=0<=i.hi:return 0
        return min(abs(i.lo),abs(i.hi))
    return bound(z.r)**2+bound(z.i)**2
assert lower_magnitude(p2)>0
out={"kind":"EXACT_RATIONAL_IDENTITIES_AND_ACTUAL_RADIUS_INTERVAL_HEAD_SENSITIVITY","timestamp_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),"arithmetic_sha256":hashlib.sha256((Path(__file__).parent/"certify_blocks.py").read_bytes()).hexdigest(),"python":sys.version,"scale":str(ci.Q),"cases":cases,"actual_head_response":{"q2":q2.out(),"explicit_Im_q2":explicit.out(),"sigma2_b":sigma_b.out(),"C_b":C_b.out(),"A_b":Ab.out(),"leading_K":K.out(),"p2":p2.out(),"K_definition":"24 C_b sigma_2(b) Im(q_2)/(A_b b^2) > 0","asymptotic_claim":"N! [w^N] d_epsilon Psi^[N,delta](x_2+i epsilon)|_0 = K N^3 b^N (1+O(1/N)), even N. Uniform theorem is separate analytic proof.","scope":"A sensitivity of the actual full operator to a free retained-head parameter, not the value at the actual forced head. The finite perturbation violates the unchanged recurrence at degree 4."},"refined_path_index_sum_checks":[{"ell":l,"depth":l//4,"sum_j":sum(l-2*s-2 for s in range(l//4)),"formula":(l//4)*(l-l//4-1)} for l in (260,261,262,263,1000)]}
assert all(t["sum_j"]==t["formula"] for t in out["refined_path_index_sum_checks"])
dest=LOG/"new_exact_tests.json"
if dest.exists():raise FileExistsError(dest)
dest.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
print(json.dumps(out,indent=2))

