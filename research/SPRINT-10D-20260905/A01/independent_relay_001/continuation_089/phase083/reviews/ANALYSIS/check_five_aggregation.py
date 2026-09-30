"""Independent exact aggregate of five full physical response enclosures."""
from pathlib import Path
from fractions import Fraction as F
import json,shutil
O=Path(__file__).resolve().parent;D=O/'independent_five';P=O.parents[1]/'tasks'/'A2'
norm=json.loads((D/'ALL_ANGLE_NORMS.json').read_text())['records']
claim=json.loads((D/'PHYSICAL_NORM_ENCLOSURES_EXTENDED.json').read_text())
def dy(a,s):return F(int(a[s+'_num']),1<<a['denominator_power_two'])
def rat(a):return F(int(a['numerator']),int(a['denominator']))
orig=json.loads((D/'author_TRACE_04.json').read_text());fresh=json.loads((D/'TRACE_04.json').read_text())
assert orig['records']==fresh['records']
rows=[]
outer=[('9521/50','19043/100'),('18799/100','18801/100'),('18497/100','18549/100'),('4577/25','4587/25'),('18127/100','909/5')]
for i,n in enumerate(norm):
 trace=json.loads((D/(f'TRACE_{i:02d}.json' if i==4 else f'author_TRACE_{i:02d}.json')).read_text())
 E=sum((F(45056,7)*(F(40,29)*dy(x['sup_dmu_upper'],'hi')+8*dy(x['sup_value_upper'],'hi')) for x in trace['records']),F(0))
 lo=dy(n['trial_f_norm'],'lo')-E;hi=dy(n['trial_f_norm'],'hi')+E
 assert lo==rat(claim['records'][i]['physical_normalized_f_lower']) and hi==rat(claim['records'][i]['physical_normalized_f_upper'])
 assert F(outer[i][0])<lo<hi<F(outer[i][1])
 rows.append({'case':i,'lo':str(lo),'hi':str(hi),'display':[float(lo),float(hi)],'independent_wall_rerun':i in [3,4],'all_angle_independent':True})
gaps=[F(a['lo'])-F(b['hi']) for a,b in zip(rows,rows[1:])];assert all(g>0 for g in gaps)
report={'scope':'Exact fractional recombination; independent whole-wall executions cases3 and4, all-angle all5. Other wall outputs inspected but not separately rerun.','records':rows,'gaps':[str(g) for g in gaps],'gaps_display':[float(g) for g in gaps],'case4_wall_mathematical_records_identical':True,'statement_outer_bounds_all_strict':True}
(O/'FIVE_ENDPOINT_AGGREGATION_REVIEW.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
