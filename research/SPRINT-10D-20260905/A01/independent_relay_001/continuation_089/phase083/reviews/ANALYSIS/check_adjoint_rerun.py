from pathlib import Path
import json,hashlib
O=Path(__file__).resolve().parent
if not str(O).startswith('\\\\?\\'):O=Path('\\\\?\\'+str(O))
D=O/'independent_a3';a=D/'author_ADJOINT_CERTIFICATE.json';b=D/'ADJOINT_CERTIFICATE.json'
x=json.loads(a.read_text());y=json.loads(b.read_text());diff=[k for k in x if x[k]!=y.get(k)]
assert diff==['elapsed'],diff
assert {k:v for k,v in x.items() if k!='elapsed'}=={k:v for k,v in y.items() if k!='elapsed'}
out={'scope':'Complete independent A3 wall/adjoint source replay on both 512-cell walls','all_mathematical_fields_identical':True,'differing_fields':diff,'author_elapsed':x['elapsed'],'independent_elapsed':y['elapsed'],'author_sha256':hashlib.sha256(a.read_bytes()).hexdigest(),'independent_sha256':hashlib.sha256(b.read_bytes()).hexdigest(),'source':'independent_a3/adjoint_certificate.py','stdout':'independent_a3/adjoint_stdout.log','stderr':'independent_a3/adjoint_stderr.log'}
(O/'ADJOINT_RERUN_REVIEW.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
