"""Commit only actual R005 closure receipts after research readback and Goal pause."""
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
ROUND = R.parent
REPO = R.parents[4]
PREFIX = 'research/CB2D_UNIQUENESS/rounds/R005/'
BRANCH = 'root/cb2d-r005-20261017'
GOAL_ID = '01a142a2-c65a-7932-8fcb-cc05c5f7674b'

def now():
    return datetime.now(timezone.utc).isoformat()

def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

def sha(data):
    return hashlib.sha256(data).hexdigest()

def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

def git(*args):
    return subprocess.check_output(['git', *args], cwd=REPO)

def actual(args):
    result = subprocess.run(args, cwd=REPO, capture_output=True)
    return {'argv': args, 'observed_at_utc': now(), 'returncode': result.returncode,
        'stdout': result.stdout.decode('utf-8', errors='replace'),
        'stderr': result.stderr.decode('utf-8', errors='replace')}

assert not (R/'CLOSURE_PUBLICATION.json').exists(), 'Inspect existing closure before retry.'
pub = read(R/'RESEARCH_PUBLICATION.json')
commit = pub['research_commit']
assert git('branch', '--show-current').decode().strip() == BRANCH
assert git('rev-parse', 'HEAD').decode().strip() == commit
assert not git('diff', '--cached', '--name-only').strip()
back = read(ROUND/'delivery/REMOTE_READBACK.json')
assert back['commit'] == commit and back['all_byte_equal']
assert len(back['files']) == pub['selected_files']
before = read(R/'GOAL_BEFORE_PAUSE.json')
pause = read(R/'GOAL_PAUSE_RESPONSE.json')
after = read(R/'GOAL_AFTER_PAUSE.json')
assert before['actual_response']['goal']['threadId'] == GOAL_ID
assert before['actual_response']['goal']['status'] == 'active'
for observation in [pause, after]:
    assert observation['actual_response']['goal']['threadId'] == GOAL_ID
    assert observation['actual_response']['goal']['status'] == 'paused'
clock = read(R/'RUN_CLOCK.json')
active = R/read(R/'CURRENT_EXECUTION_ATTEMPT.json')['relative_path']
stop = read(active/'NATIVE_PROCESS_STOP.json')
binding = read(R/'ACTIVATION_BINDING.json')
assert 'native_exit_code' in stop, 'Require an actual stopped-process return.'
assert read(R/'STOP_EVIDENCE.json')['owned_local_stop_checks_pass']
assert read(R/'FINAL_PACKET_AUDIT.json')['all_assembly_checks_pass']
baseline = read(R/'OLD_ROUNDS_IMMUTABILITY_BASELINE.json')
unchanged = all((REPO/item['path']).is_file() and
    sha((REPO/item['path']).read_bytes()) == item['sha256'] for item in baseline['files'])
assert unchanged
assert read(R/'ISOLATION_AUDIT.json')['old_rounds_all_unchanged']
changes = git('diff', '--name-status', pub['parent'], commit).decode().splitlines()
assert changes and all(item.startswith('A\t'+PREFIX) for item in changes)
outside = [item for item in git('diff', '--name-only', 'HEAD').decode().splitlines()
    if not item.startswith(PREFIX)]
assert not outside
write(R/'FINAL_ISOLATION_OBSERVATION.json', {
    'observed_at_utc': now(), 'old_round_files_checked': len(baseline['files']),
    'R001_R002_R003_R004_all_unchanged': unchanged, 'tracked_changes_outside_R005': outside,
    'research_commit_only_adds_R005': True, 'research_added_files': len(changes),
    'baseline_manifest': 'OLD_ROUNDS_IMMUTABILITY_BASELINE.json',
    'limit': 'Exact archived-byte checks and scoped action history, not continuous observation of every unrelated process.'})
paused_at = datetime.fromisoformat(pause['observed_at_utc'])
summary = {
    'round': 'CB2D-R005-20261016', 'status': 'CHECKPOINT', 'original_target': 'UNRESOLVED',
    'corner_tail': 'PROVED_SCOPED_C_INFORMAL_WITH_TWO_FRESH_FULL_CHAIN_RECONSTRUCTIONS', 'positive_mass_mixed_arrivals': 'UNRESOLVED',
    'general_N2': 'UNRESOLVED', 'general_X2': 'UNRESOLVED',
    'RUN_ID': binding['RUN_ID'], 'native_problem_id': binding['native_problem_id'],
    'ACTIVATION_ID': binding['ACTIVATION_ID'], 'goal_thread_id': GOAL_ID,
    'current_execution_turn_id': read(active/'ACTIVATION_BINDING.json')['EXECUTION_TURN_ID'],
    'T0_utc': clock['T0_utc'], 'HARD_END_utc': clock['HARD_END_utc'],
    'native_stopped_at_utc': stop['at_utc'],
    'actual_native_exit_code': stop['native_exit_code'],
    'actual_native_error': stop.get('error'), 'goal_pause_observed_at_utc': pause['observed_at_utc'],
    'actual_goal_status': after['actual_response']['goal']['status'],
    'elapsed_seconds_T0_to_pause_observation': paused_at.timestamp()-clock['T0_unix'],
    'pause_before_HARD_END': paused_at.timestamp() < clock['HARD_END_unix'],
    'research_commit': commit, 'research_remote_readback_all_byte_equal': True,
    'research_remote_readback_files': len(back['files']),
    'research_readback_finished_at_utc': back['finished_at_utc'],
    'research_readback_sha256': sha((ROUND/'delivery/REMOTE_READBACK.json').read_bytes()),
    'R001_R002_R003_R004_files_byte_unchanged': len(baseline['files']),
    'C_candidate_sha256': 'b856878f894902e69864163a3562f9f5e6eb9c2ba9b390b88d0d23e14624fafb',
    'first_unproved_obligation': 'M: the same complete original fixed source excludes positive actual angular mixed mass.',
    'verification': {'scoped_independent_reviews': 'AUDIT_FINDING_ONLY',
        'whole_problem_Rethlas': 'NOT_COVERED', 'Horizon_Lean': 'NOT_COVERED',
        'provider_cancellation_receipt': 'UNKNOWN_WHERE_NO_PROVIDER_RECEIPT'},
    'R006_started': False,
    'post_pause_actions': 'Only pause/closure archival and fixed-commit readback; no mathematical work.',
    'closure_commit_readback': 'Separate final local receipt; no claim to include a future readback of this same commit.'}
