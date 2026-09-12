from fractions import Fraction as F
from pathlib import Path
import json
m, M = F(999,1000), F(1001,1000)
margin=F(21,20)*m**3/M**5-1
assert margin>0
out={"lower_bound_margin_exact":str(margin),"positive":margin>0,
     "scope":"rational spectral-neighborhood margin only"}
Path(__file__).with_name("nonlinear_checks.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
print(json.dumps(out))

