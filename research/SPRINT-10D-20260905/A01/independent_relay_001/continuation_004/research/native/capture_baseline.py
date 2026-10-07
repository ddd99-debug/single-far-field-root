from pathlib import Path
import hashlib,json
from datetime import datetime,timezone
root=Path.cwd().resolve()
lane=root/'results/relay001/main/continuation_004'
lane.mkdir(parents=True,exist_ok=True)
out=lane/'FROZEN_BASELINE.json'
if out.exists():
    raise SystemExit('Existing baseline is frozen; do not recapture.')
paths=[]
for parent in [root/'data/relay001',root/'results/relay001/main',root/'downloads/relay001']:
    if parent.exists():
        paths += [p for p in parent.rglob('*') if p.is_file() and not p.is_relative_to(lane)]
rows=[{'path':p.relative_to(root).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(set(paths))]
out.write_text(json.dumps({'captured_at_utc':datetime.now(timezone.utc).isoformat(),'scope':'Prior relay data/results/downloads; current lane and native memory excluded','files':rows},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'prior_files_captured':len(rows)}))
