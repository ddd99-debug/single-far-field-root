"""Exact transcription tests only; the infinite and physical proof is P2.md."""
from fractions import Fraction as F
from pathlib import Path
import json
def add(z,w): return (z[0]+w[0],z[1]+w[1])
def neg(z): return (-z[0],-z[1])
def sub(z,w): return add(z,neg(w))
def mul(z,w): return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def div(z,w):
    n=w[0]*w[0]+w[1]*w[1]
    assert n
    return ((z[0]*w[0]+z[1]*w[1])/n,(z[1]*w[0]-z[0]*w[1])/n)
def real(a):return(F(a),F(0))
count=0
for A in [F(-3,7),F(0),F(11,2)]:
 for B in [F(-2),F(0),F(3,5)]:
  for C in [F(1,13),F(0),F(-5,3)]:
   # Store coefficients multiplied by pi, so all tests remain rational.
   alpha=F(15,32)*(3*A-C); beta=F(15,4)*B; gamma=F(15,32)*(3*C-A)
   assert F(4,15)*(3*alpha+gamma)==A
   assert F(4,15)*beta==B
   assert F(4,15)*(alpha+3*gamma)==C
   count+=3
radial=0
for ja,ya,jb,yb in [(1,2,3,7),(F(1,3),-5,F(2,7),-2),(-7,4,1,-9),(0,-2,F(1,4),5)]:
 ha=(F(ja),F(ya)); hb=(F(jb),F(yb)); tau=div(hb,ha)
 den=sub(real(jb),mul(tau,real(ja)))
 for fa,fb in [((F(1),F(2)),(F(3),F(-1))),((F(-7,5),F(1,13)),(F(0),F(2,3)))]:
  aa=div(sub(fb,mul(tau,fa)),den)
  bb=div(sub(fa,mul(aa,real(ja))),ha)
  assert add(mul(aa,real(ja)),mul(bb,ha))==fa
  assert add(mul(aa,real(jb)),mul(bb,hb))==fb
  radial+=2
 # Exact transfer identity underlying the tilt and entire repair.
 I=tau[1]
 assert I*F(ya)==tau[0]*F(ja)-F(jb)
 assert mul(real(I),ha)==mul((F(0),F(-1)),sub(real(jb),mul((tau[0],-tau[1]),real(ja))))
 radial+=2
# The quadratic Taylor signs with V=H-q*u, W'=D-q, H=-2vD.
for v,q,D,u,R in [(F(2,3),F(-4),F(5,7),F(1,2),F(9,2)),(F(-1),F(3),F(2),F(-5),F(8))]:
 H=-2*v*D; V=H-q*u; eta=2*v+2*v*v/R+u
 assert V+2*v*(D-q)+eta*q-2*v*v*q/R==0
result={'arithmetic':'exact Fraction','moment_equations_checked':count,'radial_equations_checked':radial,
        'boundary_sign_checks':2,'all_checks_passed':True,
        'scope':'Transcription identities only; not a numerical or finite-tail physical certificate.'}
base=Path(__file__).resolve().parent
(base/'check2.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
