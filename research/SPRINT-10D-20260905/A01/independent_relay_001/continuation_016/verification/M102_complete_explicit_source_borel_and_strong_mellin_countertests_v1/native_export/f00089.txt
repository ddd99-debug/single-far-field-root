"""Exact finite diagnostics; not a proof of entire/all-cutoff closure."""
from fractions import Fraction as F
from math import factorial, comb
from pathlib import Path
import hashlib, json

HERE = Path(__file__).resolve().parent
J = 24
EXTRA = 16

def trim(p):
    p = list(map(F, p))
    while len(p)>1 and not p[-1]:
        p.pop()
    return p

def pa(a,b):
    p=[F(0)]*max(len(a),len(b))
    for i,x in enumerate(a): p[i]+=x
    for i,x in enumerate(b): p[i]+=x
    return trim(p)

def ps(a,c): return trim([F(c)*x for x in a])

def pm(a,b):
    p=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): p[i+j]+=x*y
    return trim(p)

def pp(a,k):
    p=[F(1)]
    for _ in range(k): p=pm(p,a)
    return p

def shiftpoly(p,j):
    q=[F(0)]
    for i,x in enumerate(p):
        q=pa(q,ps(pp([F(j),F(1)],i),x))
    return trim(q)

class Rat:
    def __init__(self,p,q=(1,)):
        self.p=trim(p); self.q=trim(q)
        assert self.q != [F(0)]
    def __add__(self,b):
        return Rat(pa(pm(self.p,b.q),pm(b.p,self.q)),pm(self.q,b.q))
    def __mul__(self,b):
        return Rat(pm(self.p,b.p),pm(self.q,b.q))
    def scale(self,c): return Rat(ps(self.p,c),self.q)
    def inv(self):
        assert self.p != [F(0)]
        return Rat(self.q,self.p)
    def shift(self,j): return Rat(shiftpoly(self.p,j),shiftpoly(self.q,j))
    def laurent(self,high):
        if self.p == [F(0)]: return {}
        offset=len(self.q)-len(self.p)
        num=self.p[::-1]; den=self.q[::-1]
        values=[]
        for k in range(max(0,high-offset+1)):
            v=num[k] if k<len(num) else F(0)
            for i in range(1,min(k,len(den)-1)+1):
                v-=den[i]*values[k-i]
            values.append(v/den[0])
        return {offset+i:x for i,x in enumerate(values)}

def exact_input(poly,terms):
    poly=trim(poly)
    r=Rat(poly); jets=[F(0)]*(J+EXTRA+1)
    for lam,coeff in terms:
        lam=F(lam)
        for k,a in enumerate(map(F,coeff)):
            r=r+Rat([a*factorial(k)],pp([-lam,F(1)],k+1))
            for h in range(k,len(jets)):
                jets[h]+=a*factorial(k)*comb(h,k)*lam**(h-k)
    return poly,jets,r

def boundary(p,k):
    q=[F(0)]*max(1,len(p)-1)
    for h in range(1,len(p)):
        for j in range(h): q[h-1-j]+=p[h]*k[j]
    return trim(q)

def derivpoly(p,k,length=J+1):
    return [sum((a*k[j+i] for i,a in enumerate(p)),F(0))
            for j in range(length)]

def poly_times(a,p,k):
    return pa(pm(a,p),boundary(a,k)),derivpoly(a,k)

def pair_product(p,k,q,h):
    pol=pa(pa(pm(p,q),boundary(p,h)),boundary(q,k))
    kh=derivpoly(p,h); hk=derivpoly(q,k)
    ker=[kh[r]+hk[r]+sum((k[i]*h[r-1-i] for i in range(r)),F(0))
         for r in range(J+1)]
    return pol,ker

def pair_shift(p,k,j):
    return shiftpoly(p,j),[
        sum((F(comb(r,i))*(-F(j))**(r-i)*k[i] for i in range(r+1)),F(0))
        for r in range(J+1)]

def pair_divpow(p,k,m):
    pol=trim(p[m:] or [F(0)])
    ker=[(k[r-m] if r>=m else F(0)) for r in range(J+1)]
    for i,a in enumerate(p[:m]):
        ker[m-i-1]+=a
    return pol,ker

def constant_inverse(c,k,length=J+1):
    out=[]
    for r in range(length):
        conv=sum((k[i]*out[r-1-i] for i in range(r)),F(0))
        out.append(-k[r]/c**2-conv/c)
    return [1/c],out