write(ROUND/'delivery/CLOSURE.json', summary)
assert (ROUND/'delivery/REPORT.md').is_file(), 'Write the evidence-based R005 report first.'
relative = [
    'delivery/REPORT.md', 'delivery/CLOSURE.json', 'delivery/REMOTE_READBACK.json',
    'runtime/GOAL_BEFORE_PAUSE.json', 'runtime/GOAL_PAUSE_REQUEST.json',
    'runtime/GOAL_PAUSE_RESPONSE.json', 'runtime/GOAL_AFTER_PAUSE.json',
    'runtime/FINAL_ISOLATION_OBSERVATION.json', 'runtime/RESEARCH_PUBLICATION_REQUEST.json',
    'runtime/RESEARCH_STAGE_RETURN.json', 'runtime/RESEARCH_COMMIT_RETURN.json',
    'runtime/RESEARCH_PUBLICATION.json', 'runtime/RESEARCH_PUSH_REQUEST.json',
    'runtime/RESEARCH_PUSH_RESPONSE.json', 'runtime/PUBLICATION_PATHS.txt',
    'runtime/RESEARCH_READBACK_REQUEST.json', 'runtime/RESEARCH_READBACK_RESPONSE.json',
    'runtime/close_round.py', 'runtime/CLOSURE_PATHS.txt',
    'runtime/CLOSURE_PUBLICATION_REQUEST.json', 'delivery/CLOSURE_MANIFEST.json']
optional = ['delivery/REMOTE_READBACK_FIRST_ATTEMPT.json',
    'runtime/RESEARCH_READBACK_RETRY_PATHS.txt', 'runtime/RESEARCH_READBACK_RETRY_REQUEST.json',
    'runtime/RESEARCH_READBACK_RETRY_RESPONSE.json', 'runtime/RESEARCH_READBACK_RESOLUTION.json',
    'runtime/resolve_readback_representation.py']
optional.extend(['runtime/retry_readback_transport.py', 'runtime/RESEARCH_READBACK_RETRY_RESULT.json'])
relative.extend(item for item in optional if (ROUND/item).is_file())
paths = sorted(PREFIX+item for item in relative)
(R/'CLOSURE_PATHS.txt').write_text('\n'.join(paths)+'\n', encoding='utf-8')
add = ['git', 'add', '--pathspec-from-file='+str(R/'CLOSURE_PATHS.txt')]
commit_args = ['git', '-c', 'user.name=ddd99-debug', '-c',
    'user.email=291098338+ddd99-debug@users.noreply.github.com',
    'commit', '--quiet', '-m', 'CB2D R005: record actual Goal pause and fixed-commit readback']
write(R/'CLOSURE_PUBLICATION_REQUEST.json', {
    'saved_before_mutation_at_utc': now(), 'parent': commit, 'branch': BRANCH,
    'commands': [add, commit_args], 'scope': 'Only new R005 closure records after mathematical research stopped.'})
files = {}
for path in paths:
    if path == PREFIX+'delivery/CLOSURE_MANIFEST.json':
        continue
    data = (REPO/path).read_bytes()
    files[path] = {'bytes': len(data), 'sha256': sha(data)}
write(ROUND/'delivery/CLOSURE_MANIFEST.json', {
    'prepared_at_utc': now(), 'research_commit': commit, 'files': files,
    'self_exclusion': 'Manifest self-bytes are checked in the separate fixed-commit remote readback.'})
stage_return = actual(add)
assert stage_return['returncode'] == 0
staged = git('diff', '--cached', '--name-status').decode().splitlines()
assert len(staged) == len(paths) and all(item.startswith('A\t'+PREFIX) for item in staged)
for path in paths:
    assert git('show', ':'+path) == (REPO/path).read_bytes(), path
commit_return = actual(commit_args)
write(R/'CLOSURE_COMMIT_RETURN.json', {'stage_return': stage_return, 'commit_return': commit_return})
assert commit_return['returncode'] == 0
receipt = {'committed_at_utc': now(), 'closure_commit': git('rev-parse', 'HEAD').decode().strip(),
    'research_parent': commit, 'branch': BRANCH, 'control_files': len(paths),
    'actual_goal_status': 'paused', 'push_and_final_readback': 'PENDING_SEPARATE_LOCAL_RECEIPTS'}
write(R/'CLOSURE_PUBLICATION.json', receipt)
print(json.dumps(receipt, ensure_ascii=False))
