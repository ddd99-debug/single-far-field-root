"""Pin C106's actual source boundary; no Git/API/model/Goal mutation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, fnmatch, re

H = Path(__file__).resolve().parent
A = H.parents[1]
G = Path(json.loads((A / 'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T011'
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda f: json.loads(f.read_bytes())
ready = load(P / 'FINAL_READY.json')
assert ready['safe_to_pause'] and ready['owned_service']['pending'] == 0
assert ready['all_owned_children_returned_closed']
inventory_path = P / 'ARCHIVE_SCOPE_AND_ALIASES.json'
inventory = load(inventory_path)
local_rows = []
patterns = [row['path'] for row in inventory['local_only']]
patterns += ['**/MEMORY_RECEIPT*.json', '**/NATIVE_MEMORY_RECORDS.json',
    'execution_evidence/FINAL_NATIVE_MEMORY_RECEIPTS*.json', '**/logs/*',
    '**/downloads/*', '**/.public_local_only/*', '**/LOCAL_ONLY/*']
for row in inventory['local_only']:
    raw = (P / row['path']).read_bytes()
    assert len(raw) == row['bytes'] and sha(raw) == row['sha256']
for row in inventory['aliases']:
    raw = (P / row['source']).read_bytes()
    assert len(raw) == row['original_bytes'] and sha(raw) == row['original_sha256']
    joined = b''.join((P / part['path']).read_bytes() for part in row['concatenate_in_list_order'])
    assert joined == raw
    for part in row['concatenate_in_list_order']:
        part_raw = (P / part['path']).read_bytes()
        assert len(part_raw) == part['bytes'] and sha(part_raw) == part['sha256']

for f in sorted(P.rglob('*')):
    if f.is_file() and any(fnmatch.fnmatchcase(f.relative_to(P).as_posix().lower(), x.lower()) for x in patterns):
        raw = f.read_bytes()
        local_rows.append({'path': f.relative_to(P).as_posix(), 'bytes': len(raw),
            'sha256': sha(raw), 'reason': 'Public full retrieval corpus, native memory receipt or raw noncarrying metadata; math/accounting aliases remain explicit.'})
for row in ready['key_bindings']:
    raw = (P / row['path']).read_bytes()
    assert len(raw) == row['bytes'] and sha(raw) == row['sha256']
checked = 0
for line in (P / 'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    digest, name = line.split('  ', 1)
    assert sha((P / name).read_bytes()) == digest, name
    checked += 1
assert checked == ready['stage_files_hashed']

dest = A / 'NATIVE_ARCHIVE_BOUNDARY.json'
assert not dest.exists()
dest.write_text(json.dumps({'schema': 'c106-current-native-archive-boundary-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'source_inventory': 'topology_T011/ARCHIVE_SCOPE_AND_ALIASES.json',
    'source_inventory_sha256': sha(inventory_path.read_bytes()),
    'exact_local_only_files': local_rows, 'local_only_patterns': patterns,
    'complete_native_checksum_entries_verified': checked,
    'source_inventory_byte_checks_passed': True, 'native_sealed_sources_changed': False,
    'raw_model_events_or_private_transcripts_archived': False,
    'carrying_math_and_actual_returns': 'Complete packet02, exact internal source, both revised reviews, originals and actual verifier arguments/return retained; authored accounting log aliases verified byte-exact.',
    'extra_stage_started': False, 'mathematical_verdict_inference': False},
    ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n')

forbidden = re.compile(rb'"(?:account_id|chatgpt_account_id|access_token|refresh_token|api_key|authorization|reasoning_content|chain_of_thought|model_reasoning)"\s*:', re.I)
candidate_checks, blocked = [], []
for f in sorted(P.rglob('*')):
    if not f.is_file():
        continue
    name = f.relative_to(P).as_posix()
    if any(fnmatch.fnmatchcase(name.lower(), x.lower()) for x in patterns):
        continue
    raw = f.read_bytes()
    if f.suffix.lower() in {'.pdf', '.png', '.jsonl', '.log'}:
        continue
    if forbidden.search(raw):
        blocked.append({'path': name, 'sha256': sha(raw)})
    candidate_checks.append({'path': name, 'bytes': len(raw), 'sha256': sha(raw)})
pre = {'schema': 'c106-private-stage-source-preflight-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'candidate_source_count': len(candidate_checks), 'blocked': blocked,
    'public_raw_corpus_and_private_native_streams': 'LOCAL_ONLY',
    'candidate_hashes': candidate_checks, 'all_clear': not blocked,
    'not_a_mathematical_acceptance': True}
out = A / 'runtime/PRIVACY_PREFLIGHT.json'
assert not out.exists()
out.write_text(json.dumps(pre, ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n')
assert not blocked, 'Sensitive source fields; do not curate or publish.'
print(json.dumps({'native_checksum_entries': checked, 'local_only_sources': len(local_rows),
    'math_aliases_exact': len(inventory['aliases']), 'candidate_sources_checked': len(candidate_checks),
    'sensitive_fields': len(blocked), 'Git_or_remote_actions': 0}))
