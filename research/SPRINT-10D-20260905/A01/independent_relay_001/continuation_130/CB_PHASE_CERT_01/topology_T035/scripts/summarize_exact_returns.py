from pathlib import Path
from fractions import Fraction as Q
import json,hashlib
R=Path.cwd()/'results/c018_topology/T035'
d=json.loads((R/'lead/certificate002/RESULT.json').read_text())
def dec(q,p=18,up=True):
 q=Q(q);v=-((-q.numerator*10**p)//q.denominator) if up else (q.numerator*10**p)//q.denominator
 sign='-' if v<0 else '';v=abs(v);return sign+str(v//10**p)+'.'+str(v%10**p).zfill(p)
rows=[]
for n in range(18):
 a=json.loads((R/('lead/certificate002/RADIAL_MODE_%02d.json'%n)).read_text())
 for j,f in a['fields'].items():
  rows.append({'mode':n,'field':j,'radial_denominator_squared_lower':dec(f['radial_denominator_squared'][0],up=False),'radial_tail_upper':dec(f['radial_tail']), 'lambda_interval':a['lambda']})
summary={'Theta':d['Theta_decimal'],'K4_upper':d['K4_decimal'][1],
 'ordinary_N20_tail_norm_upper':{j:dec(x) for j,x in d['ordinary_output_tail_norms'].items()},
 'high_n18_tail_norm_upper':{j:dec(x) for j,x in d['high_spheroidal_tail_norms'].items()},
 'tail_tail_error_upper':dec(d['tail_tail_error'],25),
 'all36_radial_denominators_positive':all(Q(json.loads((R/('lead/certificate002/RADIAL_MODE_%02d.json'%n)).read_text())['fields'][j]['radial_denominator_squared'][0])>0 for n in range(18) for j in ['1','2']),
 'exact_margin_checks':{'Theta_lower_gt352':Q(d['Theta_total'][0])>352,'Theta_upper_lt353':Q(d['Theta_total'][1])<353,'K4_lt4940':Q(d['K4_upper'])<4940,'range_2_5_below_6delta_K':Q(2,5)<Q(6*352,4940)},
 'mode_radial_rows':rows,'source_sha256':hashlib.sha256((R/'lead/certificate002/RESULT.json').read_bytes()).hexdigest()}
(R/'lead/EXACT_RETURN_SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in summary.items() if k!='mode_radial_rows'},indent=2))
