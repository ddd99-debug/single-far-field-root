import json
from pathlib import Path
p=Path(__file__).resolve().parent
records=[]
for filename,index in [('FINITE_BERNSTEIN_RESPONSE_FIXED_GEOMETRY.json',0),('UPDATED_FINITE_RESPONSE.json',1)]:
 raw=(p/filename).read_bytes()
 data=json.loads(raw,parse_float=str)
 row=data['rows'][index]
 kept={k:row[k] for k in ['plus_control','minus_control']}
 for side in ['plus','minus']:kept[side]={'coeffs':row[side]['coeffs']}
 fixture={'rows':[{}]*index+[kept]}
 (p/(filename+'.review_fixture.json')).write_text(json.dumps(fixture,separators=(',',':')),encoding='utf-8')
 records.append({'source':filename,'row':index,'fixture':filename+'.review_fixture.json'})
print(json.dumps(records))
