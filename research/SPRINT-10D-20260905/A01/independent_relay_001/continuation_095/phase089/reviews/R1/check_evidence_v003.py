"""R1 source/output equality checks only; no arithmetic or scattering replay."""
from pathlib import Path
from datetime import datetime, timezone
import re, json, hashlib, difflib, os

root=Path.cwd()
if os.name=='nt' and not str(root).startswith('\\\\?\\'):
    root=Path('\\\\?\\'+str(root))
base=root/'staged_continuation/continuation_095'
out=base/'phase089/reviews/R1'
f=base/'phase089/review_freeze/v003'
p=base/'input/frozen_candidate/SUBMITTED_PROOF_REQ1.md'
c=base/'input/c094_audit'
r=f/'expert_packet/reproducibility'
sha=lambda b:hashlib.sha256(b).hexdigest()
text=p.read_text(encoding='utf-8')
blocks=re.findall(r'```python\n(.*?)```',text,re.S)
jblocks=re.findall(r'```json\n(.*?)```',text,re.S)
seed=(r/'original_certificates/seed_interval_original.py').read_bytes()
a=seed.decode().splitlines(True)
b=(r/'reproduction_001/seed_interval.py').read_text(encoding='utf-8').splitlines(True)
diff=''.join(difflib.unified_diff(a,b,fromfile='seed_interval_original.py',tofile='seed_interval.py'))
newcert=json.loads((r/'reproduction_001/CERT.json').read_text())
embedded=[json.loads(s) for s in jblocks]
oldradial=(c/'reviews/E_TERMINAL/radial_replay.py').read_bytes()
radial=(r/'reproduction_001/radial_replay.py').read_bytes()
receipts=json.loads((r/'REPLAY_RECEIPT.json').read_text())
receiptchecks=[]
for q in receipts:
    name=q['script']
    receiptchecks.append(dict(script=name,source_match=sha((r/'reproduction_001'/name).read_bytes())==q['script_sha256'],
      stdout_match=sha((r/'reproduction_001'/(name+'.stdout.txt')).read_bytes())==q['stdout_sha256'],
      stderr_match=sha((r/'reproduction_001'/(name+'.stderr.txt')).read_bytes())==q['stderr_sha256'],
      recorded_exit_code=q['exit_code']))
response=json.loads((base/'input/c093_evidence/resp1_structured.json').read_text(encoding='utf-8'))
statement=(base/'input/frozen_candidate/SUBMITTED_STATEMENT_REQ1.md').read_bytes()
indpath=c/'reviews/A_MATRIX/INDEPENDENT_CERTIFICATE.json'
ind=json.loads(indpath.read_text(encoding='utf-8'))
indsource=c/'reviews/A_MATRIX/independent_matrix_certificate.py'
data=dict(utc=datetime.now(timezone.utc).isoformat(),
  proof_sha256=sha(p.read_bytes()),seed_original_matches_first_embedded_python=seed==blocks[0].encode(),
  seed_extraction_difference=''.join(difflib.unified_diff(blocks[0].splitlines(True),seed.decode().splitlines(True),fromfile='P:first_python_fence',tofile='seed_interval_original.py')),
  seed_raw_fence_length=len(blocks[0].encode()),seed_file_length=len(seed),
  literal_fence_exact_equal=(r/'original_certificates/seed_interval_fence_exact.py').read_bytes()==blocks[0].encode(),
  declared_single_lf_relation=(r/'original_certificates/seed_interval_fence_exact.py').read_bytes()==seed+b'\n',
  complete_portable_diff_equal=diff==(r/'PORTABLE_HARNESS.diff').read_text(),
  seed_output_equal_embedded_json_indices=[i for i,x in enumerate(embedded) if x==newcert],
  radial_original_and_portable_equal=radial==(r/'original_certificates/radial_original.py').read_bytes(),
  radial_source_equal_c094_e=radial==oldradial,
  radial_output_all_fields_equal=json.loads((r/'reproduction_001/radial_replay.json').read_text())==json.loads((c/'reviews/E_TERMINAL/radial_replay.json').read_text()),
  receipts=receiptchecks,
  c093_response_sha256=sha((base/'input/c093_evidence/resp1_structured.json').read_bytes()),
  c093_returned_statement_exact_equal=response['statement'].encode()==statement,
  c093_limitation='Only exposed structured return and supplied return binding; no proof echo, raw HTTP, private verifier logs or verdict premise.',
  independent_certificate_sha256=sha(indpath.read_bytes()),
  independent_certificate_source_binding_equal=sha(indsource.read_bytes())==ind['source_sha256'],
  independent_certificate_dimensions=[dict(u=x['u'],rows=len(x['R_exact_decimal']),column_counts=sorted(set(map(len,x['R_exact_decimal'])))) for x in ind['preconditioners']],
  independent_candidate_dimensions=[dict(u=x['u'],rows=len(x['candidate_exact_decimal']),column_counts=sorted(set(map(len,x['candidate_exact_decimal'])))) for x in ind['endpoints']],
  limitation='All certificate JSON bytes parsed, source logic read, interval summaries inspected; rational arrays not independently recomputed. No numerical replay in R1.')
(out/'EVIDENCE_CHECKS_V003.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
print(json.dumps(data,indent=2))
