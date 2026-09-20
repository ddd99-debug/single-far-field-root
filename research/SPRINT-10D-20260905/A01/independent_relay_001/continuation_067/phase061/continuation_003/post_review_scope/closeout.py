"""Archive this authorized scope addendum; no mathematics or verifier is executed."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

HERE = Path(__file__).resolve().parent
BASE = HERE.parent

def sha(data):
    return hashlib.sha256(data).hexdigest()

def write_json(name, value):
    path = HERE / name
    if path.exists():
        raise RuntimeError('Refusing to overwrite new archival artifact: ' + name)
    path.write_bytes((json.dumps(value, indent=2, ensure_ascii=False) + '\n').encode('utf-8'))

now = datetime.now(timezone.utc).isoformat()
old_manifest = (BASE / 'CHECKSUMS.sha256').read_bytes()
entries = []
for line in old_manifest.decode('utf-8-sig').splitlines():
    if line.strip():
        digest, rel = line.split('  ', 1)
        path = BASE / rel
        if not path.resolve().is_relative_to(BASE.resolve()):
            raise RuntimeError('Manifest path outside continuation')
        entries.append((digest, rel))
before_errors = [rel for digest, rel in entries if sha((BASE / rel).read_bytes()) != digest]
if before_errors:
    raise RuntimeError('Prior bytes do not match frozen manifest: ' + repr(before_errors))

snapshots = {}
for name in ('RESUME.md', 'PROGRESS.json'):
    data = (BASE / name).read_bytes()
    target = HERE / ('PARENT_' + name + '.before_exact')
    if target.exists():
        raise RuntimeError('Refusing to overwrite parent snapshot')
    target.write_bytes(data)
    snapshots[name] = data

# The current user explicitly names this single relay-root input for reading.
root_question = Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/terminal_stage_20260920/ROOT_P_DEDUP_QUESTION.md')
question = root_question.read_bytes()
question_copy = HERE / 'ROOT_P_DEDUP_QUESTION.exact.md'
if question_copy.exists():
    raise RuntimeError('Refusing to overwrite root input copy')
question_copy.write_bytes(question)

bound_names = ['S.md', 'S_E.md', 'S2.md', 'P.md', 'P2.md',
    'SUBMITTED_STATEMENT.md', 'SUBMITTED_PROOF.md',
    'SUBMITTED_STATEMENT_REQ2.md', 'SUBMITTED_PROOF_REQ2.md',
    'ACCEPT.md', 'ACCEPT_REQ1.md', 'ACCEPT_REQ2.md',
    'VERIFIER_REPORT_REQ1.md', 'VERIFIER_REPORT_REQ2.md',
    'REQUEST_STATUS.json', 'POST_LOCAL_DECISION.md', 'adjoint_support/RESULT.md']
write_json('INPUT_BINDING.json', {
    'utc': now,
    'root_input': {'explicit_user_named_source': str(root_question), 'bytes': len(question),
        'sha256': sha(question), 'copy': question_copy.name, 'acceptance': 'UNVERIFIED root question; checked by author here'},
    'frozen_parent_manifest_sha256': sha(old_manifest),
    'carrying_and_scope_sources': [dict(path=name, bytes=len((BASE/name).read_bytes()),
        sha256=sha((BASE/name).read_bytes())) for name in bound_names]
})

old_status = json.loads((BASE / 'REQUEST_STATUS.json').read_text(encoding='utf-8-sig'))
assert old_status['pending'] == []
assert old_status['stage_actual_requests'] == old_status['stage_completed_requests'] == 5
assert old_status['continuation_actual_requests'] == 2
write_json('REQUEST_STATUS.json', {
    'utc': now, 'source': '../REQUEST_STATUS.json and no dispatch during this scope check',
    'post_review_new_requests': 0, 'post_review_mathematical_rejections': 0,
    'post_review_tool_verification_failures': 0, 'pending': [],
    'continuation003_actual_requests_unchanged': 2, 'stage_actual_requests_unchanged': 5,
    'stage_completed_requests_unchanged': 5, 'timeout_seconds_unchanged': 3600,
    'acceptance_unchanged': 'req1 A-D and req2 A-E, each correct0/0 within exact scope',
    'scope_addendum_independent_verdict': None,
    'private_verifier_transcripts_read': False, 'raw_HTTP_claimed': False,
    'live_process_inventory_claimed': False
})

pointer = {
    'utc': now, 'path': 'post_review_scope/RESULT.md',
    'claim': 'S(D) already follows at first order from old T injectivity and finite-dimensional N; contribution attribution corrected, statement/verdict unchanged',
    'original_status': 'UNRESOLVED', 'new_requests': 0, 'pending_requests': 0,
    'stop': 'Bounded final scope check complete; no correctness repair needed; no redispatch'
}
resume_add = ('\r\n\r\n## Dated post-review contribution pointer: ' + now + '\r\n\r\n'
    'See [post_review_scope/RESULT.md](post_review_scope/RESULT.md) and its complete short argument. '
    'S(D) remains correct, but its breaking direction already follows at FIRST order from old unprojected injectivity and finite-dimensional N. '
    'The accepted B-C and E scopes and all historical submissions/verdicts remain unchanged. '
    'Original UNRESOLVED; no new request; all five stage requests complete, none pending. '
    'This authorized final scope check is closed without redispatch.\r\n')
(BASE / 'RESUME.md').write_bytes(snapshots['RESUME.md'] + resume_add.encode('utf-8'))

old_progress = json.loads(snapshots['PROGRESS.json'].decode('utf-8-sig'))
assert 'post_review_scope_pointers' not in old_progress
# Preserve all existing text except whitespace before the old final closing brace;
# insert only the explicitly authorized pointer property.
old_text = snapshots['PROGRESS.json'].decode('utf-8')
pos = old_text.rfind('}')
new_text = old_text[:pos].rstrip() + ',\r\n  "post_review_scope_pointers": ' + json.dumps([pointer], ensure_ascii=False) + '\r\n' + old_text[pos:]
(BASE / 'PROGRESS.json').write_bytes(new_text.encode('utf-8'))
new_progress = json.loads(new_text)
assert all(new_progress[k] == v for k, v in old_progress.items())
assert (BASE / 'RESUME.md').read_bytes().startswith(snapshots['RESUME.md'])

allowed = {'RESUME.md', 'PROGRESS.json'}
unexpected = [rel for digest, rel in entries if rel not in allowed and sha((BASE/rel).read_bytes()) != digest]
assert not unexpected, unexpected
assert (BASE / 'CHECKSUMS.sha256').read_bytes() == old_manifest
write_json('STATE_DELTA.json', {
    'utc': now, 'problem_id': 'c018_original/C018_NATIVE_LEAD_001',
    'uuid': '01a09429-b8f7-78d0-977a-047ebcf47f70', 'stage': 'terminal_stage_20260920',
    'stage_start_utc_unchanged': '2026-09-20T06:59:11Z',
    'no_new_dispatch_deadline_unchanged': '2026-09-20T14:59:11Z',
    'verdict': 'CHECKPOINT', 'original_solved': False, 'original_status': 'UNRESOLVED',
    'original_formalization': 'NOT_COVERED', 'outer_goal_actual': 'paused',
    'model_requirement': 'gpt-6-astra/ultra', 'hidden_backend': 'UNVERIFIED',
    'mechanism_count_unchanged': 3, 'mechanisms': ['U', 'C', 'P'],
    'accepted_statement_changes': [], 'new_service_acceptance': None,
    'contribution_change': 'D existence-of-escape uses old first-order injectivity, not the joint second-jet theorem',
    'first_open_arrow': 'Controlled attained complete physical second-wall match or exclusion; global outgoing monotone phase-lock unresolved',
    'next_decision': 'Resolve global outgoing monotone phase-locked residual-adjoint system with whole B/C data',
    'new_requests': 0, 'pending': [], 'stage_completed_requests_unchanged': 5,
    'stop_reason': 'Authorized bounded contribution check complete without correctness defect; prior U/C/P researched endpoint limitations remain, no new dispatch'
})
write_json('CLOSEOUT.json', {
    'utc': now, 'frozen_parent_manifest_entries_before': len(entries),
    'all_parent_entries_matched_before_authorized_pointer_append': not before_errors,
    'parent_nonpointer_entries_rechecked': len(entries)-2,
    'unexpected_parent_changes': unexpected, 'frozen_parent_manifest_unchanged': True,
    'old_progress_fields_preserved': True, 'old_resume_is_exact_prefix': True,
    'authorized_pointer_deltas': [dict(path=name, before_sha256=sha(snapshots[name]),
        after_sha256=sha((BASE/name).read_bytes()), exact_before='PARENT_'+name+'.before_exact') for name in sorted(allowed)],
    'no_pending_request_record_checked': True, 'new_requests': 0,
    'whole_historical_archive_audit_claimed': False, 'resource_or_service_blocker_observed': False
})
files = sorted(p for p in HERE.rglob('*') if p.is_file() and p.name != 'CHECKSUMS.sha256')
manifest = ''.join(sha(p.read_bytes())+'  '+p.relative_to(HERE).as_posix()+'\n' for p in files)
(HERE / 'CHECKSUMS.sha256').write_bytes(manifest.encode('ascii'))
print(json.dumps({'utc': now, 'files_bound': len(files), 'parent_entries_checked': len(entries),
    'unexpected_parent_changes': unexpected, 'new_requests': 0, 'pending': [],
    'manifest_sha256': sha(manifest.encode('ascii'))}, ensure_ascii=True))
