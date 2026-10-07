"""Exact rational checks only; no angular grid evaluation or native job."""
from fractions import Fraction as F
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

HERE = Path(__file__).resolve().parent
N = 10**8
sqrt_N = 10**4
assert sqrt_N**2 == N
checks = []

def check(label, left, right, relation="<"):
    ok = left < right if relation == "<" else left > right
    assert ok, label
    checks.append({"label": label, "left": str(left),
                   "relation": relation, "right": str(right), "passed": ok})

delta = F(2, sqrt_N) + F(5, N)
check("full cell squared diameter upper bound; pi<4",
      F(4, N)+F(64, N*N), delta*delta)
check("cell radius and diameter margin", delta, F(1,4000))
check("ball phase bound; 2*pi+1<9", F(9,4000), F(1,160))
check("normalized full gradient error", F(10,4000), F(1,40))
lower1 = (F(11,4)*F(31,32)-F(1,4))/(F(17,4)**2)
lower2 = (F(23,4)*F(31,32)-F(1,4))/(F(33,4)**2)
assert lower1 == F(309,2312)
assert lower2 == F(681,8712)
check("first root-band derivative lower bound", lower1, F(1,20), ">")
check("second root-band derivative lower bound", lower2, F(1,20), ">")
check("actual derivative strict lower margin", min(lower1,lower2)-F(1,40), F(1,40), ">")
check("first band endpoint by integration", lower1/F(4), F(1,80), ">")
check("second band endpoint by integration", lower2/F(4), F(1,80), ">")
sin_quarter_lower = F(1,4)-F(1,4)**3/F(6)
check("sin(1/4) lower bound", sin_quarter_lower, F(1,5), ">")
check("middle band absolute j0 lower bound; 2*pi<8",
      sin_quarter_lower/F(8), F(1,40), ">")
check("middle band survives full field error",
      sin_quarter_lower/F(8)-F(1,160), F(0), ">")
check("endpoint signs survive full field error",
      min(lower1,lower2)/F(4)-F(1,160), F(0), ">")
check("strict radial separation; pi>3",
      F(3)-F(1,2), F(0), ">")

source_data = Path(__file__).read_bytes()
result = {
    "observed_at_utc": datetime.now(timezone.utc).isoformat(),
    "arithmetic": "fractions.Fraction; standard exact 3<pi<4 used symbolically",
    "N": N,
    "grid_terms_evaluated": 0,
    "source_sha256": hashlib.sha256(source_data).hexdigest(),
    "checks": checks,
    "all_passed": True,
}
target = HERE/"CONSTANT_CHECKS.json"
assert not target.exists(), "Do not overwrite a previous run"
target.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8", newline="\n")
print(json.dumps(result, indent=2))
