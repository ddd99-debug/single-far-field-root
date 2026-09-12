from pathlib import Path
import json,contextlib,io
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
ns={'__file__':str(p/'core.py'),'__name__':'core_for_cone'}
log=io.StringIO()
with contextlib.redirect_stdout(log):exec(compile((p/'core.py').read_bytes(),str(p/'core.py'),'exec'),ns)
R,C,D=ns['R'],ns['C'],ns['D'];a=ns['a']
angle=json.loads((p/'angle.json').read_bytes());rows=[]
for row in angle['rows']:
 def norm2(v):return R(*v['re']).sq()+R(*v['im']).sq()
 ratio2=(R(5)*a/R(4)).sq()*norm2(row['w'])/norm2(row['r'])
 assert ratio2.lo>D('0.000001')
 rows.append({'crossing_sign':row['sign'],'required_epsilon_squared':ratio2.ser(),'required_epsilon_greater_than_0.001':True})
out={'scope':'Natural angular/radial tradeoff from the actual positive weighted-moment bound still misses both affine crossings before the proven Sobolev barrier. Not a maximal holomorphic-domain assertion.','rows':rows,'all_assertions_passed':True}
(p/'cone.json').write_bytes(json.dumps(out,indent=2).encode())
(p/'cone.log').write_bytes(log.getvalue().encode())
print(json.dumps(out,indent=2))
