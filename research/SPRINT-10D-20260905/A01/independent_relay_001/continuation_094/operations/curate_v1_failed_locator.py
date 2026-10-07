"""Exact C094 additive audit curation, guarded by normal native exit."""
from pathlib import Path
from datetime import datetime, timezone
import importlib.util, sys, json, hashlib

H = Path(__file__).resolve().parent
A = H.parents[1]
R = A.parent
S = R / '.runtime/c018_native_lead_001/generation/staged_continuation/continuation_094'
P = A / 'phase088'
BASE = 'b4967d7ef36138eab49376563c45348ac0b0be41'
spec = importlib.util.spec_from_file_location('prior', R / '.runtime/c064_publication_001/publish_c064.py')
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)
sys.path.insert(0, str(H))
from c094_contract import privacy_guard, serial_execution_guard

sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda file: json.loads(file.read_bytes())
def save(file, value):
    with file.open('x', encoding='utf-8', newline='\n') as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write('\n')

terminal = load(A / 'runtime/native_execution_001/TERMINAL.json')
boundary = load(A / 'BOUNDARY.json')
serial_execution_guard(p, [1], [terminal], boundary)
p.need(terminal['exit_code'] == 0, 'Native execution did not exit normally')
process = load(A / 'runtime/ROOT_CLOSE_PROCESS_OBSERVATION.json')
p.need(not process['remaining_owned_processes'] and not process['original_uuid_matched_processes'], 'Owned process still live')
scope = load(A / 'ROOT_SCOPE_CHECK.json')
p.need(scope['frozen_commit'] == BASE and scope['canonical_write_performed'] is False, 'Scope/baseline differs')
p.need(scope['pending_owned_work'] == 0, 'Audit work remains pending')
inputs = {
    'SUBMITTED_STATEMENT_REQ1.md': (3402, '1f75d9a389b32b2184de16ba1e7c84cca938ca51f04b5e5db164cf5f6e589a7d'),
    'SUBMITTED_PROOF_REQ1.md': (241988, '77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f'),
    'ERRATA.md': (1499, 'bc34be4d2cee95cd101802604f3303ac28a59a60ce450866fd920bba235dfd4a'),
    'ORIGINAL_PROBLEM.md': (1970, '842743f38b9623da11fbfd14577aced17d6bbc5c34be78e94111ab6fd5d26011')}
for name, (size, digest) in inputs.items():
    raw = (S / 'input/frozen' / name).read_bytes()
    p.need(len(raw) == size and sha(raw) == digest, 'Frozen input changed: ' + name)
    for role in scope['first_reports']:
        p.need((S / 'reviews' / role / 'input' / name).read_bytes() == raw, 'Role packet differs: ' + role)
for role, row in scope['first_reports'].items():
    raw = (S / 'reviews' / role / 'FIRST_REPORT.md').read_bytes()
    p.need(sha(raw) == row['sha256'] and len(raw) == row['bytes'], 'First judgment changed: ' + role)
for delivery in ['LATE_INPUT_DELIVERY_001.json', 'LATE_INPUT_DELIVERY_002.json']:
    receipt = load(A / 'runtime' / delivery)
    for row in receipt['files']:
        raw = p.git('show', BASE + ':' + row['repository_path'])
        p.need(sha(raw) == row['sha256'] and len(raw) == row['bytes'], 'Prior exact input changed')
manifest = S / 'CHECKSUMS.sha256'
p.need(manifest.exists(), 'Native final manifest missing')
manifest_count = 0
for line in manifest.read_text(encoding='utf-8').splitlines():
    digest, name = line.split('  ', 1)
    target = (S / name.replace('\\', '/')).resolve()
    p.need(target.is_relative_to(S.resolve()) and target.is_file(), 'Native manifest path invalid')
    p.need(sha(target.read_bytes()) == digest, 'Native final manifest differs: ' + name)
    manifest_count += 1
