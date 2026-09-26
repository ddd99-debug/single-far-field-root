"""Exact admissible-geometry test, not a same-data scattering assertion.
D_outer=B_2(0), D_inner=B_1(e3) are smooth physical obstacles.
Their canonical defect is a non-Lipschitz cusp at 2e3.
All computations certify rational inequalities equivalent to square-root bounds.
"""
from fractions import Fraction as Q
from pathlib import Path
import json

rows=[]
for n in [1,2,4,8,16]:
    r=Q(1,2**n)
    r2=r*r
    margins={
      "outer_t_above_r2_over4":(2-r2/4)**2-(4-r2),
      "outer_t_below_r2_over3":(4-r2)-(2-r2/3)**2,
      "inner_t_above_r2_over2":(1-r2/2)**2-(1-r2),
      "inner_t_below_2r2_over3":(1-r2)-(1-2*r2/3)**2}
    assert all(x>0 for x in margins.values())
    rows.append({"rho":str(r),"margins":{k:str(v) for k,v in margins.items()},
                 "gap_lower":str(r2/6),"gap_upper":str(5*r2/12)})
out={"scope":"Two admissible geometries only; no equality of scattering data asserted.",
     "obstacles":"B_2(0), B_1(e3)",
     "defect":"B_2(0) minus closure(B_1(e3))",
     "coordinate":"rho=sqrt(x1^2+x2^2), t=2-x3 near 2e3",
     "whole_range":"For 0<rho<=1/2: rho^2/4<t_outer<rho^2/3<rho^2/2<t_inner<2rho^2/3.",
     "failure":"The defect has no inward straight ray at its touching boundary point, hence no interior cone and no Lipschitz boundary there.",
     "rows":rows}
Path(__file__).with_name("cusp_geometry_test.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf8")
print(json.dumps(out,indent=2))
