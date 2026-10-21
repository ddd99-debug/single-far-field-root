"""Exact comparisons for the supplemental whole-target rectangle argument."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]));O=ROOT/'results/c158'
def rat(x):return [x.numerator,x.denominator]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
rho=[F(3,4),F(33,40)];k=[F(29,2),F(20)]
R_comparison=F(23,5)**2-21;assert R_comparison==F(4,25)>0
rhs=F(157,50)**2*F(40,7)**2+6;gap=rhs-320
assert rhs==F(401734,1225) and gap==F(9734,1225)>0
product=[rho[0]*k[0],rho[1]*k[1]];assert product==[F(87,8),F(33,2)]
bands=[[F(2*c-1,2),F(2*c+1,2)] for c in range(11,17)]
assert all(a[1]==b[0] for a,b in zip(bands,bands[1:]))
assert bands[0][0]<=product[0]<=product[1]==bands[-1][1]
assert product[0]-bands[0][0]==F(3,8)>0
assert F(5,6)-rho[1]==F(1,120)>0
assert F(50,3)-product[1]==F(1,6)>0
paths=[ROOT/'data/c158.refs/coordinator/RECTANGLE_COVER_SIMPLIFICATION_030.md',O/'DIRECT_RECTANGLE_COVER_059.md',O/'REDUCTION_AND_TRANSFER_001.md',O/'scripts/direct_cover_059.py']
rec=dict(status='AUTHOR_EXACT_DIRECT_COVER_COMPARISONS',rho_interval=[rat(x) for x in rho],k_interval=[rat(x) for x in k],
         product_interval=[rat(x) for x in product],bands=[[rat(x) for x in band] for band in bands],
         R_squared_comparison_gap=rat(R_comparison),energy_rhs_lower=rat(rhs),energy_gap_above320=rat(gap),
         binding={p.relative_to(ROOT).as_posix():sha(p) for p in paths},
         prerequisite='All six actual whole-surface, full-rho, positive physical certificates; carried C155 hypotheses and proof.',
         new_numerical_certificate=False,original_ledger_preserved=True,independent_acceptance=False)
p=O/'certificate_013/DIRECT_COVER_059.json';assert not p.exists();p.write_text(json.dumps(rec,indent=2)+'\n',encoding='utf8')
print(json.dumps(dict(status=rec['status'],energy_gap=str(gap),product=[str(x) for x in product])),flush=True)
