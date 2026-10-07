"""Bind and freeze this scope review; reads sources, writes only this directory."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

OUT = Path(__file__).resolve().parent
RELAY = OUT.parent.parent
assert OUT.name == 'm55_scope_review' and OUT.parent.name == 'continuation_009'

def digest(data):
    return hashlib.sha256(data).hexdigest()

def normalized(data):
    return data.decode('utf-8-sig').replace('\r\n', '\n').strip()

def info(path):
    raw = path.read_bytes()
    return {'bytes': len(raw), 'sha256': digest(raw)}

def save(name, value):
    target = OUT / name
    assert target.parent.resolve() == OUT
    assert not target.exists(), f'Preserve existing file: {target}'
    target.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')

when = datetime.now(timezone.utc).isoformat()
observed = json.loads((OUT / 'OBSERVED_INPUTS.json').read_text(encoding='utf-8-sig'))
checks = []
sources = []
for record in observed['records']:
    source = RELAY / record['source']
    snapshot = OUT / record['snapshot']
    source_raw, snapshot_raw = source.read_bytes(), snapshot.read_bytes()
    ok = (source_raw == snapshot_raw and digest(source_raw) == record['sha256']
          and len(source_raw) == record['bytes'])
    checks.append({'check': 'Exact observed input still preserved: ' + record['source'], 'passed': ok})
    sources.append({'source': record['source'], **info(source), 'role': 'Complete observed M55 input'})

proof = normalized((OUT / 'M55_proof.md').read_bytes())
included = [
    ('continuation_009/borel_actual_instance/PROOF.md', 'complete canonical application, independently read'),
    ('continuation_009/borel_actual_instance/observed_native_BOREL_FLAT_FAMILY.md', 'complete Borel proof, independently read'),
    ('.runtime/generation/results/relay001/continuation_009_third_pass/SPECTRAL_REPAIR_ATTACK.md', 'complete spectral/kernel/dilation proof, independently read'),
    ('.runtime/generation/results/relay001/continuation_009_third_pass/CAUCHY_REALIZATION_BOUNDARY.md', 'complete Cauchy proof, independently read'),
    ('continuation_009/borel_actual_instance/PRIMARY_SOURCE_APPLICABILITY.md', 'complete primary applicability bridge, independently read'),
    ('continuation_008/verification/M48_finite_order_realization_and_entire_space_countertests/proof.md', 'complete earlier carrying packet included; not fully re-audited or numerically replayed here'),
    ('continuation_008/third_order_attack/FINITE_ORDER_REALIZATION.md', 'complete prior fixed-prefix source, read in preceding review'),
    ('continuation_008/third_order_attack/PROOF.md', 'complete prior third-order source'),
    ('continuation_008/curved_incident_test/PROOF.md', 'complete fixed M47 source, read previously'),
    ('continuation_006/shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md', 'complete canonical first-order source, author participation disclosed'),
]
for relative, role in included:
    path = RELAY / relative
    raw = path.read_bytes()
    present = normalized(raw) in proof
    checks.append({'check': 'Complete normalized source included in M55: ' + relative, 'passed': present})
    sources.append({'source': relative, **info(path), 'role': role,
                    'full_normalized_text_in_M55': present})

for relative, sha, role in [
    ('.runtime/generation/data/relay001/continuation_009_third_pass.refs/borel/2110.05393v2.pdf',
     'f13763dad51aaf9b68cc5349ff0448f9d9ea2e6ce8a1d343994f4a661cec97e4',
     'Private primary PDF bound by hash; not copied into review'),
    ('.runtime/generation/data/relay001/continuation_009_third_pass.refs/borel/2110.05393v2.txt',
     'ec14c38e616f13f710092a3f4a7c4bb0c874d625824b473db9b033edf987cc24',
     'Private primary text actually read: geometry, boundary maps, Theorem 2.3 proof, Lemmas 2.4-2.5, Propositions 3.1-3.4 proofs, Theorem 4.1 proof, Remark 4.2, Theorem 4.5 proof'),
]:
    entry = info(RELAY / relative)
    checks.append({'check': 'Exact primary hash: ' + relative, 'passed': entry['sha256'] == sha})
    sources.append({'source': relative, **entry, 'role': role,
                    'public_fulltext_export': False})

passed = all(row['passed'] for row in checks)
save('SOURCE_BINDING.json', {
    'checked_at_utc': when,
    'review_kind': 'Independent bounded combined scope/interface review; not native verification',
    'sources': sources, 'checks': checks, 'all_checks_pass': passed,
    'source_proof_writes': False, 'numerical_replay': 'NOT_RUN',
    'native_interaction': 'NONE', 'verifier_verdict_read': False,
    'original_goal_status': 'UNRESOLVED',
})
assert passed, 'A source binding failed; preserve records and investigate without overwriting sources.'

files = {p.name: info(p) for p in sorted(OUT.iterdir()) if p.is_file()}
save('FREEZE_MANIFEST.json', {
    'frozen_at_utc': datetime.now(timezone.utc).isoformat(),
    'scope': 'M55 A-D interfaces and statement quantifiers; complete new carrying blocks read; no full M48 replay',
    'finding': 'Explicit nonempty outer obstacle/nonempty connected shell required for C/D. Proposed correction and original fixed-plane empty-obstacle proof saved. No other material interface gap found.',
    'mathematical_status': 'Author-side independent scope review, not a fresh verifier verdict',
    'files': files, 'source_binding_checks_pass': passed,
    'actions': {'native': False, 'numerical_replay': False, 'git': False,
                'publication': False, 'goal': False, 'account': False,
                'B': False, 'author_source_modification': False},
})
lines = [digest(p.read_bytes()) + '  ' + p.name for p in sorted(OUT.iterdir()) if p.is_file()]
(OUT / 'CHECKSUMS.sha256').write_text('\n'.join(lines) + '\n', encoding='ascii')
print(json.dumps({'status': 'FROZEN', 'binding_checks': len(checks),
                  'binding_checks_pass': passed,
                  'audit': info(OUT / 'AUDIT.md'),
                  'correction': info(OUT / 'CONSOLIDATED_SCOPE_CORRECTION.md'),
                  'manifest': info(OUT / 'FREEZE_MANIFEST.json')}, indent=2))
