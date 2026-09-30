"""Independent exact retained full-field norm and statement recombination."""
from pathlib import Path
from fractions import Fraction as F
import json,re
O=Path(__file__).resolve().parent
if not str(O).startswith('\\\\?\\'):O=Path('\\\\?\\'+str(O))
D=O/'independent_retained';A=O.parents[1]/'tasks'/'A2'
def dy(d,s):return F(int(d[s+'_num']),1<<d['denominator_power_two'])
def rat(d):return F(int(d['numerator']),int(d['denominator']))
n=json.loads((D/'RETAINED_ALL_ANGLE_NORMS.json').read_text())['records']
nl=json.loads((D/'author_ALL_ANGLE_NORMS_LARGER.json').read_text())['records'];np=json.loads((D/'author_ALL_ANGLE_NORMS_POST.json').read_text())['records']
for x,y in zip(n,[nl[0],nl[1],np[1]]):assert all(x[k]==y[k] for k in x if k!='case')
claims=json.loads((D/'author_PHYSICAL_NORM_ENCLOSURES_LARGER_P512.json').read_text())['records']+[json.loads((D/'author_PHYSICAL_NORM_ENCLOSURES_POST_P512.json').read_text())['records'][1]]
files=['TRACE_REFINED_P512_00.json','TRACE_LARGER_P512_01.json','TRACE_POST_P512_01.json']
outer=[('36307/200','72617/400'),('450429/2500','1802631/10000'),('1786057/10000','1787143/10000')]
rows=[]
for i,(nn,fn,cl) in enumerate(zip(n,files,claims)):
 t=json.loads((D/('author_'+fn)).read_text());E=F(0)
 for s in t['records']:
  q=dy(s['whole_wall_L2_upper'],'hi');G=dy(s['whole_wall_gradient_L2_upper'],'hi');E+=F(8448,7)*(G+q)
 lo=dy(nn['trial_f_norm'],'lo')-E;hi=dy(nn['trial_f_norm'],'hi')+E
 assert lo==rat(cl['physical_f_lower']) and hi==rat(cl['physical_f_upper'])
 assert F(outer[i][0])<lo<hi<F(outer[i][1])
 rows.append({'global_case':i+4,'lower':str(lo),'upper':str(hi),'display':[float(lo),float(hi)],'wall_record':fn,'recomputed_error':str(E)})
old=json.loads((O/'FIVE_ENDPOINT_AGGREGATION_REVIEW.json').read_text())['records'][:4]
allbounds=[(F(x['lo']),F(x['hi'])) for x in old]+[(F(x['lower']),F(x['upper'])) for x in rows]
gaps=[x[0]-y[1] for x,y in zip(allbounds,allbounds[1:])];assert all(x>0 for x in gaps)
oldfixture=json.loads((A/'FROZEN_ENDPOINTS.json').read_text(),parse_float=F);newfixture=json.loads((D/'RETAINED_FROZEN_ENDPOINTS.json').read_text(),parse_float=F);allf=oldfixture[:4]+newfixture
statement=(D/'author_RETAINED_STATEMENT.md').read_text(encoding='utf-8')
for j,f in enumerate(allf):
 for s in ['plus','minus']:
  literal=re.search(r'beta_'+s+r'\^'+str(j)+r'=(\[[^\]]*\])',statement).group(1)
  assert json.loads(literal,parse_float=F)==f[s+'_control']
for f in newfixture[1:]:
 assert 4+f['plus_control'][8]-f['minus_control'][8]==4
 assert 4+f['minus_control'][0]-f['plus_control'][0]==F(20000000000000001,5000000000000000)
out={'scope':'Independent retained all-angle replay + exact Fraction recombination; final new wall replay separately pending','all_three_angular_records_match':True,'statement_geometries_exact':True,'axial_widths_exact':True,'rows':rows,'all_six_decreases_strict':True,'six_gaps':[str(v) for v in gaps],'six_gaps_display':[float(v) for v in gaps]}
(O/'RETAINED_AGGREGATION_REVIEW.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
