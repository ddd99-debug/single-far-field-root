"""Combine exact continuous wall and entire angular intervals. No float tests."""
import json,math
from fractions import Fraction
from pathlib import Path
out=Path(__file__).resolve().parent
def bounds(v):
 d=1<<v['denominator_power_two']
 return Fraction(int(v['lo_num']),d),Fraction(int(v['hi_num']),d)
def rec(x):return {'numerator':str(x.numerator),'denominator':str(x.denominator),'display':float(x)}
norms=json.loads((out/'ALL_ANGLE_NORMS.json').read_text())['records']
records=[]
for nn in norms:
 case=nn['case'];path=out/f'TRACE_{case:02d}.json'
 if not path.exists():raise RuntimeError('missing continuous wall output '+str(path))
 tr=json.loads(path.read_text());err=Fraction(0);side=[]
 for sr in tr['records']:
  b=bounds(sr['sup_value_upper'])[1];b1=bounds(sr['sup_dmu_upper'])[1]
  ee=Fraction(45056,7)*(Fraction(40,29)*b1+8*b)
  err+=ee;side.append({'side':sr['side'],'b':rec(b),'b1':rec(b1),'f_error_upper':rec(ee)})
 lo,hi=bounds(nn['trial_f_norm'])
 records.append({'case':case,'trial_norm_lower':rec(lo),'trial_norm_upper':rec(hi),'physical_normalized_f_lower':rec(lo-err),'physical_normalized_f_upper':rec(hi+err),'sum_f_error_upper':rec(err),'side_bounds':side})
checks=[]
for a,b in zip(records,records[1:]):
 low=Fraction(int(a['physical_normalized_f_lower']['numerator']),int(a['physical_normalized_f_lower']['denominator']))
 high=Fraction(int(b['physical_normalized_f_upper']['numerator']),int(b['physical_normalized_f_upper']['denominator']))
 checks.append({'from_case':a['case'],'to_case':b['case'],'strict_actual_decrease':high<low,'certified_absolute_decrease_lower':rec(low-high)})
record={'scope':'Author exact endpoint certificate; fixed complete physical original-p fields; full f=4pi FF1; all quantities divide by k physically; independent proof audit required','records':records,'checks':checks}
(out/'PHYSICAL_NORM_ENCLOSURES.json').write_text(json.dumps(record,indent=2))
print(json.dumps({'records':[{k:v for k,v in x.items() if k in ['case','physical_normalized_f_lower','physical_normalized_f_upper','sum_f_error_upper']} for x in records],'checks':checks},indent=2))
if not all(c['strict_actual_decrease'] for c in checks):raise SystemExit(2)
