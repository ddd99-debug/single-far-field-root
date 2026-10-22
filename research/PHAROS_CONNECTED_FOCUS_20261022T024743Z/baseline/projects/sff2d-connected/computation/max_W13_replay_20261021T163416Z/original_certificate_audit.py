"""Exact transcription and elementary-bound audit for the written W13 proof."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json, re

base=Path(__file__).parent
data=json.loads((base/'max_W13_airy_certificate.json').read_text())
proof=(base.parent/'workers/max/drafts/W13_signed_Fock_monotonicity_complete.md').read_text()
pat=r'^    \[(-?\d+),(-?\d+)\]\s+\[([^,]+),([^\]]+)\]\s+\[([^,]+),([^\]]+)\]$'
rows=[]
for line in proof.splitlines():
    m=re.match(pat,line)
    if m: rows.append([int(m[1]),int(m[2]),[F(m[3]),F(m[4])],[F(m[5]),F(m[6])]])
assert len(rows)==26
for i,row in enumerate(rows):
    origin=(data['core_rows']+data['tail_rows'])[i]
    for k in range(2):
        l,h=map(F,origin[k]); rl,rh=row[k+2]
        assert rl<=l and h<=rh, (i,k,row,origin)

jl=sum(r[2][0] for r in rows)
jh=sum(r[2][1] for r in rows)+F(101,100000)
dl=sum(r[3][0] for r in rows)-F(11,1000)
dh=sum(r[3][1] for r in rows)+F(11,1000)
assert F(221,100)<jl and jh<F(113,50)
assert F(-1233,100)<dl and dh<F(-1191,100)
assert F(-1233,100)+6*F(221,100)==F(93,100)

assert sum(F(2**j,factorial(j)) for j in range(9))+F(5,4)*F(2**9,factorial(9))<F(15,2)
assert sum(F(8**j,factorial(j)) for j in range(16))>2400
assert sum(F(20**j,factorial(j)) for j in range(21))>10**8
assert F(2048*2657,1089*35937)>F(1,8)
assert F(264,961)<F(3,10)
assert F(3,10)+F(64,24)+F(1,8)<4
assert F(33,32)**4>F(65,64)
assert F(1)-F(3,16)**2/2>F(31,32)
assert F(33,49)<1
assert F(5,192)<F(1,32) and F(7,192)<F(1,16)
assert F(5,48)<F(1,8) and F(7,48)<F(1,4)
assert F(884,10**8)<F(1,100000)
assert F(74608,10**8)<F(1,1000)
assert F(2,3*2400)<F(1,1000)
assert F(24,2400)<=F(1,100)

result={'status':'PASS, exact rational arithmetic',
        'table_rows':len(rows),
        'J_from_printed_tables':[str(jl),str(jh)],
        'JP_from_printed_tables':[str(dl),str(dh)],
        'JP_plus_6J_coarse_lower':'93/100',
        'all_named_elementary_bounds':True}
print(json.dumps(result,indent=2))
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
