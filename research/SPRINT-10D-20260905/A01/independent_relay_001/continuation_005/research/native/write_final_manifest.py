from pathlib import Path
import hashlib
import json
lane = Path('results/relay001/main/continuation_005').resolve()
manifest = lane/'CHECKSUMS.sha256'
paths = sorted(p for p in lane.rglob('*') if p.is_file() and p!=manifest)
rows = [(hashlib.sha256(p.read_bytes()).hexdigest(),p.relative_to(lane).as_posix()) for p in paths]
manifest.write_bytes(('\n'.join(h+'  '+p for h,p in rows)+'\n').encode('utf-8'))
bad = [p for h,p in rows if hashlib.sha256((lane/p).read_bytes()).hexdigest()!=h]
if bad:
    raise SystemExit('Manifest validation failed: '+repr(bad))
print(json.dumps({'manifest_entries':len(rows),'validated_entries':len(rows),'manifest_sha256':hashlib.sha256(manifest.read_bytes()).hexdigest(),'files_changed_during_validation':bad},indent=2))
