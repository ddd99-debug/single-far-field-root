"""Exact audit of the written primitive and its domain-independent response algebra.
Only pharos compute DEFAULT. This is verification evidence, not native acceptance.
"""
from pathlib import Path
import json,re
import sympy as s
root=Path(__file__).parent.parent
doc=(root/'stages/20261013T170103Z/authors/B/round04/RECOVERY_CONSTANT_PART_PROOF.md').read_text()
raw=re.search(r'```text\nT0 = (.*?)\n```',doc,re.S).group(1).strip().rstrip('.')
data=json.loads(Path(__file__).with_name('stage11b_round05_compact_primitive.json').read_text())
names=set(re.findall(r'\b[A-Za-z][A-Za-z0-9]*\b',data['T0']))
loc={z:s.Symbol(z) for z in names}
written=s.sympify(raw.replace('^','**'),locals=loc)
generated=s.sympify(data['T0'],locals=loc)
primitive_difference=s.expand(written-generated)
n,P=s.symbols('n P'); alpha=P*(n+1)/6-s.Rational(1,2)
response=s.factor((-alpha*(alpha-1)/(n+1)+(P+2+alpha)*(P+1+alpha)/(n+7))/4
                  -P*(P+4)/24+s.Rational(9,8)/((n+1)*(n+7)))
out={'written_T0_minus_checked_T0':str(primitive_difference),
     'universal_seventh_jet_response_difference':str(response)}
print(json.dumps(out),flush=True)
assert primitive_difference==0 and response==0
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
