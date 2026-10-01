"""Exact Q(i) tests of both endpoint contributions in frozen C092 V2.
No scattering solve, sampled quadrature, or floating arithmetic is used.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json

class QI:
    def __init__(self,r=0,i=0):
        if isinstance(r,QI): self.r,self.i=r.r,r.i
        else: self.r,self.i=F(r),F(i)
    def __add__(self,o):
        o=QI(o); return QI(self.r+o.r,self.i+o.i)
    __radd__=__add__
    def __neg__(self): return QI(-self.r,-self.i)
    def __sub__(self,o): return self+-QI(o)
    def __mul__(self,o):
        o=QI(o); return QI(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
    __rmul__=__mul__
    def __eq__(self,o):
        o=QI(o); return self.r==o.r and self.i==o.i
    def __bool__(self): return bool(self.r or self.i)

I=QI(0,1)
def trim(p):
    p=list(map(QI,p))
    while len(p)>1 and not p[-1]: p.pop()
    return p
def padd(p,q):
    r=[QI()] * max(len(p),len(q))
    for j,a in enumerate(p): r[j]=r[j]+a
    for j,a in enumerate(q): r[j]=r[j]+a
    return trim(r)
def pmul(p,q):
    r=[QI()]*(len(p)+len(q)-1)
    for j,a in enumerate(p):
        for l,b in enumerate(q): r[j+l]=r[j+l]+a*b
    return trim(r)
def pscale(p,c): return trim([c*a for a in p])
def pdiff(p): return trim([j*p[j] for j in range(1,len(p))] or [0])
def val(p,x): return sum((a*(F(x)**j) for j,a in enumerate(p)),QI())
def clean(d): return {k:v for k,v in d.items() if v}
def add(*ds):
    r={}
    for d in ds:
        for k,v in d.items(): r[k]=r.get(k,QI())+v
    return clean(r)
def shift(d,c,n=0): return clean({(end,p+n):v*c for (end,p),v in d.items()})
def edge(p,n=0): return clean({('z',n):val(p,2),('one',n):-val(p,0)})
def integral(p):
    # Integral P(u) exp(-iKu) du. Keys encode z=exp(-2iK) or 1, times K^-n.
    d={}; pj=p; fac=I
    for j in range(len(p)):
        d=add(d,shift(edge(pj,j+1),fac)); pj=pdiff(pj); fac=fac*(-I)
    return d

coeffs=[QI(1),QI(0,1),QI(2,3),QI(F(-3,7),F(5,11)),QI(F(13,17),F(-7,19))]
r2=[QI(0),QI(2),QI(-1)]
count=0
for m in range(9):
  for n in range(7):
    for c in coeffs:
      W=[QI()]*m+[c]
      Q=[QI()]*n+[QI(c.i,c.r)]
      M=padd(pscale(W,F(1,2)),pmul(r2,Q))
      V=pmul(r2,M); A=pmul([QI(),QI(1)],W)
      W0,W2=val(W,0),val(W,2)
      assert val(pdiff(V),0)==W0 and val(pdiff(V),2)==-W2
      Ap=pdiff(A); App=pdiff(Ap)
      r1=shift(add(edge(Ap),shift(integral(App),-1)),I,2)
      Ed=shift(integral(A),I)
      assert Ed==add({('z',1):-2*W2},r1)
      Vpp=pdiff(pdiff(V)); Vppp=pdiff(Vpp)
      r2expr=shift(add(edge(Vpp),shift(integral(Vppp),-1)),-I,3)
      Eee=integral(V)
      assert Eee==add({('z',2):-W2,('one',2):-W0},r2expr)
      lhs=add(Eee,shift(Ed,F(-1,2),1),{('one',2):W0})
      rhs=add(r2expr,shift(r1,F(-1,2),1))
      assert lhs==rhs
      count+=1

# For purely imaginary constant W, both lower-endpoint terms have nonzero real parts.
W=[I]; A=[QI(),I]; V=pscale(r2,F(1,2)); V=pscale(V,I)
lower_r1=(-I)*val(pdiff(A),0)
lower_r2=I*val(pdiff(pdiff(V)),0)
assert lower_r1.r==1 and lower_r2.r==1

b=Path('staged_continuation/continuation_092'); out=b/'reviews/ANALYSIS'
binding=json.loads((b/'review_inputs/BINDING_V2.json').read_text(encoding='utf-8'))
hashes={name:hashlib.sha256((b/'review_inputs'/file).read_bytes()).hexdigest() for name,file in [('statement','STATEMENT_V2.md'),('proof','PROOF_V2.md')]}
assert hashes['statement']==binding['statement']['sha256']
assert hashes['proof']==binding['proof']['sha256']
marker=b'# Complete standalone analytic proof: uniform critical-norm physical remainder'
p1=(b/'review_inputs/PROOF_V1.md').read_bytes(); p2=(b/'review_inputs/PROOF_V2.md').read_bytes(); old=(b/'input/C090/phase084/SUBMITTED_PROOF_REQ1.md').read_bytes()
assert p1[p1.index(marker):]==p2[p2.index(marker):]==old
result={'status':'ALL_EXACT_COMPLEX_CHECKS_PASSED','complex_polynomial_cases':count,'identities_per_case':3,'lower_endpoint_terms_independently_necessary':True,'hashes':hashes,'C090_suffix_byte_identical_to_V1_and_original':True,'scope':'Exact Gaussian-rational algebra and frozen-byte checks only; not a physical realization or verifier acceptance.'}
(out/'EXACT_COMPLEX_V2_RESULT.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
