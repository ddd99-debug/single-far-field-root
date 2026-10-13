"""Operational byte/version inventory only; no mathematical computation or Git writes."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

STAGE = Path(__file__).resolve().parent.parent
OPS = Path('/home/ddd/src/Pharos/runtime/ops/20261013T065420Z')
REPO = 'https://github.com/ddd99-debug/single-far-field-root'
status = json.loads((STAGE / 'delivery/STATUS.json').read_text())
published = {}
for receipt in sorted(OPS.glob('*REMOTE_READBACK.json')):
    obj = json.loads(receipt.read_text())
    if not obj.get('all_paths_readback'):
        continue
    for entry in obj.get('files', []):
        if not entry.get('remote_bytes_equal') or not entry.get('path_bound'):
            continue
        path = entry['path']
        if '/stage/' not in path:
            continue
        relative = path.split('/stage/', 1)[1]
        published[(relative, entry['sha256'])] = {
            'commit': obj['payload_commit'], 'remote_path': path,
            'url': REPO + '/blob/' + obj['payload_commit'] + '/' + path,
            'receipt_file': receipt.name,
            'remote_bytes_equal': True, 'path_bound': True,
        }

excluded = {'FULL_STAGE_OBJECT_INDEX.json', 'CHECKSUMS.sha256'}
rows = []
for path in sorted(STAGE.rglob('*')):
    if not path.is_file() or path.is_symlink():
        continue
    rel = str(path.relative_to(STAGE))
    if rel in excluded or path.name.endswith('.tmp'):
        continue
    data = path.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    public = published.get((rel, sha))
    role = rel.split('/', 1)[0]
    row = {'path': rel, 'bytes': len(data), 'sha256': sha, 'role': role,
           'publication': public,
           'exact_path_version_unuploaded_at_snapshot': public is None}
    if rel in {'author/STATEMENT.md', 'author/PROOF.md',
               'delivery/STATEMENT.md', 'delivery/PROOF.md'}:
        row['native_status'] = status['native_status']
        row['fact_id'] = status.get('native_fact_id')
        row['binding'] = status.get('main_acceptance_binding')
    elif role in {'independent', 'math-main', 'comparison'}:
        row['evidence_status'] = 'advice_or_review_evidence; not a separate accepted fact'
    rows.append(row)

obj = {'stage': '20261013T065420Z',
       'snapshot_utc': datetime.now(timezone.utc).isoformat(),
       'native_status': status['native_status'],
       'native_fact_id': status.get('native_fact_id'),
       'exclusions_for_nonrecursive_hashing': sorted(excluded),
       'scope': 'Every existing stage file at this instant; later stop/archive files belong to ops final index.',
       'publication_basis': 'Exact current local hash and logical path matched to authenticated ops receipt; main made no Git writes.',
       'objects': rows,
       'unuploaded_exact_path_versions': [r['path'] for r in rows if r['publication'] is None]}
(STAGE / 'FULL_STAGE_OBJECT_INDEX.json').write_text(json.dumps(obj, indent=2) + '\n')
checks = ''.join(r['sha256'] + '  ' + r['path'] + '\n' for r in rows)
index_hash = hashlib.sha256((STAGE / 'FULL_STAGE_OBJECT_INDEX.json').read_bytes()).hexdigest()
(STAGE / 'CHECKSUMS.sha256').write_text(checks + index_hash + '  FULL_STAGE_OBJECT_INDEX.json\n')
print(json.dumps({'objects': len(rows), 'unuploaded_exact_versions': len(obj['unuploaded_exact_path_versions']),
                  'native_status': status['native_status'], 'snapshot': obj['snapshot_utc']}))
