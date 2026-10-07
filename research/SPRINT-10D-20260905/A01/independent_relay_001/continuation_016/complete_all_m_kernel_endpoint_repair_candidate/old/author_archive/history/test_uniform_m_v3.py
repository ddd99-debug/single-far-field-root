"""New exact-arithmetic diagnostic of a proposed all-m dominance bound.

Loads the unchanged supplied interval implementation without running its main.
No original file is written. This checks finite inequalities, not the analytic
all-m theorem, QTAIL or the original inverse-obstacle conjecture.
"""
from pathlib import Path
from datetime import datetime, timezone
from fractions import Fraction
import importlib.util, hashlib, json, sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT.parent/'c016_qtail_composition_001/sources/M02_certify_blocks.py'
expected='91fa5744c9d1d424e0ee4d472bf404b7c7b9ee7a4184765fec15617d393fcc82'
raw=SOURCE.read_bytes(); assert hashlib.sha256(raw).hexdigest()==expected
spec=importlib.util.spec_from_file_location('original_interval_no_main',SOURCE)
ar=importlib.util.module_from_spec(spec);spec.loader.exec_module(ar)
I,Z,Q=ar.I,ar.Z,ar.Q
start=datetime.now(timezone.utc).isoformat()
a,sa=ar.root_interval('4.4934094579090641753078809272803220822155838722900408028958239619269503')
b,sb=ar.root_interval('7.7252518369377071641950689330629866263781593046107911866493282167296450')
ja,ya,ha=ar.bessel(a,133);jb,yb,hb=ar.bessel(b,133)
q=[hb[j]/ha[j] for j in range(134)]
delta=[Z(0,I(2)*(yb[j]*ja[j]-jb[j]*ya[j])/(ja[j]*ja[j]+ya[j]*ya[j])) for j in range(134)]
ds=[q[j+2].conj()-q[j].conj() for j in range(132)]
m=int(sys.argv[1])
assert 4<=m<=127
kap=[I(Fraction((j-m)*(j-m-1),2*(m+1)*(2*j+1))) for j in range(134)]
p=[delta[j]*kap[j]/ds[j] for j in range(m,132)]
t=[-delta[j+2]*(kap[j+2]+I(1))/ds[j] for j in range(m,132)]
# Each row sum bounds ||A-I|| even without exploiting cancellation in its diagonal.
rows=[]
for n in range(m+2,130):
 values=[p[n-2-m].norm1(),t[n-2-m].norm1(),p[n-m].norm1(),t[n-m].norm1()]
 bound=sum(values,I(0))
 rows.append({'n':n,'component_norm_bounds':[v.out() for v in values],'row_bound':bound.out()})
maxrow=max(rows,key=lambda row:int(row['row_bound'][1]))
finish=datetime.now(timezone.utc).isoformat()
report={'kind':'EXACT_FINITE_DIAGNOSTIC_FOR_ALL_M_HYPOTHESIS','started_utc':start,'finished_utc':finish,
 'arithmetic_source_sha256':expected,'new_driver_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'arithmetic_scale':str(Q),'m':m,'degrees':[m+2,129],
 'root_intervals':[a.out(),b.out()],'root_endpoint_function_intervals':[sa,sb],
 'complete_rows':rows,'maximum_row':maxrow,'strictly_less_than_one':int(maxrow['row_bound'][1])<Q,
 'maximum_bound_as_exact_fraction':str(Fraction(int(maxrow['row_bound'][1]),Q)),
 'source_unchanged':SOURCE.read_bytes()==raw,
 'scope':'Finite selected-m full four-term l1 bounds only; monotonic domination of every larger m and analytic infinite tails remain separate proof obligations.'}
with (ROOT/f'M{m}_UNIFORM_DIAGNOSTIC_V3.json').open('x',encoding='utf8') as f:json.dump(report,f,indent=2);f.write('\n')
print(json.dumps({k:v for k,v in report.items() if k not in ['complete_rows','root_intervals','root_endpoint_function_intervals']},indent=2))