included, excluded, copying = [], [], []
for src in sorted(S.rglob('*')):
    if not src.is_file():
        continue
    name = src.relative_to(S).as_posix()
    raw = src.read_bytes()
    low = name.lower()
    reason = None
    if '/input/' in name and name.startswith('reviews/'):
        reason = 'Exact duplicate role input is represented once in phase088/input/frozen; actual role bindings and hashes are preserved.'
    elif name.startswith('input/late/') and src.name != 'DELIVERY_RECEIPT.json':
        reason = 'Exact prior material remains at frozen baseline; actual delivery receipts and post-first comparison scope are preserved.'
    elif src.suffix.lower() in {'.pdf', '.jsonl', '.bin', '.toml', '.ini', '.env'}:
        reason = 'Full article, private transcript/event stream, binary or environment material remains local, with exact omission hash.'
    elif src.suffix.lower() == '.txt' and ('borges' in low or 'stefanov' in low or 'fulltext' in low or 'search' in low or 'raw' in low):
        reason = 'Paper fulltext/extraction or raw web retrieval remains local; primary URLs and inspected scope are retained in reports.'
    elif src.suffix.lower() == '.json' and ('raw' in src.name.lower() or 'search' in src.name.lower() or 'memory' in src.name.lower() or src.name == 'POST_FIRST_BINDING.json'):
        reason = 'Raw source retrieval or native-memory payload remains local; report byte binding and exact omission hash are retained.'
    elif src.name.startswith('CHECKSUMS'):
        reason = 'Native manifest covers the larger local corpus; root validates it and generates the exact curated archive manifest.'
    elif src.name.startswith('ROOT_CONTROL'):
        reason = 'Mutable private orchestration instructions remain local, not a mathematical proof dependency.'
    if reason:
        excluded.append({'native_relative_path': name, 'bytes': len(raw), 'sha256': sha(raw), 'reason': reason})
        continue
    privacy_guard(p, src, raw)
    copying.append((name, raw))
    included.append({'native_relative_path': name, 'archive_relative_path': 'phase088/' + name, 'bytes': len(raw), 'sha256': sha(raw)})
P.mkdir(exist_ok=False)
for name, raw in copying:
    destination = P / name
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open('xb') as handle:
        handle.write(raw)
save(A / 'ARCHIVE_CURATION.json', {
    'observed_utc': datetime.now(timezone.utc).isoformat(), 'source_native_tree': str(S),
    'frozen_commit': BASE, 'exact_copied': included, 'local_only': excluded,
    'native_manifest_checked_files': manifest_count, 'native_manifest_sha256': sha(manifest.read_bytes()),
    'role_input_alias': 'Every excluded reviews/ROLE/input/NAME is byte-identical to phase088/input/frozen/NAME.',
    'old_material_alias': 'Late prior reports/returns are immutable baseline continuation_093/phase087 originals, not new C094 conclusions.',
    'no_article_fulltext_republication': True, 'no_native_transcript_publication': True,
    'original_frozen_proof_changed': False, 'root_regenerates_curated_manifest': True})
save(A / 'EXECUTION_TERMINAL.json', {
    'observed_utc': datetime.now(timezone.utc).isoformat(), 'T0': boundary['T0'],
    'hard_end_utc': boundary['hard_end_utc'], 'native': terminal, 'process_observation': process,
    'pending_owned_work': 0, 'fresh_dispatched': 0, 'fresh_completed': 0, 'fresh_pending': 0,
    'automatic_next_stage': False, 'no_C095': True,
    'goal_control_plane': scope['actual_goal_observation'], 'native_exec_is_goal_resume': False})
root_documents = ['RESULT.md', 'RESUME.md', 'PAUSE_HANDOFF.md', 'ROUTE_SELF_REVIEW.md',
                  'ROOT_SCOPE_CHECK.json', 'ROOT_INTERFACE_RECONSTRUCTION_001.md',
                  'INPUT_EXPOSURE_CORRECTION.md', 'ARCHIVE_GUIDE.md']
save(H / 'FINAL_SCOPE_READY.json', {
    'schema': 'c094-final-scope-ready-v1', 'baseline': BASE, 'stage': 'continuation_094',
    'observed_utc': datetime.now(timezone.utc).isoformat(), 'frozen_main_inputs': inputs,
    'first_reports': scope['first_reports'], 'root_documents': {name: sha((A / name).read_bytes()) for name in root_documents},
    'curation_sha256': sha((A / 'ARCHIVE_CURATION.json').read_bytes()),
    'root_scope_check_sha256': sha((A / 'ROOT_SCOPE_CHECK.json').read_bytes()),
    'execution_terminal_sha256': sha((A / 'EXECUTION_TERMINAL.json').read_bytes()),
    'native_serial_executions': 1, 'actual_fresh_calls': 0, 'pending_fresh': 0,
    'pending_owned_children': 0, 'original_terminal_candidate': True,
    'original_canonical_promotion': False, 'independence_qualifications_retained': True})
print(json.dumps({'exact_native_files': len(included), 'local_only': len(excluded),
                  'native_manifest_checked': manifest_count, 'owned_pending': 0,
                  'original_status': 'UNRESOLVED_UNCHANGED', 'remote_write': False}, indent=2))
