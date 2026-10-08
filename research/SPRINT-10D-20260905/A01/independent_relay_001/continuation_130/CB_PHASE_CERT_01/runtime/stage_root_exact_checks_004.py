from pathlib import Path
import hashlib,json
B=Path(__file__).resolve().parents[1]
G=B.parents[1]/'continuation_097/native/generation'
dest=G/'data/c018_topology/T035.refs/ROOT_EXACT_CHECKS_003';assert not dest.exists();dest.mkdir()
rows=[]
for name in ['strict_neumann_checks_001.py','STRICT_NEUMANN_CHECKS_001.json']:
    raw=(B/'math'/name).read_bytes();(dest/name).write_bytes(raw);rows.append({'name':name,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()})
(dest/'BINDING.json').write_text(json.dumps({'purpose':'actual two fixed-argument exact rational checks for a conditional outgoing-series tail; NOT Theta sign','root_author_only':True,'files':rows,'not_a_mathematical_acceptance':True},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'staged':str(dest),'files':rows}))
