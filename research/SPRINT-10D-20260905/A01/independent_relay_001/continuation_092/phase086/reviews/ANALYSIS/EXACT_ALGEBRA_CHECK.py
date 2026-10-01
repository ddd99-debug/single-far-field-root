"""Independent exact checks of frozen algebra, not a scattering certificate.
Run with the existing installed Python; standard library only.
All polynomials use rational coefficients; angular averages are divided by pi.
"""
from fractions import Fraction as F
from math import factorial, comb
from pathlib import Path
import hashlib, json

BASE = Path('staged_continuation/continuation_092')
OUT = BASE / 'reviews/ANALYSIS'

def trim(p):
    p = list(map(F, p))
    while len(p) > 1 and p[-1] == 0: p.pop()
    return p
def add(p, q):
    r = [F(0)] * max(len(p), len(q))
    for i, x in enumerate(p): r[i] += x
    for i, x in enumerate(q): r[i] += x
    return trim(r)
def scale(p, c): return trim([c*x for x in p])
def mul(p, q):
    r = [F(0)] * (len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q): r[i+j] += x*y
    return trim(r)
def power(p, n):
    r = [F(1)]
    for _ in range(n): r = mul(r, p)
    return r
def diff(p): return trim([i*p[i] for i in range(1,len(p))] or [0])
def at(p, u): return sum(x*F(u)**i for i,x in enumerate(p))
def moment(a,b):
    # Integral_0^(2pi) cos^a(phi) sin^b(phi) dphi, divided by pi.
    if a % 2 or b % 2: return F(0)
    m,n = a//2,b//2
    return F(2*factorial(2*m)*factorial(2*n),4**(m+n)*factorial(m)*factorial(n)*factorial(m+n))
def clean(d): return {k:v for k,v in d.items() if v}
def expr_add(*ds):
    r={}
    for d in ds:
        for k,v in d.items(): r[k]=r.get(k,F(0))+v
    return clean(r)
def expr_scale(d,c,n=0): return clean({(tr,m+n):v*c for (tr,m),v in d.items()})
def integral(p, trig):
    # Exact repeated-antiderivative expression: key (trig, n) means trig(2K)/K^n.
    out={}; pj=p
    for j in range(len(p)):
        a,b = [(1,0),(0,1),(-1,0),(0,-1)][(-j-1)%4]
        a*=(-1)**j; b*=(-1)**j
        if trig=='cos': terms=[('cos',a*at(pj,2)),('sin',-b*at(pj,2)),('one',-a*at(pj,0))]
        else: terms=[('sin',a*at(pj,2)),('cos',b*at(pj,2)),('one',-b*at(pj,0))]
        for tr,c in terms: out[(tr,j+1)]=out.get((tr,j+1),F(0))+c
        pj=diff(pj)
    return clean(out)

r2=[0,2,-1]; z=[1,-1]
monomials=0; latitude_tests=0; ibp_tests=0; odd_tests=0
directions=[(F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),(F(5,13),F(-12,13))]
for a in range(9):
  for b in range(9-a):
    for c in range(9-a-b):
      monomials+=1
      if (a+b)%2: W=[F(0)]
      else: W=scale(mul(power(r2,(a+b)//2),power(z,c)),moment(a,b))
      w0=F(1 if a+b==0 else 0); w2=w0*((-1)**c)
      assert at(W,0)==2*w0 and at(W,2)==2*w2
      A=mul([0,1],W)
      wantedA=expr_add({('cos',1):-2*at(W,2),('sin',2):at(diff(A),2)},expr_scale(integral(diff(diff(A)),'sin'),-1,2))
      assert integral(A,'sin')==wantedA
      ibp_tests+=1
      for alpha,beta in directions:
        m=alpha*alpha*moment(a+2,b)+2*alpha*beta*moment(a+1,b+1)+beta*beta*moment(a,b+2)
        if (a+b)%2: M=[F(0)]
        else: M=scale(mul(power(r2,(a+b)//2),power(z,c)),m)
        V=mul(r2,M)
        assert at(diff(V),0)==at(W,0)
        assert at(diff(V),2)==-at(W,2)
        V2=diff(diff(V)); V3=diff(V2)
        wantedV=expr_add({('cos',2):-at(W,2),('one',2):-at(W,0),('sin',3):-at(V2,2)},expr_scale(integral(V3,'sin'),1,3))
        assert integral(V,'cos')==wantedV
        latitude_tests+=1; ibp_tests+=1
        for n in range(9):
          # nth phase-Taylor monomial in (theta.e)^3 exp(-iks theta.e).
          avg=sum(F(comb(3+n,j))*alpha**j*beta**(3+n-j)*moment(a+j,b+3+n-j) for j in range(4+n))
          if avg:
            deg=a+b+3+n
            assert deg%2==0 and deg>=4
            G=scale(mul(power(r2,deg//2),power(z,c)),avg)
            assert at(G,0)==at(G,2)==at(diff(G),0)==at(diff(G),2)==0
          odd_tests+=1

files={
 'statement':BASE/'review_inputs/STATEMENT_V1.md',
 'proof':BASE/'review_inputs/PROOF_V1.md',
 'supplement':BASE/'LEAD_FINITE_STEP_AND_FAMILY_BOUNDARY.md',
 'C090_original_proof':BASE/'input/C090/phase084/SUBMITTED_PROOF_REQ1.md',
}
hashes={k:hashlib.sha256(p.read_bytes()).hexdigest() for k,p in files.items()}
binding=json.loads((BASE/'review_inputs/BINDING_V1.json').read_text(encoding='utf-8-sig'))
assert hashes['statement']==binding['statement']['sha256']
assert hashes['proof']==binding['proof']['sha256']
frozen=files['proof'].read_text(encoding='utf-8-sig')
old=files['C090_original_proof'].read_text(encoding='utf-8-sig')
marker='# Complete standalone analytic proof: uniform critical-norm physical remainder'
assert frozen[frozen.index(marker):].strip()==old.strip()
report={'status':'ALL_EXACT_CHECKS_PASSED','monomials':monomials,'latitude_tests':latitude_tests,'integration_by_parts_tests':ibp_tests,'odd_cancellation_tests':odd_tests,'hashes':hashes,'C090_embedded_text_equals_original_ignoring_terminal_whitespace':True,'scope':'Exact rational polynomial and byte-binding checks only; no numerical scattering, physical realization, or proof-service acceptance.'}
(OUT/'EXACT_ALGEBRA_RESULT.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
