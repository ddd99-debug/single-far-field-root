"""Exact finite diagnostics for the root multiplier candidate; no floats/models.

Construction A: build Legendre polynomials by their three-term recurrence,
rotate and differentiate them, then triangularly diagonalize each monomial.
Construction B: compute distinct-node divided differences by barycentric
Lagrange interpolation. Compare every rational monomial coefficient.
The general infinite assertions are proved separately in NOTE.md.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import random,json,hashlib

MAX=40
def trim(p):
 while len(p)>1 and not p[-1]:p.pop()
 return p
def add(a,b):
 out=[F(0)]*max(len(a),len(b))
 for i,x in enumerate(a):out[i]+=x
 for i,x in enumerate(b):out[i]+=x
 return trim(out)
def scale(a,c):return trim([x*c for x in a])
def deriv(a):return [F(0)] if len(a)==1 else [i*a[i] for i in range(1,len(a))]
P=[[F(1)],[F(0),F(1)]]
for l in range(1,MAX+1):P.append(scale(add(scale([F(0)]+P[l],2*l+1),scale(P[l-1],-l)),F(1,l+1)))
S=[]
for l,p in enumerate(P):
 rotated=[x*((-1)**((l-n)//2)) if x else F(0) for n,x in enumerate(p)]
 assert all(x>=0 for x in rotated);S.append(deriv(rotated))
def L(p):
 dp=deriv(p);d2=deriv(dp)
 return add(add(add(d2,[F(0),F(0)]+d2),scale([F(0)]+dp,4)),scale(p,2))
for l in range(1,MAX+2):assert L(S[l])==scale(S[l],l*(l+1))
def diagonal_basis(n,q):
 residual=[F(0)]*n+[F(1)];out=[F(0)]
 for m in range(n,-1,-2):
  c=residual[m]/S[m+1][m]
  out=add(out,scale(S[m+1],q[m+1]*c))
  residual=add(residual,scale(S[m+1],-c))
  residual+=([F(0)]*(n+1-len(residual)))
 assert not any(residual)
 return trim(out)
def dd(indices,q):
 nodes=[l*(l+1) for l in indices];ans=F(0)
 for h,l in enumerate(indices):
  den=1
  for k,x in enumerate(nodes):
   if k!=h:den*=nodes[h]-x
  ans+=q[l]/den
 return ans
def newton(n,q):
 out=[F(0)]*(n+1)
 for j in range(n//2+1):
  indices=list(range(n+1,n-2*j,-2));out[n-2*j]=F(factorial(n),factorial(n-2*j))*dd(indices,q)
 return trim(out)
rng=random.Random(20260910)
cases={'constant_one':{l:F(1) for l in range(1,MAX+2)},'constant_zero':{l:F(0) for l in range(1,MAX+2)},
 'parity':{l:F((-1)**l) for l in range(1,MAX+2)},
 'within_parity_alternating':{l:F((-1)**((l-1)//2)) for l in range(1,MAX+2)}}
for k in range(5):cases[f'rational_{k}']={l:F(rng.randint(-31,31),rng.randint(1,19)) for l in range(1,MAX+2)}
for spike in (1,2,3,9,17,MAX+1):cases[f'spike_{spike}']={l:F(int(l==spike)) for l in range(1,MAX+2)}
diagonal_tests=0;dd_tests=0;norm_term_tests=0
for name,q in cases.items():
 M=max(abs(z) for z in q.values())
 for n in range(MAX+1):
  actual=diagonal_basis(n,q);pred=newton(n,q);assert actual==pred,(name,n,actual,pred);diagonal_tests+=1
  for j in range(n//2+1):
   d=dd(list(range(n+1,n-2*j,-2)),q);assert abs(d)<=M/F(5**j*factorial(j));dd_tests+=1
   for sigma in (F(1,3),F(1),F(2),F(5),F(23,2)):
    # Output weighted monomial contribution / input monomial norm.
    ratio=abs(d)*sigma**(2*j)
    assert ratio<=M*sigma**(2*j)/F(5**j*factorial(j));norm_term_tests+=1
def doublefac(n):
 v=1
 for k in range(n,0,-2):v*=k
 return v
legendre_terms=0;norm_checks=0
for l in range(1,MAX+2):
 for sigma in (F(1,3),F(1),F(2),F(5),F(23,2)):
  leading=F(doublefac(2*l-1))/sigma**(l-1)
  normalized_norm=sum(abs(c)*factorial(n)/sigma**n for n,c in enumerate(S[l]))/leading
  exact_sum=F(0);majorant_sum=F(0)
  for s in range((l-1)//2+1):
   n=l-2*s-1
   ratio=abs(S[l][n])*factorial(n)/sigma**n/leading
   closed=sigma**(2*s)*F(factorial(l)*factorial(2*l-2*s),factorial(s)*factorial(l-s)*factorial(2*l))
   prod=sigma**(2*s)/factorial(s)
   for v in range(s):prod/=2*(2*l-2*v-1)
   assert ratio==closed==prod
   majorant=sigma**(2*s)/F(2**s*factorial(s));assert ratio<=majorant
   exact_sum+=ratio;majorant_sum+=majorant;legendre_terms+=1
  assert normalized_norm==exact_sum<=majorant_sum;norm_checks+=1
 assert doublefac(2*l-1)<=2**l*factorial(l)
q={l:F(1) for l in range(1,MAX+2)};q[1]=F(-1)
assert dd([3,1],q)==F(1,5) and newton(2,q)==[F(2,5),F(0),F(1)]
root=Path(__file__).resolve().parent;C=root.parent;B=C.parent
paths={'candidate':C/'ROOT_MULTIPLIER_CONTINUITY_CANDIDATE.md','original_problem':C/'inputs/ORIGINAL_PROBLEM.md',
 'completed_actual_source_conventions':C/'native_actual_source/research/PROOF.md'}
sources={k:{'path':str(p),'length':len(p.read_bytes()),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for k,p in paths.items()}
assert sources['candidate']['sha256']=='a3a480d5ffa9fd82f09a7bc24f6b5f5bdb109d19165a0a6586dd848ddbebb94c'
result={'status':'EXACT_FINITE_DIAGNOSTIC_ALL_ASSERTIONS_PASSED_NOT_NATIVE_VERIFICATION','max_monomial_degree':MAX,'basis_eigenvector_identities':MAX+1,
 'multiplier_cases':len(cases),'diagonalization_vs_newton_comparisons':diagonal_tests,'exact_divided_difference_bounds':dd_tests,
 'exact_operator_norm_term_bounds':norm_term_tests,'exact_Legendre_term_ratios':legendre_terms,'exact_Legendre_norm_checks':norm_checks,
 'rational_sigma_values':['1/3','1','2','5','23/2'],'sharp_j1_example':{'q1':'-1','q3':'1','divided_difference':'1/5','T_w2_coefficients':['2/5','0','1']},
 'sample_rational_case_values':{str(l):str(cases['rational_0'][l]) for l in range(1,10)},
 'sample_exact_T_w8_coefficients':[str(v) for v in newton(8,cases['rational_0'])],
 'source_bindings':sources,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'limitations':'Finite rational tests are diagnostics. The complete independent proof is in NOTE.md. No native verifier, Lean, sharp type contraction, nonlinear lower bound, QTAIL or original-obstacle conclusion is claimed.'}
print(json.dumps(result,indent=2))
