from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
workspace=p
while workspace.name!='generation':workspace=workspace.parent
paths=['data/c018_original/C018_NATIVE_LEAD_001.md','results/c018_original/C018_NATIVE_LEAD_001/phase_075/COMMON_INPUT.md']
old='results/c018_original/C018_NATIVE_LEAD_001/phase_074/'
paths += [old+n for n in ['SUBMITTED_STATEMENT_REQ2.md','SUBMITTED_PROOF_REQ2.md','resp2_structured.json','updated_finite_response.py','UPDATED_FINITE_RESPONSE.json','UPDATED_FINITE_RESPONSE.json.review_fixture.json','updated_whole_trace_certificate.py','UPDATED_WHOLE_TRACE_CERTIFICATE.json','finite_all_angle_norms_certificate.py','finite_bernstein_response_fixed_geometry.py','FINITE_BERNSTEIN_RESPONSE_FIXED_GEOMETRY.json','REPRO.md']]
records=[]
for rel in paths:
 f=workspace/rel
 records.append({'path':rel,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'bytes':f.stat().st_size})
(p/'LOCAL_DEPENDENCIES.json').write_text(json.dumps({'scope':'Read-only original/common inputs and exact old proofs/code/data read or consumed; prior verifier report only historical audit evidence','records':records},indent=2),encoding='utf-8')
rows=[]
for f in sorted(p.rglob('*')):
 if not f.is_file() or '__pycache__' in f.parts or f.name=='CHECKSUMS.sha256':continue
 rows.append(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.relative_to(p).as_posix())
(p/'CHECKSUMS.sha256').write_text('\n'.join(rows)+'\n',encoding='utf-8')
print('manifest_files',len(rows))
