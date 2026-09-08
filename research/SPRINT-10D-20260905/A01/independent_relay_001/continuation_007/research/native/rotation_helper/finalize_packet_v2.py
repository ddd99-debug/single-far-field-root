"""Preserve the failed audit and distinguish text hashes from byte hashes."""
from pathlib import Path
import hashlib
import json

base = Path(__file__).resolve().parent
workspace = Path.cwd().resolve()
allowed = (workspace/'results/relay001/main/continuation_007/stress_helper').resolve()
rows = json.loads((base/'STRESS_FROZEN_BASELINE.json').read_text(encoding='utf-8-sig'))
def byte_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def text_hash(path):
    return hashlib.sha256(path.read_text(encoding='utf-8').encode('utf-8')).hexdigest()
changed, missing = [], []
for row in rows:
    p = Path(row['Path']).resolve()
    p.relative_to(allowed)
    if not p.is_file():
        missing.append(str(p))
    elif byte_hash(p) != row['Hash'].lower():
        changed.append(str(p))
v1 = json.loads((base/'assembly_audit.json').read_text(encoding='utf-8'))
v1_checks = {
    'statement.md': text_hash(base/'statement.md') == v1['statement_sha256'],
    'proof_body.md': text_hash(base/'proof_body.md') == v1['proof_body_sha256'],
    'blueprint.md': text_hash(base/'blueprint.md') == v1['blueprint_sha256'],
}
report = {'stress_files_checked': len(rows), 'stress_changed': changed,
          'stress_missing': missing, 'v1_normalized_text_checks': v1_checks,
          'previous_failed_check': 'FROZEN_CHECK.json compared normalized-text assembly hashes against Windows CRLF bytes; no content change',
          'frozen_pass': not changed and not missing and all(v1_checks.values())}
(base/'FROZEN_CHECK_REPAIRED.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
assert report['frozen_pass']
files = {}
for name in ['statement.md','proof_body.md','blueprint.md','statement_v2.md','blueprint_v2.md','PARENT_FREQUENCY_FOUNDATION.md','proof_extensions_v2.md']:
    p = base/name
    raw = p.read_bytes()
    files[name] = {'file_byte_sha256': byte_hash(p),
                   'normalized_read_text_utf8_sha256': text_hash(p),
                   'byte_length': len(raw), 'crlf_pairs': raw.count(b'\r\n')}
audit = {'explanation': 'Assembly scripts hash in-memory read_text-normalized LF text. Windows write_text emits CRLF; this changes file-byte hashes without changing mathematical content. Original assembly audits remain preserved.',
         'files': files, 'proof_files_now_frozen': True}
(base/'FILE_HASH_AUDIT.json').write_text(json.dumps(audit, indent=2)+'\n', encoding='utf-8')
lines = []
for p in sorted(base.rglob('*')):
    if p.is_file() and p.name != 'CHECKSUMS.sha256':
        lines.append(f'{byte_hash(p)}  {p.relative_to(base).as_posix()}')
(base/'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n', encoding='utf-8')
print(json.dumps({'frozen_check': report, 'blueprint_v2_hashes': files['blueprint_v2.md']}, indent=2))
