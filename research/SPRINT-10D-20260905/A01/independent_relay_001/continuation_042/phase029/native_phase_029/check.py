from pathlib import Path
from fractions import Fraction as F
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def clean(a):return {k:v for k,v in a.items() if v}
def add(a,b):
 d=dict(a)
 for k,v in b.items():d[k]=d.get(k,F(0))+v
 return clean(d)
def mul(a,b):
 d={}
 for (i,j),v in a.items():
  for (k,l),w in b.items():d[(i+k,j+l)]=d.get((i+k,j+l),F(0))+v*w
 return clean(d)
def scale(a,q):return clean({k:v*q for k,v in a.items()})
def der(a,n):
 d={}
 for k,v in a.items():
  if k[n]:
   h=list(k);h[n]-=1;d[tuple(h)]=v*k[n]
 return clean(d)
rho={(0,0):F(1),(2,0):F(1),(0,2):F(-1)}
x={(2,0):F(1),(0,2):F(-1)}
z={(1,1):F(2)}
r2={(2,0):F(1),(0,2):F(1)}
assert add(der(der(rho,0),0),der(der(rho,1),1))=={}
grad=add(mul(der(rho,0),der(rho,0)),mul(der(rho,1),der(rho,1)))
assert grad==scale(r2,4)
for n in [0,1]:
 assert add(mul(der(x,n),der(x,n)),mul(der(z,n),der(z,n)))==scale(r2,4)
assert add(mul(der(x,0),der(x,1)),mul(der(z,0),der(z,1)))=={}
det=add(mul(der(x,0),der(z,1)),scale(mul(der(x,1),der(z,0)),-1))
assert det==scale(r2,4)
out={'status':'EXACT_POLYNOMIAL_IDENTITY_CHECK_ONLY','Delta_rho':'0','grad_rho_squared':'4*(b^2+c^2)','Jacobian_metric':'4*(b^2+c^2)*I','Jacobian_determinant':'4*(b^2+c^2)','gauged_potential':'(b^2+c^2)*(4*kappa^2+rho^-2)','static_source_mass':'8 (proved analytically in P1)','static_edge_derivative':'2*sqrt(2)/pi (proved analytically in P1)','not_claimed':['numerical c_star','finite-mode field approximation','original counterpair']}
(p/'check.json').write_bytes(json.dumps(out,indent=2).encode());print(json.dumps(out))

