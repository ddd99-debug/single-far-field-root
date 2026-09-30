"""Compare physical certificate reruns, separating runtime/provenance fields."""
from pathlib import Path
import json,hashlib
P0=Path(__file__).resolve().parents[2]
P=Path('\\\\?\\'+str(P0)) if not str(P0).startswith('\\\\?\\') else P0
O=P/'reviews'/'ANALYSIS'
specs=[('A1/DERIVATIVE_SOURCE_CERTIFICATE.json','independent_derivative/phase_083/tasks/A1/DERIVATIVE_SOURCE_CERTIFICATE.json'),('A2/ALL_ANGLE_NORMS_EXTENDED.json','independent_five/ALL_ANGLE_NORMS.json'),('A1/OPTICAL_CONSISTENCY.json','independent_a1/A1/OPTICAL_CONSISTENCY.json')]
report=[]
for author,rerun in specs:
 a=P/'tasks'/author;b=O/rerun
 aa=json.loads(a.read_text());bb=json.loads(b.read_text())
 differences=[k for k in aa if aa[k]!=bb.get(k)]
 math_equal=all(aa[k]==bb.get(k) for k in aa if k not in ['elapsed_seconds','input_sha256'])
 binding_equal=sorted(aa.get('input_sha256',{}).values())==sorted(bb.get('input_sha256',{}).values())
 assert math_equal and binding_equal
 report.append({'author':author,'rerun':rerun,'byte_identical':a.read_bytes()==b.read_bytes(),'differences':differences,'mathematical_records_identical':math_equal,'input_hashes_identical':binding_equal,'author_sha256':hashlib.sha256(a.read_bytes()).hexdigest(),'rerun_sha256':hashlib.sha256(b.read_bytes()).hexdigest()})
(O/'COMPLETED_RERUNS.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
