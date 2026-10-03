"""Save a real observed mathematical checkpoint; no native request or mutation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

stage = Path(__file__).resolve().parents[1]
boundary = json.loads((stage / 'BOUNDARY.json').read_bytes())
execution = stage / 'runtime/native_execution_001'
cursor = json.loads((stage / 'runtime/OBSERVATION_CURSOR.json').read_bytes())
native = Path(boundary['native_workspace'])
results = native / 'results/c018_topology/T010'
started, returned, closed = {}, {}, []
for line in (execution / 'native_events.jsonl').open(encoding='utf-8'):
    try:
        record = json.loads(line)
    except ValueError:
        continue
    event = record['event']
    params = event.get('params', {})
    item = params.get('item', {})
    if params.get('threadId') != boundary['same_goal_native']:
        continue
    if item.get('type') == 'mcpToolCall' and item.get('tool') == 'verify_proof_service':
        if event.get('method') == 'item/started':
            started[item['id']] = record['observed_utc']
        if event.get('method') == 'item/completed':
            returned[item['id']] = record['observed_utc']
    if event.get('method') == 'item/completed' and item.get('type') == 'collabAgentToolCall' and item.get('tool') == 'closeAgent':
        closed.extend(item.get('receiverThreadIds', []))
packet_rows = []
for folder in ('packet01', 'packet02', 'packet03'):
    for name in ('STATEMENT.md', 'PROOF.md', 'DEPENDENCIES.md'):
        file = results / folder / name
        if file.exists():
            raw = file.read_bytes()
            packet_rows.append({'path': str(file.relative_to(results)), 'bytes': len(raw),
                                'sha256': hashlib.sha256(raw).hexdigest()})
record = {
    'schema': 'c105-actual-90min-checkpoint-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'T0': boundary['T0'], 'scheduled_checkpoint': boundary['first_math_checkpoint_utc'],
    'same_native_turn': '01a10231-53ad-71b0-8713-cec6adc807c3',
    'last_supported_goal_event': cursor['goal'], 'actual_role_observations': cursor['threads'],
    'closed_owned_author_ids': sorted(set(closed)),
    'owned_service_started': started, 'owned_service_returned': returned,
    'owned_service_pending': sorted(set(started) - set(returned)),
    'backend_request_count': 'UNKNOWN',
    'mathematics': {
        'actual_normalized_map': 'd=c_sec/t for the SAME complete selected section',
        'new_carrying_candidate': 'uniform complete complex inverse, paired bilinear '
          'constant-row flux and one common parameter disk imply actual analytic limit',
        'actual_root_route': 'finite-dimensional primary rectilinearization arc; '
          'simple determinant root remains unproved and is not used',
        'physical_candidate': 'full-tail ramified zero-control arc, bounded physical '
          'wall/center speeds, separately integrable source/field rates, attained local step',
        'independent_review': 'two actual fresh nonauthor contexts active; no inherited verdict',
        'proven_terminal_enlargement': False,
        'scope': 'G1 candidate inside OLD SECTION; G2 missing protected extension; CB/SC UNRESOLVED'},
    'packet_versions': packet_rows,
    'precision_history': 'Earlier packets preserved; packet03 explicitly restricts H1 '
       'to a fixed truncated exterior and separately retains global outgoing reconstruction.',
    'new_float_scattering_optimization_scans_or_large_certificates': 0,
    'old_goal_unchanged': 'actual before/readback receipts preserved; paused',
    'automatic_C106': False, 'archive_or_canonical_promotion': False}
target = stage / 'runtime/ROOT_CHECKPOINT_90MIN_001.json'
assert not target.exists()
target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n',
                  encoding='utf-8', newline='\n')
print(json.dumps({key: record[key] for key in ('observed_utc', 'scheduled_checkpoint',
    'closed_owned_author_ids', 'owned_service_pending', 'mathematics')}, ensure_ascii=False))
