"""Capture or verify immutable prior inputs/results using only this workspace."""
from pathlib import Path
import hashlib, json, sys
root = Path.cwd().resolve()
lane = root / 'results/relay001/main/continuation_006'
baseline = lane / 'FROZEN_BASELINE.json'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
if sys.argv[1] == 'capture':
    if baseline.exists(): raise RuntimeError('Refusing to overwrite baseline')
    files = {}
    for folder in ('data/relay001', 'results/relay001/main', 'downloads'):
        base = root / folder
        if not base.exists(): continue
        for p in sorted(base.rglob('*')):
            if p.is_file() and not p.is_relative_to(lane):
                if not p.resolve().is_relative_to(root): raise RuntimeError(str(p))
                files[p.relative_to(root).as_posix()] = sha(p)
    baseline.write_text(json.dumps({'algorithm':'SHA256','files':files}, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({'prior_file_count':len(files),'baseline_sha256':sha(baseline)}))
elif sys.argv[1] == 'verify':
    old=json.loads(baseline.read_text(encoding='utf-8'))['files']
    bad=[n for n,h in old.items() if not (root/n).is_file() or sha(root/n)!=h]
    report={'prior_file_count':len(old),'unchanged_count':len(old)-len(bad),'changed_or_missing':bad,'baseline_sha256':sha(baseline)}
    (lane/'FROZEN_CHECK.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report))
    if bad: raise SystemExit(1)
else: raise SystemExit('capture or verify')
