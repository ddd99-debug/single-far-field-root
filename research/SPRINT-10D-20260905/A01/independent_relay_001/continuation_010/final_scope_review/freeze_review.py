from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

root = Path(__file__).resolve().parent
target = root / 'FREEZE_MANIFEST.json'
if target.exists():
    raise SystemExit('Refusing to overwrite an existing freeze manifest')
files = []
for path in sorted(root.rglob('*')):
    if path.is_file() and path != target:
        raw = path.read_bytes()
        files.append({'path': path.relative_to(root).as_posix(), 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()})
data = {'utc': datetime.now(timezone.utc).isoformat(), 'scope': 'Bounded final scope review; no Git, CI, publication or original Goal completion asserted', 'self_excluded': 'FREEZE_MANIFEST.json', 'files': files}
target.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'files': len(files), 'manifest_sha256': hashlib.sha256(target.read_bytes()).hexdigest(), 'report_sha256': hashlib.sha256((root / 'REPORT.md').read_bytes()).hexdigest()}))
