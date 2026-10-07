"""Byte binding only. Run from the authorized generation workspace.

Default: exclusive-create 007_SOURCE_BINDINGS.json and 008_BINDING_LOG.txt.
--inventory: exclusive-create CHECKSUMS.sha256 for the owned directory.
Never modifies an input, another author's file, or an existing output.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

root = Path.cwd().resolve()
owned = (root / 'results/c018_topology/T023/authors/C').resolve()
if not owned.is_relative_to(root) or not (root / 'BOUNDARY_C118.json').is_file():
    raise SystemExit('Wrong working directory; no output written')

def local(rel):
    p = (root / rel).resolve()
    if not p.is_relative_to(root):
        raise ValueError('Outside workspace: ' + rel)
    return p

def digest(p):
    raw = p.read_bytes()
    return len(raw), hashlib.sha256(raw).hexdigest()

def write_new(name, body):
    p = (owned / name).resolve()
    if not p.is_relative_to(owned):
        raise ValueError('Outside owned output directory')
    with p.open('x', encoding='utf-8', newline='\n') as out:
        out.write(body)

if '--inventory' in sys.argv:
    rows = []
    for p in sorted(owned.iterdir()):
        if p.is_file() and p.name != 'CHECKSUMS.sha256':
            _, sha = digest(p)
            rows.append(sha + '  ' + p.name)
    write_new('CHECKSUMS.sha256', '\n'.join(rows) + '\n')
    print('Owned files bound:', len(rows))
    print('Output: results/c018_topology/T023/authors/C/CHECKSUMS.sha256')
    raise SystemExit(0)

old = 'inputs/c117/C116/topology_T021/review_packet001/'
c117 = 'inputs/c118/C117/'
t022 = c117 + 'topology_T022/'
cur = 'results/c018_topology/T023/'
scopes = [
    ('data/c018_topology/T023/refs/USER_TASK.md', 'FULL current task'),
    ('data/c018_topology/T023/refs/USER_AUTHORIZATION.md', 'FULL current authorization'),
    ('BOUNDARY_C118.json', 'FULL current boundary'),
    ('INPUT_MANIFEST_C118.json', 'PARSED binding; raw display truncated'),
    (cur+'ACTUAL_OBJECT_AND_SPACES.md', 'FULL shared conventions'),
    (cur+'owner_trial_scope_001.md', 'FULL author note'),
    (cur+'owner_actual_linear_trial_002.md', 'FULL author note'),
    (cur+'lead/001_REAL_NORMAL_TRIAL.md', 'FULL current author comparison'),
    (cur+'lead/003_LINEAR_TRIAL_EXACT_COMPARISON.md', 'FULL current author comparison'),
    (cur+'authors/B/002_INTERFACE_TO_A_AND_LEAD.md', 'FULL current author comparison'),
    (cur+'authors/B/003_CURRENT_COLUMNS_SEED_HIGH_TRIAL.md', 'FULL current author comparison'),
    (cur+'authors/B/004_SOURCE_CORRELATION_AND_COST_COMPARISON.md', 'FULL current author comparison'),
    (cur+'records/001_BINDING_AND_TRIAL_SCOPE.md', 'FULL byte-check explanation'),
    (cur+'records/INPUT_BINDING_CHECK.json', 'PARSED metadata only; not proof reading'),
    ('.agents/skills/obtain-immediate-conclusions/SKILL.md', 'FULL skill'),
    (old+'C095_infinite_inverse.tex', 'FULL proof text'),
    (old+'C095_central.tex', 'FULL proof text'),
    (old+'C095_analytic_foundations.tex', 'PARTIAL: lines1-207,290-1202; full used proofs'),
    (old+'C095_certificate.tex', 'FULL specification; no new replay'),
    (old+'C105_PROOF.md', 'PARTIAL: lines173-898; full used proofs'),
    (old+'A002_COMPLETE_RESPONSE.md', 'FULL author reconstruction'),
    (old+'C110_CENTER_REPAIR.md', 'FULL proof text'),
    (old+'C111_STATEMENT.md', 'FULL statement'),
    (old+'C111_PROOF.md', 'PARTIAL: lines162-286; full sections5-10'),
    (old+'C112_OFF_ZERO_PDE.md', 'FULL proof text'),
    ('inputs/c108/C107/CORPUS_INDEX_USAGE.md', 'FULL index rules, no corpus rebuild'),
    ('inputs/c108/C107/REUSE_AND_CORRECTIONS.md', 'PARTIAL: targeted search; lines156-177'),
]
for name in ['RESULT.md', 'RESUME.md', 'ROOT_MATHEMATICAL_ADJUDICATION.md']:
    scopes.append((c117+name, 'FULL frozen author scope'))
for name in ['ACTUAL_FAMILY_AND_SOURCE.md', 'NATURAL_CONTROL_DRIFT.md']:
    scopes.append((t022+name, 'FULL frozen author source'))
for name in [
    '001_ENDPOINT_COMPARISON_TEST.md',
    '002_COMPLETE_NORM_AND_TRANSPORT_TEST.md',
    '003_DOMAIN_COMPARISON_AND_CURRENT_SELECTION.md',
    '004_NATURAL_NORMALIZED_GEOMETRY_TEST.md',
    '005_ACTUAL_ANCHOR_DUAL_SUBSTITUTION.md',
    '007_SPHERICAL_FORWARD_CONSTANTS.md',
]:
    scopes.append((t022+'lead/'+name, 'FULL frozen author source'))
for name in [
    'A/009_ACTUAL_ANCHOR_FULL_RESPONSE_TEST.md',
    'A/010_ANCHOR_PAIRING_DOUBLE_COMMUTATOR_AND_DEFECT.md',
    'B/007_ACTUAL_ANCHOR_COMMUTATOR_AND_FEEDBACK_TEST.md',
]:
    scopes.append((t022+'authors/'+name, 'FULL frozen author source'))

manifest_path = local('INPUT_MANIFEST_C118.json')
manifest = json.loads(manifest_path.read_text(encoding='utf-8-sig'))
lookup = {e['staged_path'].replace('\\', '/'): e for e in manifest['entries']}
records = []
failures = []
for rel, scope in scopes:
    p = local(rel)
    size, sha = digest(p)
    entry = lookup.get(rel)
    rec = {'path': rel, 'read_scope': scope, 'bytes': size, 'sha256': sha}
    if entry is None:
        rec['binding_status'] = 'CURRENT_OR_LOCAL_SNAPSHOT_NOT_MANIFEST_LISTED'
    else:
        okay = size == entry['bytes'] and sha.lower() == entry['sha256'].lower()
        rec.update(binding_status='MANIFEST_MATCH' if okay else 'MISMATCH',
                   source_commit=entry.get('source_commit'),
                   source_repo_path=entry.get('source_repo_path'),
                   expected_sha256=entry['sha256'], expected_bytes=entry['bytes'])
        if not okay:
            failures.append(rel)
    records.append(rec)

receipt = {
    'checked_utc': datetime.now(timezone.utc).isoformat(),
    'role': 'C118 bounded AUTHOR C',
    'scope': 'selected-source bytes only; no mathematical verification',
    'manifest_sha256': digest(manifest_path)[1],
    'selected_count': len(records),
    'manifest_matched': sum(r['binding_status'] == 'MANIFEST_MATCH' for r in records),
    'current_or_local_snapshots': sum(r['binding_status'].startswith('CURRENT') for r in records),
    'mismatches': failures,
    'records': records,
}
summary = '\n'.join([
    'BYTE BINDING ONLY — not proof verification',
    'UTC: ' + receipt['checked_utc'],
    'Selected files: ' + str(receipt['selected_count']),
    'Manifest matches: ' + str(receipt['manifest_matched']),
    'Current/local snapshots: ' + str(receipt['current_or_local_snapshots']),
    'Mismatches: ' + str(len(failures)),
    'Manifest SHA256: ' + receipt['manifest_sha256'],
]) + '\n'
write_new('007_SOURCE_BINDINGS.json', json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
write_new('008_BINDING_LOG.txt', summary)
print(summary, end='')
raise SystemExit(1 if failures else 0)
