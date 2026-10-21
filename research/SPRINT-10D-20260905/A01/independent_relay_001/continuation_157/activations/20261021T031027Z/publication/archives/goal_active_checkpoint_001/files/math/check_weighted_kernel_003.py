"""Exact checks for the independently reconstructed sharper norm constants.

No surface or physical nonzero claim; no external files are written.
"""
from fractions import Fraction as F
from pathlib import Path
import math,json,hashlib
O=Path(__file__).resolve().parent
R=O.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
s=F(787,1000)
assert F(49,20)**2>6
assert s*F(22,7)*F(49,20)<F(61,10)
a=F(169,10000);b=F(8,5)
assert F(393,500)**4+F(393,500)**2<1
assert F(89,100)**4/3+F(89,100)**2>1
assert F(393,500)/F(77,100)>F(51,50)
assert F(89,100)**3/F(393,500)<F(9,10)
assert (F(51,50)-F(89,100))**2==a
assert 2*F(51,50)*F(393,500)>b
x=F(53,10)
assert sum((x**j/F(math.factorial(j)) for j in range(30)),F(0))>(a+2*b)/a
I2=2*F(22,7)*F(9,10)/b*x
I4=4*F(22,7)*F(9,10)/(a*(a+2*b))
assert I2<19 and I4<210
assert F(22,5)**2>19 and F(29,2)**2>210
assert F(22,5)/12==F(11,30)
assert (13*F(22,5)+F(29,2))/12<6
assert 6+31*F(11,30)<F(35,2)
assert F(17,5)*F(11,30)<F(5,4)
deps=['WEIGHTED_NODE_MAX_BOUND_005.md','PHYSICAL_POINT_KERNEL_BOUND_006.md',
      'PHYSICAL_POINT_KERNEL_CHECK_006.json','check_physical_kernel_006.py']
rec=dict(status='EXACT_RATIONAL_METHOD_CONSTANT_CHECK_ONLY',
         I2_upper=[I2.numerator,I2.denominator],I4_upper=[I4.numerator,I4.denominator],
         nodal_L2_factor=[61,10],physical_error_factors=[[35,2],[5,4]],
         coordinator_dependencies={n:sha(R/'data/c157.coordinator'/n) for n in deps},
         script_sha256=sha(Path(__file__)),physical_nonzero_claim='NONE')
(O/'WEIGHTED_KERNEL_CHECK_003.json').write_text(json.dumps(rec,indent=2),encoding='utf8')
print(json.dumps(rec))
