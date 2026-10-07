"""Read-only frozen-input audit, then helper-owned checksums; stdlib only."""
from pathlib import Path
import hashlib
import json

base = Path(__file__).resolve().parent
workspace = Path.cwd().resolve()
allowed = (workspace/'results/relay001/main/continuation_007/stress_helper').resolve()
rows = json.loads((base/'STRESS_FROZEN_BASELINE.json').read_text(encoding='utf-8-sig'))
changed, missing = [], []
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
for row in rows:
    p = Path(row['Path']).resolve()
    p.relative_to(allowed)
    if not p.is_file():
        missing.append(str(p))
    elif digest(p) != row['Hash'].lower():
        changed.append(str(p))
v1 = json.loads((base/'assembly_audit.json').read_text(encoding='utf-8'))
v1_checks = {
    'statement.md': digest(base/'statement.md') == v1['statement_sha256'],
    'proof_body.md': digest(base/'proof_body.md') == v1['proof_body_sha256'],
    'blueprint.md': digest(base/'blueprint.md') == v1['blueprint_sha256'],
}
report = {'stress_files_checked': len(rows), 'stress_changed': changed,
          'stress_missing': missing, 'v1_checks': v1_checks,
          'frozen_pass': not changed and not missing and all(v1_checks.values())}
(base/'FROZEN_CHECK.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
assert report['frozen_pass']
lines = []
for p in sorted(base.rglob('*')):
    if p.is_file() and p.name != 'CHECKSUMS.sha256':
        lines.append(f'{digest(p)}  {p.relative_to(base).as_posix()}')
(base/'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n', encoding='utf-8')
print(json.dumps(report, indent=2))
