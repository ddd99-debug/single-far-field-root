from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
root=Path.cwd().resolve()
lane=root/'results/relay001/main/continuation_005'
out=lane/'FROZEN_BASELINE.json'
if out.exists():
    raise SystemExit('Baseline already exists; do not recapture')
paths=set()
for parent in [root/'data/relay001',root/'results/relay001/main',root/'downloads']:
    if parent.exists():
        paths.update(p for p in parent.rglob('*') if p.is_file() and not p.is_relative_to(lane))
rows=[{'path':p.relative_to(root).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(paths)]
out.write_text(json.dumps({'captured_at_utc':datetime.now(timezone.utc).isoformat(),'scope':'All prior relay data/results and all workspace downloads; current lane and native memory excluded','files':rows},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'prior_files_captured':len(rows)}))
