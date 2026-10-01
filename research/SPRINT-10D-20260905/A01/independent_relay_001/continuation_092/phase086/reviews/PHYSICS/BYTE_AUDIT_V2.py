import hashlib, json
from pathlib import Path

base=Path('staged_continuation/continuation_092/review_inputs')
marker=b'# Complete standalone analytic proof: uniform critical-norm physical remainder'
records=[]
suffixes=[]
for name in ('PROOF_V1.md','PROOF_V2.md'):
    raw=(base/name).read_bytes()
    count=raw.count(marker)
    assert count==1,(name,count)
    offset=raw.index(marker)
    suffix=raw[offset:]
    suffixes.append(suffix)
    records.append({'path':str(base/name),'file_sha256':hashlib.sha256(raw).hexdigest(),'appendix_marker_offset':offset,'appendix_bytes':len(suffix),'appendix_sha256':hashlib.sha256(suffix).hexdigest()})
out={'records':records,'C090_appendix_exact_byte_identity':suffixes[0]==suffixes[1]}
print(json.dumps(out,indent=2))
Path('staged_continuation/continuation_092/reviews/PHYSICS/BYTE_AUDIT_V2.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
