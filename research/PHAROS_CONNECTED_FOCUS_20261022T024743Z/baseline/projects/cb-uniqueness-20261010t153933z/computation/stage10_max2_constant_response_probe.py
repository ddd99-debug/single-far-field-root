"""Exact symbolic-n audit of the entire propagated free-constant column.

Question: with nonconstant rational longitudinal jets, does the full degree
n+6 difference E equal (n+2) w^(-1) F_(n+2), with no degree factor missing?
This check is evidence only; the written proof uses linearity and uniqueness.
"""
import json,time
from pathlib import Path
from sympy import Symbol
import stage10_max2_angular_probe as A

n=A.n;Jet=A.Jet;rf=A.rf
started=time.time(); V=[{0:(Jet(),Jet(1))}]
for j in (1,2,3):V.append(A.extend(V,j))
F=(A.U(V,4,1)-A.U(V,4,2)+A.proj(A.source(V,4),4))/n
N=Symbol('n')
Fshift=Jet([rf(c.as_expr().subs(N,N+2)) for c in F.a])
hh=[rf(1)]
for j in range(A.ORDER):hh.append(-2*sum((A.u.a[i]*hh[j-i] for i in range(j+1)),rf(0))/(j+1))
ratio=Jet(hh)
V=[{0:(Jet(),Jet())}]
for j in (1,2,3,4):V.append(A.extend(V,j,ratio if j==2 else None))
G=A.source(V,5);get=lambda q,i:G.get(q,A.pairzero())[i]
D1=-(n+5)*A.U(V,5,2)-get(-3,1)/(2*(n+1))+get(-1,1)/6-get(1,1)/(2*(n+3))+get(3,1)/2
D2=(n+5)*A.U(V,5,1)+get(-3,0)/(2*(n+1))+get(-1,0)/6+get(1,0)/(2*(n+3))+get(3,0)/2
E=A.U(V,6,1,True)+A.U(V,6,2,True)+A.walls[1][2]*D1+A.walls[2][2]*D2+A.proj(A.source(V,6),6)
diff=E-ratio*Fshift*(n+2)
checks=[str(diff.a[j]) for j in range(3)]
assert checks==['0','0','0'],checks
out={'scope':'Exact symbolic-n local jet evidence only; full constant descendants included',
     'seconds':time.time()-started,'identity':'Delta E_n=(n+2)w^(-1)F_(n+2)',
     'difference_s_coefficients_0_1_2':checks,
     'period_normalization':'Delta Theta_n=eta O_(n+2), no additional degree factor'}
path=Path(__file__).with_suffix('.json');path.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2),flush=True)
