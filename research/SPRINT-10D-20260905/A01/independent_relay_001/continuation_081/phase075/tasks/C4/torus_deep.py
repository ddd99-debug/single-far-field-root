import json,time
from pathlib import Path
out=Path(__file__).parent
source=(out/'torus_scan_stdlib.py').read_text().replace('.65*a','.4*a')
(out/'torus_deep_source.py').write_text(source)
ns={'__name__':'torus_deep_source','__file__':str(out/'torus_deep_source.py')}
exec(compile(source,str(out/'torus_deep_source.py'),'exec'),ns)
results=[]
for eps in [.15,.35,.5]:
 for np_,nt in [(32,12),(48,16),(64,20)]:
  args=(3.,.8,eps,.7,np_,nt);start=time.time()
  try:r=ns['run'](*args);r.update(seconds=time.time()-start,source_ratio=.4)
  except Exception as e:r=dict(case=args,error=repr(e))
  results.append(r);print(json.dumps(r),flush=True)
  (out/'torus_deep.json').write_text(json.dumps(results,indent=2))
