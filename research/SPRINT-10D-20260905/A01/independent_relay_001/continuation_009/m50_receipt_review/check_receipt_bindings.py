"""Read-only M50 receipt checks. Does not execute mathematical scripts or requests."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

BASE = Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001')
OUT = Path(__file__).resolve().parent
assert OUT == (BASE / 'continuation_009/m50_receipt_review').resolve()
RUN = BASE / '.runtime/verification/results/20260908T235243Z_4008c11eb22a'
PUB = BASE / 'continuation_009/verification/M50_actual_ray_and_distribution_Herglotz_obstruction'
RUNTIME = BASE / 'continuation_009/runtime'

def text(p):
    return p.read_text(encoding='utf-8-sig')

def read(p):
    return json.loads(text(p))

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def record(p):
    return {'path': p.relative_to(BASE).as_posix(), 'bytes': p.stat().st_size, 'sha256': digest(p)}

checks = []
def check(name, condition, **detail):
    checks.append({'check': name, 'pass': bool(condition), **detail})

request = read(PUB / 'request.json')
transport = read(PUB / 'TRANSPORT.json')
response = read(PUB / 'response.raw.json')
verdict = read(RUN / 'verification.json')
prompt = text(RUN / 'prompt.md')
check('request exact bytes bind to transport', digest(PUB / 'request.json') == transport['request_sha256'])
check('response exact bytes bind to transport', digest(PUB / 'response.raw.json') == transport['response_sha256'])
check('public response equals native verdict as JSON', response == verdict)
check('native correct with no critical errors or gaps', verdict['verdict'] == 'correct' and not verdict['verification_report']['critical_errors'] and not verdict['verification_report']['gaps'])
for field in ['statement', 'proof']:
    value = request[field]
    check('complete public ' + field + ' equals request value', text(PUB / (field + '.md')) == value, decoded_characters=len(value))
    check('complete request ' + field + ' occurs once in native prompt', prompt.count(value) == 1, decoded_offset=prompt.find(value))
check('native prompt run id', prompt.startswith('Run_id: 20260908T235243Z_4008c11eb22a. Statement: '))
check('exact combined statement source', text(BASE / transport['statement_source']) == request['statement'])
for item in [{'path': transport['author_source'], 'sha256': transport['author_source_sha256']}] + transport['appended_files']:
    p = BASE / item['path']
    check('complete carrying body and exact bytes', digest(p) == item['sha256'] and text(p).strip() in request['proof'], path=item['path'])

freeze = read(RUNTIME / 'M50_REQUEST_INPUT_FREEZE.json')
for item in freeze['files']:
    p = BASE / item['path']
    check('pre-request frozen source preserved', digest(p) == item['sha256'] and p.stat().st_size == item['bytes'], path=item['path'])
check('pre-request spec preserved', digest(RUNTIME / 'M50_actual_ray_and_distribution_Herglotz_obstruction.spec.json') == freeze['spec_sha256'])

bindings = read(RUN / 'source_bindings_checked.json')
for item in bindings:
    p = BASE / item['path']
    check('native source binding remains exact', digest(p) == item['expected'] == item['actual'] and item['match'], path=item['path'], manifest=item['manifest'])

m46 = text(BASE / 'continuation_008/verification/M46_actual_contrast_and_all_first_velocities/proof.md')
minimal = read(BASE / 'continuation_009/herglotz_curvature/MINIMAL_PACKET.json')
for item in minimal['containment_checks']:
    check('complete older mathematical source in M46 body', text(BASE / item['path']).strip() in m46, path=item['path'])
coverage = read(RUNTIME / 'M50_CARRYING_SOURCE_COVERAGE.json')
for item in coverage['sources']:
    p = BASE / item['path']
    contained = text(p).strip() in m46
    check('recorded broader coverage and bytes agree', digest(p) == item['sha256'] and contained == item['full_decoded_text_in_carrying_packet'], path=item['path'], contained=contained)

manifest = read(RUN / 'replay_manifest.json')
successful = [x for x in manifest if x.get('exists')]
corrected = read(RUN / 'replay_actual_N_manifest.json')
replay_rows = []
for item in successful + [corrected]:
    src = Path(item['source'])
    dst = RUN / 'replays' / item['label'] / src.name
    stderr = RUN / 'replays' / item['label'] / 'stderr.log'
    ok = item['exit_code'] == 0 and digest(src) == digest(dst) == item['source_sha256'] and stderr.stat().st_size == 0
    check('saved native replay source/exit/stderr', ok, label=item['label'])
    replay_rows.append({'label': item['label'], 'source_sha256': digest(src), 'copy_sha256': digest(dst), 'recorded_exit_code': item['exit_code'], 'stderr_bytes': stderr.stat().st_size})
    for artifact in item.get('artifacts', []):
        check('saved native replay artifact hash', digest(RUN / artifact['path']) == artifact['sha256'], path=artifact['path'])
comparison = read(RUN / 'replay_comparison.json')
first = read(RUN / 'replays/first_order/complex_dipole_certificate.json')
first_original = read(BASE / 'continuation_006/shape_incidence_continuation/complex_dipole_certificate.json')
actual = read(RUN / 'replays/actual_N/actual_N_interval_evaluation_v3.json')
actual_original = read(BASE / 'continuation_007/actual_defect_attack/actual_N_interval_evaluation_v3.json')
check('saved complete first-order JSON equality', first == first_original)
check('saved two inverse block dimensions', [x['dimension'] for x in first['blocks']] == [64, 64])
check('saved 48 actual-N rows equality', len(actual['rows']) == 48 and actual['rows'] == actual_original['rows'])
check('saved native comparison counts consistent', comparison['successful_script_replays'] == len(replay_rows) == 9 and comparison['source_binding_entries'] == len(bindings) == 42)

checksum_records = []
for line in text(RUN / 'CHECKSUMS.sha256').splitlines():
    if not line.strip():
        continue
    expected, rel = line.split(maxsplit=1)
    p = RUN / rel.strip()
    ok = p.is_file() and digest(p) == expected
    checksum_records.append({'path': rel.strip(), 'match': ok})
    check('native saved checksum', ok, path=rel.strip())

log = text(RUN / 'log.md')
hook_lines = [{'line': i, 'text': s} for i, s in enumerate(log.splitlines(), 1) if 'hook_name=legacy_notify' in s and 'os error 206' in s]
check('three notification failures continued', len(hook_lines) == 3 and all('continuing' in x['text'] for x in hook_lines))
receipts = read(RUNTIME / 'CONSUMED_M50_M51_RECEIPTS.json')
receipt = next(x for x in receipts['receipts'] if x['candidate'] == 'M50')
check('root consumed process receipt consistent', receipt['unified_handle'] == 91211 and receipt['actual_handle_consumed'] and receipt['process_exit_code'] == 0 and receipt['transport'] == transport and receipt['response'] == response)
check('successful recorded transport', transport['state'] == 'FINISHED' and transport['original_goal_completed'] is False)

observed = read(RUNTIME / 'FRESH_RUN_OBSERVATION_20260909T000139Z.json')
obs = next(x for x in observed['rows'] if '/M50_' in x['request'])
check('root observed prompt/verdict hashes consistent', digest(RUN / 'prompt.md') == obs['native_prompt_sha256'] and digest(RUN / 'verification.json') == obs['native_verdict_sha256'])
root_checks = read(RUN / 'root_statement_checks.json')
check('18 complete root coverage records checked', len(root_checks) == 18 and all(x['status'] == 'checked' and not x['critical_errors'] and not x['gaps'] for x in root_checks))

sources = [RUN / x for x in ['RESULT.md', 'root_statement_checks.json', 'two_saddle_audit.md', 'herglotz_audit.md', 'source_bindings_checked.json', 'replay_comparison.json', 'replay_manifest.json', 'replay_actual_N_manifest.json', 'compare_replays.py', 'verification.json', 'STATE_DELTA.json', 'CHECKSUMS.sha256', 'prompt.md', 'log.md', 'memory_snapshot/failed_checks.json', 'memory_snapshot/statement_checks.json', 'memory_snapshot/reference_checks.json']]
sources += [PUB / x for x in ['statement.md', 'proof.md', 'request.json', 'response.raw.json', 'TRANSPORT.json']]
sources += [RUNTIME / x for x in ['M50_REQUEST_INPUT_FREEZE.json', 'M50_CARRYING_SOURCE_COVERAGE.json', 'M50_actual_ray_and_distribution_Herglotz_obstruction.spec.json', 'CONSUMED_M50_M51_RECEIPTS.json', 'FRESH_RUN_OBSERVATION_20260909T000139Z.json']]
sources += [BASE / item['path'] for item in freeze['files']]
sources += [BASE / x for x in ['continuation_009/herglotz_curvature/MINIMAL_PACKET.json', 'continuation_009/herglotz_curvature/SOURCE_BINDING.json', 'continuation_009/physical_ray_stokes/SOURCE_BINDING.json']]
sources = sorted(set(sources), key=str)
out = {
    'observed_at_utc': datetime.now(timezone.utc).isoformat(),
    'scope': 'Author receipt/coverage review only. No verifier, certificate or numerical script rerun. No new fresh independent proof verification.',
    'status': 'PASS' if all(x['pass'] for x in checks) else 'FAIL',
    'checks': checks,
    'native_source_binding_entry_count': len(bindings),
    'native_distinct_source_path_count': len(set(x['path'] for x in bindings)),
    'native_checksum_record_count': len(checksum_records),
    'native_successful_replays': replay_rows,
    'preserved_initial_replay_lookup_failures': [x for x in manifest if not x.get('exists')],
    'notification_hook_records': hook_lines,
    'main_process_receipt': {'source': 'continuation_009/runtime/CONSUMED_M50_M51_RECEIPTS.json', 'unified_handle': 91211, 'recorded_exit_code': 0, 'reviewer_did_not_consume_handle': True},
    'source_records': [record(p) for p in sources],
    'original_goal_completed': False,
}
(OUT / 'MECHANICAL_BINDING_CHECK.json').write_text(json.dumps(out, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
print(json.dumps({k: out[k] for k in ['observed_at_utc', 'status', 'native_source_binding_entry_count', 'native_distinct_source_path_count', 'native_checksum_record_count']}, indent=2))
print('checks:', len(checks), 'failures:', [x for x in checks if not x['pass']])
raise SystemExit(0 if out['status'] == 'PASS' else 1)
