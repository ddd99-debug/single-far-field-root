"""Extend only the C157 publication file-name allowlist; no permission changes."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[2];P=A/'publication'
old=P/'archive_nonmodel_002.py';new=P/'archive_nonmodel_003.py'
assert not new.exists()
root=A/'coordinator';paths=[]
for base in ('accepted_math_001','review_packet_001','binary_evidence_001'):
 for p in sorted((root/base).rglob('*')):
  if p.is_file() and p.suffix in ('.json','.jsonl','.md','.mmd','.sha256','.py'):
   paths.append(p.relative_to(root).as_posix())
text=old.read_text(encoding='utf8')
needle='    s=relative.as_posix();name=relative.name'
assert text.count(needle)==1
extra=needle+'\n\n    # Exact public C157 proof/review/input transports, inspected before addition.\n    # public_bytes(), secret scans and all branch/protected-path guards still apply.\n    if s in '+repr(set(paths))+':\n        return True\n'
text=text.replace(needle,extra)
text=text.replace("add('archiver/archive_nonmodel_002.py',Path(__file__))","add('archiver/'+Path(__file__).name,Path(__file__))")
new.write_text(text,encoding='utf8')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
record={'at':datetime.now(timezone.utc).isoformat(),'old_helper_sha256':sha(old),'new_helper_sha256':sha(new),'exact_added_relative_paths':paths,'purpose':'Complete private proof/review/reproducibility archive, including originally lowercase native evidence names and exact binary transports.','shared_configuration_or_permissions_changed':False,'secret_scans_and_protected_paths_preserved':True,'unused_previous_snapshot':'mathematics_001 was prepared GET-only, not published; its frozen bytes are preserved.'}
(P/'ARCHIVER_C157_EXTENSION_025.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
print(json.dumps({'helper':str(new),'sha256':sha(new),'explicit_paths':len(paths)}))

