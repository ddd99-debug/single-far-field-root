"""Small replay of rejected numerical seeds. Does not certify any PDE claim."""
import os
for k in ("MKL_NUM_THREADS","OPENBLAS_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[k]='1'
import runpy
from pathlib import Path
p=Path(__file__).parent
a=runpy.run_path(str(p/"cost-axis.py"))
r=runpy.run_path(str(p/"cost-rings.py"))
b=runpy.run_path(str(p/"cost-bem.py"))
print("Multipole LS. R=6, shape T8, angle projection solved at truncation 36")
x,*_=a['root'](6.,-8,-.059,.375,36,70)
print(x)
for n in [36,48,64,80]:
    q,c,d,e=a['val'](6.,-8,*x,n,90)
    print(n,"|pole q|",abs(q),"boundary residual",e)
print("Ring MFS. R=12, T4 coefficient -.22, sigma=1/sqrt(2)")
for n in [32,56,88]:
    *_,e,d,q=r['solve'](12.,-4,-.22,n,n,.20)
    print(n,"pole q",q,"axial incidence wall residual",e)
print("Target-adapted m=0 CFIE. R=8, T5, angular bracket refinement")
for n in [40,64,80]:
    g=b['np'].linspace(.42,.63,15)
    u=b['np'].linspace(-.43,-.39,8)
    Q=b['np'].array([b['q'](8.,-5,s,g,n,n+4,n*3//4)[1][0] for s in u])
    ang=b['np'].angle
    D=ang(Q[:,1:]/Q[:,:-1]);E=ang(Q[1:]/Q[:-1])
    Z=(D[:-1]-E[:,:-1]+E[:,1:]-D[1:])
    print(n,"discrete phase-winding cells",int((abs(Z)>3).sum()),"minimum sample modulus",abs(Q).min())