def textq(v): return str(v)
checks=[]
def check(label,poly,jets,rational):
    actual=rational.laurent(J+1)
    expected={-i:a for i,a in enumerate(poly)}
    expected.update({i+1:a for i,a in enumerate(jets[:J+1])})
    low=min(min(actual,default=0),min(expected,default=0))
    comparison=[]
    for power in range(low,J+2):
        a=actual.get(power,F(0)); b=expected.get(power,F(0))
        assert a==b,(label,power,a,b)
        comparison.append([power,str(a)])
    raw=json.dumps(comparison,separators=(",",":")).encode()
    checks.append(dict(label=label,exact_coefficients_checked=len(comparison),
                       first_power=low,last_power=J+1,
                       full_comparison_sha256=hashlib.sha256(raw).hexdigest(),
                       first_six=comparison[:6]))

inputs=[
    ("constant_kernel", [0], [(0,[1])]),
    ("constant_plus_exp_poly",[1],[(1,[-1,2])]),
    ("linear_two_rates",[-2,1],[(-2,[3,1]),("1/3",[2,0,-1])]),
    ("cubic_polynomial",[2,-1,0,3],[(0,[2,3]),(-1,[1])]),
    ("first_jet_h2",[0],[(0,[0,0,3])]),
    ("pure_constant",["3/2"],[]),
]
models=[(name,*exact_input(p,t)) for name,p,t in inputs]

for name,p,k,r in models:
    check("input/"+name,p,k,r)
    for A in ([1],[0,1],[0,0,1],[2,-3,0,1],[1,0,0,0,0,2]):
        po,ko=poly_times(list(map(F,A)),p,k)
        check("polynomial/"+name+"/"+str(A),po,ko,Rat(A)*r)
    for shift in (-4,-1,0,1,5):
        po,ko=pair_shift(p,k,shift)
        check("shift/"+name+"/"+str(shift),po,ko,r.shift(shift))
    for m in (1,2,5,9):
        po,ko=pair_divpow(p,k,m)
        check("inverse_n_power/"+name+"/"+str(m),po,ko,r*Rat([1],[0]*m+[1]))

for i,(name,p,k,r) in enumerate(models):
    for name2,q,h,s in models[i:]:
        po,ko=pair_product(p,k,q,h)
        check("product/"+name+"/"+name2,po,ko,r*s)

for name,p,k,r in models:
    # Independent exact rational inversion compared with the normalized
    # Volterra construction, including both signs of Laurent normalization.
    if p != [F(0)]:
        d=len(p)-1
        if d:
            pn,kn=pair_divpow(p,k,d)
            # Extend needed jets: same explicit formula to J+d.
            kn=[k[h-d] if h>=d else F(0) for h in range(J+d+1)]
            for i,a in enumerate(p[:d]): kn[d-i-1]+=a
        else:
            pn,kn=p,k
        pi,ki=constant_inverse(pn[0],kn,J+1)
        if d: po,ko=pair_divpow(pi,ki,d)
        else: po,ko=pi,ki
    else:
        h=next(j for j,x in enumerate(k) if x)
        m=h+1
        # Normalize by n^m: only the first nonzero jet contributes a constant.
        kn=k[m:]
        pi,ki=constant_inverse(k[h],kn,J+m+1)
        A=[F(0)]*m+[F(1)]
        po,ko=poly_times(A,pi,ki)
    check("normalized_reciprocal/"+name,po,ko,r.inv())

# Nontrivial finite-head zero and complete explicit resolvent:
p,k,r=exact_input([1],[(0,[-1])])
po,ko=constant_inverse(F(1),k)
assert po==[F(1)] and all(x==1 for x in ko)
check("finite_zero_n1_reciprocal",po,ko,r.inv())

# Constant c,k gives L=-(k/c^2) exp(-(k/c)t).
for c in (F(-2),F(1,2),F(3)):
    for value in (F(-3,2),F(0),F(2)):
        jets=[value]+[F(0)]*(J+1)
        po,ko=constant_inverse(c,jets)
        explicit=[-value/c**2*(-value/c)**j for j in range(J+1)]
        assert ko==explicit
        rr=Rat([c,]) + Rat([value],[0,1])
        check("constant_resolvent/"+str(c)+"/"+str(value),po,ko,rr.inv())

result={
    "status":"EXACT_FINITE_DIAGNOSTICS_PASS",
    "scope":"Exact rational identities and 25 kernel jets; not an infinite-kernel or all-cutoff certificate.",
    "jet_max":J,
    "cases":len(checks),
    "exact_coefficients_checked":sum(c["exact_coefficients_checked"] for c in checks),
    "source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "checks":checks,
}
raw=json.dumps(result,ensure_ascii=False,indent=2).encode()+b"\n"
(HERE/"EXACT_OUTPUT.json").write_bytes(raw)
print(json.dumps({k:v for k,v in result.items() if k!="checks"},indent=2))
print("EXACT_OUTPUT_SHA256="+hashlib.sha256(raw).hexdigest())

