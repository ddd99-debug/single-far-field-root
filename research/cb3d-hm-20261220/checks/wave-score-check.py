"""Independent consistency test of saved floating SVD rows and affine scores.
The residual here is orthogonal to a finite sampled design. It is not
a lower bound on the full physical operator, or an estimate of its tail.
"""
from pathlib import Path
from math import fsum, sqrt
import json
import sys
if not __debug__:
    sys.exit("Run without -O")
fn=Path(__file__).resolve().parent/"hm"/"wave_result.jsonl"
scores={"L":0,"R":2,"Q":3}
reg=[0,.01,1,4,12,30]
blocks=set()
checks=set()
errors=[]
print("grid target sigma_min sigma_max sampled_complement_rms unweighted_height_rms_unregularized")
for row in map(json.loads,fn.read_bytes().splitlines()):
    if row[0]=="center":
        grid=(row[1]["n"],row[1]["m"])
        ref=row[2]
    if row[0]=="sv":
        label,s,a=row[1:]
        col=scores[label]
        assert len(s)==len(a)==66 and min(s)>0
        assert s==sorted(s,reverse=True)
        assert (grid,label) not in blocks
        blocks.add((grid,label))
        perp=ref[col]**2-fsum(z*z for z in a)
        assert perp>0
        cost=sqrt(fsum((aj/sj)**2 for aj,sj in zip(a,s)))
        print("%dx%d"%grid,label,*(format(z,".8g") for z in (min(s),max(s),sqrt(perp),cost)))
    if row[0]=="step":
        assert label==row[1]
        gamma=row[2]
        assert gamma in reg and (grid,label,gamma) not in checks
        checks.add((grid,label,gamma))
        filt=fsum((aj*gamma**2/(sj**2+gamma**2))**2 for aj,sj in zip(a,s))
        errors.append(abs(row[3][col]-sqrt(perp+filt)))
assert len(blocks)==9 and len(checks)==54
assert max(errors)<1e-10
print("SVD score comparisons",len(checks),"maximum discrepancy < 1e-10 (floating consistency only)")
