from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from datetime import datetime,timezone
import json,hashlib
A=Path(__file__).resolve().parents[1]
p=A/'native/generation/results/c158/COVERAGE_LEDGER_001.json'
raw=p.read_bytes();j=json.loads(raw)
rs=list(map(F,j['rhos']));ks=list(map(F,j['ks']))
assert rs[0]==F(3,4) and rs[-1]==F(5,6)
assert ks[0]==F(29,2) and ks[-1]==20
assert all(a<b for a,b in zip(rs,rs[1:])) and all(a<b for a,b in zip(ks,ks[1:]))
assert len(j['leaves'])==(len(rs)-1)*(len(ks)-1)
seen=set();un=[]
for leaf in j['leaves']:
 a,b=map(F,leaf['rho']);c,d=map(F,leaf['k'])
 idx=(rs.index(a),ks.index(c));assert idx not in seen;seen.add(idx)
 assert b==rs[idx[0]+1] and d==ks[idx[1]+1]
 assert leaf['endpoints']=='closed'
 assert list(map(F,leaf['kappa']))==[a*c,b*d]
 t=leaf['responsibility']
 if t=='C155_RATIO':assert b<=F(1881,2500)
 elif t=='C155_ENERGY':assert F(157,50)**2/(1-a)**2+6-F(99,125)*d*d>=0
 elif t=='C157_ORIGINAL_BOX':assert F(19,25)<=a<=b<=F(77,100) and 16<=c<=d<=F(65,4)
 elif t=='UNCOVERED':un.append(leaf)
 else:raise AssertionError(t)
counts=dict(Counter(x['responsibility'] for x in j['leaves']))
assert counts==j['counts']
record=dict(at=datetime.now(timezone.utc).isoformat(),ledger_sha256=hashlib.sha256(raw).hexdigest(),
 status='COORDINATOR_COVERAGE_ALGEBRA_CHECK_NOT_INDEPENDENT_MATH_ACCEPTANCE',
 checks=['Exact monotone closed partitions','Every Cartesian cell once','Closed boundaries including k=20','Exact product interval','All current labels within claimed dependency range'],
 counts=counts,uncovered_kappa_envelope=[str(min(F(x['kappa'][0]) for x in un)),str(max(F(x['kappa'][1]) for x in un))],
 new_physical_certificates=0,full_A158='UNRESOLVED',
 proof='The ordered closed interval partitions cover each rectangle coordinate, so their Cartesian products cover the complete closed rectangle, including shared edges and corners. For an energy-labelled cell the collision left side k^2 Rmax^2 is strictly less than (99/125)d^2, while its necessary right side is strictly greater than (157/50)^2/(1-a)^2+6; the saved nonnegative margin contradicts the strict collision inequality on that entire cell. No uncovered cell is discarded.')
o=A/'coordinator/COVERAGE_LOGIC_AUDIT_005.json';assert not o.exists();o.write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
print(json.dumps(record))
