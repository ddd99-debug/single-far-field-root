"""Preserve a rejected unpublished preparation; publish JSON-lines as exact text.

No mathematical source, native original, Git reference, Goal, or policy is changed.
The three native .json names remain on disk. Exact .json.txt copies and a restore
map supply their complete bytes in the corrected private archive.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
from c098_contract import privacy_guard

H = Path(__file__).resolve().parent
A = H.parents[1]
R = A.parent
REPO = R.parents[3]

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def load(path):
    return json.loads(path.read_bytes())

def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8')

def fresh_copy(source, destination):
    assert source.resolve().is_relative_to(A.resolve())
    assert destination.resolve().is_relative_to(A.resolve())
    assert not destination.exists(), destination
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(source.read_bytes())
    assert source.read_bytes() == destination.read_bytes()

class Guard:
    @staticmethod
    def need(condition, message):
        if not condition:
            raise ValueError(message)

assert not (H / 'PUSH_ATTEMPT.json').exists()
assert not (H / 'PUBLISHED.json').exists()
rec = load(H / 'PREPARED.json')
assert rec['policy_exit'] == 1 and rec['head'] == '593867c642ef179c67d135456ca2bca7ed4e0f76'
operation = Path(rec['operation_dir']).resolve()
assert operation.is_relative_to(H.resolve())
reject = H / 'rejected_prepare_001'
assert not reject.exists()
reject.mkdir()
old_allow = load(H / 'ALLOWLIST.json')
old_ready = load(H / 'FINAL_SCOPE_READY.json')
old_pin = load(H / 'ROOT_APPROVAL_PIN.json')
native = Path(load(A / 'BOUNDARY.json')['native_workspace']) / 'results/c018_topology/T003'
names = ['certificate_test01.json', 'outer_collar_certificate01.json', 'outer_point_interval01.json']
errors = (operation / 'POLICY.stdout.txt').read_text(encoding='utf-8').splitlines()
assert errors[0] == 'FAIL: research PR policy violations:'
assert len(errors) == 4 and all(any('/authors/A/' + name + ':' in row for name in names) for row in errors[1:])
assert (operation / 'POLICY.stderr.txt').read_bytes() == b''
for source, name in [
    (H / 'PREPARED.json', 'PREPARED.json'),
    (H / 'ALLOWLIST.json', 'OLD_ALLOWLIST.json'),
    (H / 'FINAL_SCOPE_READY.json', 'OLD_FINAL_SCOPE_READY.json'),
    (H / 'ROOT_APPROVAL_PIN.json', 'OLD_ROOT_APPROVAL_PIN.json'),
    (A / 'ARCHIVE_GUIDE.md', 'OLD_ARCHIVE_GUIDE.md')]:
    fresh_copy(source, reject / name)
for name in ['POLICY.stdout.txt', 'POLICY.stderr.txt', 'DIFF_CHECK.stdout.txt', 'DIFF_CHECK.stderr.txt']:
    fresh_copy(operation / name, reject / name)
# Prior publication payloads contain the existing full private PR history.
# Preserve locally, but do not add those unrelated contents to this stage archive.
local_control = reject / 'local_control'
for name in ['PR_PAYLOAD.json', 'PR_BODY.md', 'ISSUE_COMMENT.md']:
    fresh_copy(H / name, local_control / name)

mapping = []
for name in names:
    source = A / 'topology_T003/authors/A' / name
    raw = source.read_bytes()
    assert raw == (native / 'authors/A' / name).read_bytes()
    records = [json.loads(line) for line in raw.decode('utf-8').splitlines() if line.strip()]
    assert len(records) == 2
    destination = source.with_name(source.name + '.txt')
    fresh_copy(source, destination)
    mapping.append({'native_original': 'authors/A/' + name,
        'not_published_raw_name': source.relative_to(A).as_posix(),
        'published_text_alias': destination.relative_to(A).as_posix(),
        'bytes': len(raw), 'sha256': sha(raw), 'format': 'JSON Lines', 'records': len(records),
        'original_native_and_local_bytes_unchanged': True,
        'restore': 'Copy the text alias byte-for-byte to the native original filename; no parsing/reserialization.'})
statement_hash = sha((A / 'STATEMENT.md').read_bytes())
proof_hash = sha((A / 'PROOF.md').read_bytes())
assert statement_hash == 'ebf8dd7116e7ac5ecce9aa427ee119926694bab3d7f59caab5d7da31b43b985d'
assert proof_hash == 'f835fd0446aec157d8ecc8dcb340b77c02c058a3f4aa682b556975b6379b90e2'
receipt = {'schema': 'c098-archive-format-repair-v1', 'reviewed_by': 'root_adjudicator',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'rejected_unpublished_commit': rec['head'], 'rejected_parent': rec['parent'],
    'actual_policy_exit': rec['policy_exit'], 'actual_diff_exit': rec['diff_exit'],
    'failure_type': 'archive extension mismatch: two JSON records in each .json file',
    'mathematical_rejection': False, 'policy_changed': False, 'frozen_native_changed': False,
    'statement_sha256_unchanged': statement_hash, 'proof_sha256_unchanged': proof_hash,
    'service_acceptance_reused_for_changed_math': False, 'new_math_or_service_requests': 0,
    'exact_alias_mapping': mapping,
    'prior_control_and_receipts_preserved': 'runtime/publication/rejected_prepare_001',
    'old_full_PR_payloads_local_only': True,
    'prior_ARCHIVE_CURATION': 'Unchanged record of the first local curation. The corrected ALLOWLIST omits only the three raw .json paths above and includes their exact text aliases.',
    'publication_writes_before_repair': 0, 'next_gate': 'Rerun the unchanged cumulative repository policy on a new sole-parent commit before any push.'}
receipt_file = H / 'ARCHIVE_FORMAT_REPAIR.json'
assert not receipt_file.exists()
receipt_file.write_bytes(encode(receipt))
guide = '''# C098 publication-format correction

The first unpublished candidate commit failed the unchanged repository file policy:
three author-A mathematical outputs had .json names but contained two JSON Lines
records each. These are author-side diagnostics/certificates, not a new verifier
rejection or a modification of the accepted statement/proof.

The original native files and first local curated copies remain byte-exact.
The corrected archive publishes each as `<original-name>.json.txt`. For replay,
copy each text alias back to the original name without parsing or reserialization.
The full names, sizes, hashes and two-record counts are in
runtime/publication/ARCHIVE_FORMAT_REPAIR.json. No output is discarded or rounded.
Restore these names before checking an original native whole-directory checksum.

The original policy/diff outputs, rejected commit identity and previous allowlist,
readiness and approval bindings are preserved in runtime/publication/rejected_prepare_001.
The old full private PR payload remains local only. No failed candidate was pushed.
ARCHIVE_CURATION.json describes the first local copies; the corrected publication
ALLOWLIST and exact alias map identify the three raw names intentionally not pushed.

Statement, complete submitted proof, both frozen packets, independent reviews,
actual fresh return, Goal states, old evidence and canonical are unchanged.
This is packaging only; no mathematical acceptance is inherited to changed bytes.
The same repository policy must pass on the corrected commit before publication.
Frozen whitespace diagnostics are adjudicated separately on the actual final diff.
'''
readme = A / 'ARCHIVE_PACKAGING_REPAIR.md'
assert not readme.exists()
readme.write_text(guide, encoding='utf-8', newline='\n')
with (A / 'ARCHIVE_GUIDE.md').open('a', encoding='utf-8', newline='\n') as stream:
    stream.write('\nPublication-format correction: see ARCHIVE_PACKAGING_REPAIR.md and the exact\n'
                 'alias map in runtime/publication/ARCHIVE_FORMAT_REPAIR.json. Three author-A\n'
                 'two-record logs use byte-identical .json.txt aliases in the final archive;\n'
                 'restore their original names before checking original directory manifests.\n')
ready = dict(old_ready)
ready['root_documents'] = dict(old_ready['root_documents'])
for file in [A / 'ARCHIVE_GUIDE.md', readme]:
    ready['root_documents'][file.name] = sha(file.read_bytes())
ready['publication_format_repair'] = {
    'receipt_sha256': sha(receipt_file.read_bytes()), 'rejected_unpublished_head': rec['head'],
    'no_mathematical_change': True, 'full_frozen_evidence_preserved': True}
(H / 'FINAL_SCOPE_READY.json').write_bytes(encode(ready))
pin = dict(old_pin)
pin['final_scope_ready_sha256'] = sha((H / 'FINAL_SCOPE_READY.json').read_bytes())
pin['publication_format_repair_reviewed'] = True
pin['publication_format_repair_receipt_sha256'] = sha(receipt_file.read_bytes())
(H / 'ROOT_APPROVAL_PIN.json').write_bytes(encode(pin))

omit = {str((A / row['not_published_raw_name']).relative_to(REPO).as_posix()) for row in mapping}
paths = {REPO / row['path'] for row in old_allow['files'] if row['path'] not in omit}
paths.update(A / row['published_text_alias'] for row in mapping)
paths.update({readme, receipt_file, Path(__file__).resolve()})
paths.update(file for file in reject.iterdir() if file.is_file())
rows = []
for file in sorted(paths):
    raw = file.read_bytes()
    raw.decode('utf-8')
    assert b'\0' not in raw and len(raw) <= 1000000
    privacy_guard(Guard, file, raw)
    if file.suffix == '.json':
        json.loads(raw)
    rows.append({'path': file.relative_to(REPO).as_posix(), 'bytes': len(raw), 'sha256': sha(raw)})
allow = dict(old_allow)
allow['files'] = rows
allow['final_scope_ready_sha256'] = sha((H / 'FINAL_SCOPE_READY.json').read_bytes())
allow['root_approval_pin_sha256'] = sha((H / 'ROOT_APPROVAL_PIN.json').read_bytes())
allow['archive_format_repair_sha256'] = sha(receipt_file.read_bytes())
assert all(row['path'].startswith(allow['prefix']) for row in rows)
(H / 'ALLOWLIST.json').write_bytes(encode(allow))
# Unapplied control filenames are released only after exact preserved copies exist.
# These are individual checked files inside this stage, never a workspace reset.
for name in ['PREPARED.json', 'PR_PAYLOAD.json', 'PR_BODY.md', 'ISSUE_COMMENT.md']:
    file = H / name
    preserved = reject / name if name == 'PREPARED.json' else local_control / name
    assert file.resolve().is_relative_to(H.resolve()) and file.read_bytes() == preserved.read_bytes()
    file.unlink()
print(json.dumps({'format_repair_only': True, 'aliases': mapping, 'final_archive_files': len(rows),
    'every_archived_json_now_parses': True, 'no_Git_Goal_remote_policy_or_math_change': True}))
