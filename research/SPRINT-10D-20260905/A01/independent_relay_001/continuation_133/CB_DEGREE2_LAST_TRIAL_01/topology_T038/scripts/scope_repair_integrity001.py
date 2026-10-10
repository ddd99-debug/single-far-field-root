from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

base=Path(__file__).resolve().parents[1]
root=base.parents[2]
def sha(p): return sha256(p.read_bytes()).hexdigest()
def js(p): return json.loads(p.read_text(encoding='utf-8-sig'))
out=[]
for name,expected in [('review_packet001','3ff93f2136c9726e34cdfe98425619204014f3b1627ec23940df0e68527d32f3'),('review_packet002','3acf32deeded4e531084e61ef256c47343a0078fe1cdcc9b3f7e9caa103442b1')]:
    p=base/name
    assert sha(p/'CHECKSUMS.sha256')==expected
    n=0
    for line in (p/'CHECKSUMS.sha256').read_text().splitlines():
        digest,rel=line.split('  ',1)
        assert sha(p/rel)==digest,(name,rel)
        n+=1
    out.append({'packet':name,'entries_verified':n,'checksums_sha256':expected})
assert sha(base/'FAMILY_FREEZE.json')=='500d276383560727d92a3054051081084eddebe8529a1b254d09fee9a47c4009'
for role,digest in [('R1','dea6a180a8a258018ddac1b99902cd03c02d7a279c9a6192a31a3af4137fc4bd'),('R2','fdea21e7b89f8e12c0e04651f79f52f61bee1715bde00ff9da9457277e04420b')]:
    assert sha(base/'reviewers'/role/'INITIAL_REPORT.md')==digest
old=root/'data/c018_topology/T038.refs/supplemental_old_family_binding_001'
old_records=[]
for rec in js(old/'SOURCE_BINDING.json')['files']:
    p=old/'authors/A'/Path(rec['original_repository_path']).name
    assert sha(p)==rec['sha256']
    assert p.stat().st_size==rec['bytes']
    old_records.append({'path':p.relative_to(root).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size,'semantic_read':'FULL in1dfdfc/585522, hashing separate'})
dep=js(old/'authors/A/DEPENDENCY_BINDING.json')
assert dep[0]['sha256']==sha(base/'review_packet001/old/P2_COMPLETE_WALL.md')
assert dep[1]['sha256']==sha(base/'review_packet001/old/P3_UNIFORM_ASYMPTOTIC.md')
result={'at':datetime.now(timezone.utc).isoformat(),'packets':out,'old_instance_source':old_records,'old_B007_equals_complete_P2':True,'old_C008_equals_complete_P3':True,'packet001_family_initial_reports_unchanged':True,'new_reviews_pending':True,'mathematical_verdict_from_hashes':False}
dest=base/'INTEGRITY_READBACK_002.json'
with dest.open('x',encoding='utf-8',newline='\n') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps(result,indent=2))
