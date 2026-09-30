"""Independent exact rational check of endpoint error aggregation and gaps."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib
D=Path(__file__).resolve().parent/'independent_run'
A2=D.parents[2]/'tasks'/'A2'
norms=json.loads((D/'ALL_ANGLE_NORMS.json').read_text())['records']
claim=json.loads((D/'author_PHYSICAL_NORM_ENCLOSURES.json').read_text())
def dy(v,side): return F(int(v[side+'_num']),1<<v['denominator_power_two'])
def rat(v): return F(int(v['numerator']),int(v['denominator']))
rows=[]
for n in range(4):
    source=D/(f'author_TRACE_{n:02}.json' if n<3 else 'TRACE_03.json')
    trace=json.loads(source.read_text())
    e=sum((F(45056,7)*(F(40,29)*dy(s['sup_dmu_upper'],'hi')+8*dy(s['sup_value_upper'],'hi')) for s in trace['records']),F(0))
    lo=dy(norms[n]['trial_f_norm'],'lo')-e;hi=dy(norms[n]['trial_f_norm'],'hi')+e
    cl=claim['records'][n]
    rows.append({'case':n,'error':str(e),'lo':str(lo),'hi':str(hi),'author_lower_identical':lo==rat(cl['physical_normalized_f_lower']),'author_upper_identical':hi==rat(cl['physical_normalized_f_upper']),'author_error_identical':e==rat(cl['sum_f_error_upper']),'trace_hash':hashlib.sha256(source.read_bytes()).hexdigest()})
gaps=[F(rows[n]['lo'])-F(rows[n+1]['hi']) for n in range(3)]
out={'scope':'Exact fractional aggregation, independent whole-wall execution for case3 and all-angle execution for all4; other wall records are inspected author outputs','rows':rows,'strict_gaps':[{'value':str(g),'display':float(g),'positive':g>0} for g in gaps]}
(D.parent/'ENDPOINT_AGGREGATION_REVIEW.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
assert all(r['author_lower_identical'] and r['author_upper_identical'] and r['author_error_identical'] for r in rows)
assert all(g>0 for g in gaps)
