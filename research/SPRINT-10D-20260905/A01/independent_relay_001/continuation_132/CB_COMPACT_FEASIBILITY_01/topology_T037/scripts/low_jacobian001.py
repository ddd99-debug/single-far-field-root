# Exact algebra diagnostic: complete low-output shape derivative at a=n*pi.
# No scattering solver/truncation, floats, external packages or numerical sampling.
from fractions import Fraction as F
from math import factorial
from itertools import permutations
from pathlib import Path
import json, hashlib
OUT=Path(__file__).resolve().parents[1]
def trim(a):
 a=list(a)
 while len(a)>1 and not a[-1]:a.pop()
 return a
def add(a,b):
 r=[F(0)]*max(len(a),len(b))
 for i,c in enumerate(a):r[i]+=c
 for i,c in enumerate(b):r[i]+=c
 return trim(r)
def sc(a,c):return trim([x*c for x in a])
def mul(a,b):
 r=[F(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):r[i+j]+=x*y
 return trim(r)
one=[F(1)];zero=[F(0)]
def cmul(a,b):return (add(mul(a[0],b[0]),sc(mul(a[1],b[1]),-1)),add(mul(a[0],b[1]),mul(a[1],b[0])))
def cadd(a,b):return(add(a[0],b[0]),add(a[1],b[1]))
def cscale(a,c):return(sc(a[0],c),sc(a[1],c))
def cp(a,p):return(mul(a[0],p),mul(a[1],p))
def conj(a):return(a[0],sc(a[1],-1))
def hankel(l):
 re=[F(0)]*(l+1);im=[F(0)]*(l+1)
 for s in range(l+1):
  c=F(factorial(l+s),factorial(s)*factorial(l-s)*2**s)
  if s%2==0:re[s]=c*((-1)**(s//2))
  else:im[s]=c*((-1)**((s-1)//2))
 return(trim(re),trim(im))
H=[hankel(l) for l in range(5)]
D=[add(mul(z[0],z[0]),mul(z[1],z[1])) for z in H]
columns=[];E=[]
for j in range(4):
 jm=max(0,j-1);jp=j+1
 ej=mul(mul(D[j],D[1]),mul(D[jm],D[jp]));E.append(ej)
 c0=cp(cscale(conj(H[j]),(-1)**j),mul(D[1],mul(D[jm],D[jp])))
 z=cadd(cp(cscale(conj(H[jp]),j+1),D[jm]),cp(cscale(conj(H[jm]),j),D[jp]))
 c1=cp(cscale(cmul(conj(H[1]),z),F((-1)**j,2*j+1)),D[j])
 columns.append([c0[0],c0[1],c1[0],c1[1]])
det=zero
for perm in permutations(range(4)):
 inv=sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))
 p=one
 for row,col in enumerate(perm):p=mul(p,columns[col][row])
 det=add(det,sc(p,(-1)**inv))
den=one
for e in E:den=mul(den,e)
nz=[(i,str(c)) for i,c in enumerate(det) if c]
result=dict(question="Exact determinant of normalized real 4x4 derivative rows(Re C0,Im C0,Re C1,Im C1), controls physical P0..P3 on inner sphere at x=n*pi; C0=-dotF0/(4pi), C1=dotF1/(12pi)",variable="t=1/x",numerator_coefficients=[str(c) for c in det],denominator_coefficients=[str(c) for c in den],nonzero_terms=nz,leading=nz[0] if nz else None,normalization="Actual determinant =2304*pi^4 *this normalized determinant",tail="EXACT rational expression; no omitted polynomial terms. Denominator is product of squared moduli of Hankel polynomials, nonzero for positive real x.",physical_claim="Rank diagnostic only; no nonlinear inverse radius or new state is certified.",source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
p=OUT/"calculations/LOW_JACOBIAN_001.json";p.parent.mkdir(parents=True,exist_ok=True)
if p.exists():raise RuntimeError("append-only conflict")
p.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps(dict(leading=result["leading"],numerator_terms=nz,numerator_degree=len(det)-1,denominator_degree=len(den)-1)))

