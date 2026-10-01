from pathlib import Path
from datetime import datetime, timezone
import re, hashlib, difflib, json, os
home=Path(__file__).resolve().parent
base=home.parents[1]/'.runtime/c018_native_lead_001/generation/staged_continuation/continuation_095'
if os.name=='nt': base=Path('\\\\?\\'+str(base.resolve()))
raw=(base/'input/frozen_candidate/SUBMITTED_PROOF_REQ1.md').read_bytes()
source=(base/'phase089/reproducibility/original_certificates/seed_interval_original.py').read_bytes()
fences=list(re.finditer(rb'```python\n(.*?)\n```',raw,re.S))
assert fences
body=fences[0].group(1)
full_body=body+b'\n'
sha=lambda b:hashlib.sha256(b).hexdigest()
record={'observed_utc':datetime.now(timezone.utc).isoformat(),'proof_sha256':sha(raw),'fence_count':len(fences),
 'frozen_content_line_start':raw[:fences[0].start(1)].count(b'\n')+1,
 'extracted_without_terminating_LF':{'bytes':len(body),'sha256':sha(body),'matches_file':body==source},
 'exact_content_with_terminating_LF':{'bytes':len(full_body),'sha256':sha(full_body),'matches_file':full_body==source},
 'copied_source':{'bytes':len(source),'sha256':sha(source)},
 'differences_if_not_exact':list(difflib.unified_diff(full_body.decode().splitlines(True),source.decode().splitlines(True))) if full_body!=source else []}
(home/'ROOT_CERTIFICATE_SOURCE_BYTES.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,indent=2))
