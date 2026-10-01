"""Bounded v002-to-v003 hash/diff recheck, read-only except own R1 outputs."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, difflib, os
root=Path.cwd()
if os.name=='nt' and not str(root).startswith('\\\\?\\'): root=Path('\\\\?\\'+str(root))
o=root/'staged_continuation/continuation_095/phase089'
old=o/'review_freeze/v002'; new=o/'review_freeze/v003'; out=o/'reviews/R1'
sha=lambda b:hashlib.sha256(b).hexdigest()
binding=json.loads((new/'INPUT_BINDING.json').read_text())
checks=[]; changes=[]; diffs=[]
for entry in binding['files']:
    name=entry['path']; b=(new/name).read_bytes(); a=(old/name).read_bytes() if (old/name).exists() else None
    checks.append(dict(path=name,sha256=sha(b),bytes=len(b),hash_match=sha(b)==entry['sha256'],size_match=len(b)==entry['bytes']))
    if a!=b:
        changes.append(dict(path=name,old_sha256=sha(a) if a is not None else None,new_sha256=sha(b),old_bytes=len(a) if a is not None else None,new_bytes=len(b)))
        if name.endswith(('.tex','.md','.csv','.diff','.py')):
            d=''.join(difflib.unified_diff(a.decode('utf-8-sig').splitlines(True) if a is not None else [],b.decode('utf-8-sig').splitlines(True),fromfile='v002/'+name,tofile='v003/'+name))
            diffs.append(d)
data=dict(utc=datetime.now(timezone.utc).isoformat(),binding_sha256=sha((new/'INPUT_BINDING.json').read_bytes()),
          checks=checks,changes=changes,limitation='Hashes and exact textual comparison; no new build or arithmetic replay.')
(out/'V003_BINDING_CHECK.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
(out/'V002_TO_V003.diff').write_text(''.join(diffs),encoding='utf-8')
print(json.dumps(dict(utc=data['utc'],binding_sha256=data['binding_sha256'],files=len(checks),failures=[x for x in checks if not x['hash_match'] or not x['size_match']],changes=changes),indent=2))
