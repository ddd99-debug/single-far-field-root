from pathlib import Path
import json,hashlib
O=Path(__file__).resolve().parent
if not str(O).startswith('\\\\?\\'):O=Path('\\\\?\\'+str(O))
D=O/'independent_retained';a=D/'author_TRACE_POST_P512_01.json';b=D/'RETAINED_TRACE_02.json'
x=json.loads(a.read_text());y=json.loads(b.read_text())
assert x['records']==y['records']
for k in ['scope','dyadic_bits','cells','jet_order','rho']:assert x[k]==y[k],k
out={'scope':'Independent complete retained final endpoint wall replay, both 512-cell walls at P512','all_mathematical_records_identical':True,'author_sha256':hashlib.sha256(a.read_bytes()).hexdigest(),'independent_sha256':hashlib.sha256(b.read_bytes()).hexdigest(),'differences':{k:[x.get(k),y.get(k)] for k in set(x)|set(y) if x.get(k)!=y.get(k)},'source':'independent_retained/RETAINED_reproduce_wall.py','stdout':'independent_retained/wall2_stdout.log','stderr':'independent_retained/wall2_stderr.log'}
(O/'RETAINED_RERUN_REVIEW.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
