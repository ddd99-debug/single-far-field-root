from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

here = Path(__file__).resolve().parent
author = here.parent / 'shape_incidence_continuation'
pairs = {
    'AUTHOR_CANDIDATE_SNAPSHOT.md': 'COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md',
    'AUTHOR_RADIAL_SNAPSHOT.md': 'RADIAL_FIRST_ORDER_OBSTRUCTION.md',
    'AUTHOR_RADIAL_V2_SNAPSHOT.md': 'RADIAL_FIRST_ORDER_OBSTRUCTION_V2.md',
    'AUTHOR_TOPOLOGY_ADDENDUM_SNAPSHOT.md': 'FAR_FIELD_TOPOLOGY_ADDENDUM.md',
    'certify_complex_dipole_frozen.py': 'certify_complex_dipole.py',
    'AUTHOR_complex_dipole_certificate.json': 'complex_dipole_certificate.json',
}
bindings = []
for snapshot, original in pairs.items():
    data = (here / snapshot).read_bytes()
    original_data = (author / original).read_bytes()
    assert data == original_data, (snapshot, original)
    bindings.append({'snapshot': snapshot, 'author_path': str(author / original),
                     'byte_identical': True, 'sha256': sha256(data).hexdigest()})
certs = ['AUTHOR_complex_dipole_certificate.json', 'complex_dipole_certificate.json',
         'complex_dipole_certificate_frozen_replay.json']
assert len({(here / name).read_bytes() for name in certs}) == 1
files = []
for path in sorted(here.iterdir()):
    if path.is_file() and path.name != 'AUDIT_MANIFEST.json':
        data = path.read_bytes()
        files.append({'file': path.name, 'bytes': len(data), 'sha256': sha256(data).hexdigest()})
result = {
    'recorded_utc': datetime.now(timezone.utc).isoformat(),
    'role': 'independent hostile review; no native submission or verdict',
    'scope': 'complete first-order packet with radial V2 and far-field topology addendum',
    'identified_outstanding_substantive_gaps': 0,
    'both_replays_actual_exit_code': 0,
    'all_three_certificate_files_byte_identical': True,
    'source_snapshot_bindings': bindings,
    'files': files,
    'original_goal_solved': False,
    'nonlinear_equal_data_family_established': False,
    'formalization_performed': False,
}
destination = here / 'AUDIT_MANIFEST.json'
destination.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'status': 'PASS', 'bound_author_files': len(bindings),
                  'artifact_count': len(files),
                  'audit_sha256': sha256((here / 'AUDIT.md').read_bytes()).hexdigest(),
                  'manifest_sha256': sha256(destination.read_bytes()).hexdigest()}, indent=2))
