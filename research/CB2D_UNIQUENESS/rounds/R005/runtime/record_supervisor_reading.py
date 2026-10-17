from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

R = Path(__file__).resolve().parent
G = R / 'native/generation'
refs = G / 'data/cb2d/CB2D-R001-20261016.refs'
paths = [
    'R002/results/math/M_GLOBAL_LOG_LIFT_004.md',
    'R003/results/math/M_MIXED_COLLAR_004.md',
    'R003/results/math/M_CORNER_ORIENTATION_005_v2.md',
    'R003/results/math/M_ANGULAR_ARRIVALS_001.md',
    'R003/results/math/M_HARMONIC_DEFECT_006.md',
    'R004/results/lanes/B/LOCALIZED_ANGULAR_ACTION_003.md',
    'R004/results/lanes/R004_A_SOURCE_CONSTANT/LOCAL_SOURCE_CHART_003.md',
    'R004/results/math/M_ACTUAL_MODAL_OFFSET_001_v2.md',
    'R004/results/reviews/source_affine/frozen/M002_v2.md',
]
now = datetime.now(timezone.utc).isoformat()
records = []
for p in paths:
    b = (refs / p).read_bytes()
    records.append({'path': p, 'sha256': hashlib.sha256(b).hexdigest(),
                    'bytes': len(b), 'reading_scope': 'full body returned and read',
                    'recorded_at_utc': now,
                    'note': 'Recorded after reading; this is not a fabricated per-read timestamp.'})
out = {
    'round': 'R005', 'reader': 'outer supervisor/root', 'records': records,
    'current_native_author_read': {
        'path': 'results/cb2d/CB2D-R001-20261016/lanes/A/MIXED_BOUNDARY_SYMBOL_001.md',
        'reading_scope': 'full draft read; no independent acceptance',
        'sha256': hashlib.sha256((G/'results/cb2d/CB2D-R001-20261016/lanes/A/MIXED_BOUNDARY_SYMBOL_001.md').read_bytes()).hexdigest(),
    },
    'non_bearing_web_scope_screen': {
        'request_preservation': 'POST_CALL_RECORD; original raw response was not separately persisted',
        'request': {'search_query': [
            {'q': 'sound soft obstacle uniqueness single incident plane wave nested obstacles annulus eigenvalue monotonicity theorem'},
            {'q': 'inverse obstacle scattering single incident plane wave nested obstacles finite negative eigenvalues far field monotonicity'}
        ], 'response_length': 'long'},
        'outcome': 'Search-level scope screen only. No theorem imported and no physical auxiliary illumination attempted. Far-field-operator methods requiring incident superpositions do not directly provide the requested single-original-source arrow.',
        'primary_result_urls': [
            'https://publikationen.bibliothek.kit.edu/1000123682/87679145',
            'https://arxiv.org/abs/1912.05139'
        ],
        'full_paper_read': False,
    },
    'setup_notes': [
        'First preflight failed at Windows default decoding of UTF-8 Goal JSON; corrected before branch creation.',
        'Second preflight created the new R005 branch, then detected LF-to-CRLF checkout differences only in new R005 task files. Observed variants and exact Git-byte restoration are preserved in CHECKOUT_BYTE_RESOLUTION.json; no branch or T0 reset.',
        'Three supervisor path reads failed because the requested filename/path did not exist; actual paths were located with rg and the correct complete bodies were subsequently read. Failed reads are not counted as proof reading.',
        'The final runner includes the doctor block added after preparatory adapter provenance. Its executed current bytes are hashed separately below; the earlier preparation receipt is not overwritten.'
    ],
    'current_runner_sha256': hashlib.sha256((R/'run_native_resume.py').read_bytes()).hexdigest(),
    'runner_hash_recorded_at_utc': now,
}
(R/'SUPERVISOR_READING_AND_SCOPE.json').write_text(json.dumps(out, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print(json.dumps({'recorded_at_utc': now, 'full_bodies': len(records), 'current_runner_sha256': out['current_runner_sha256']}))
