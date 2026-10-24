"""Reproduce byte accounting for an already personally read, finite source.

This script does not perform or certify mathematical reading. Personal reading
is separately attested in native MCP memory after each untruncated delivery.
It never changes the source, canonical ledgers, or mathematical claim status.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'results' / 'staged_002'
SHA = 'ecdabac80353ce2c1c3637b8604db63843e36fdb1ffc2788ed48864885becb4c'
FACT = 'edce6d1507222d53'
PERSONAL = [(1, 250), (251, 500), (501, 750), (751, 1000),
            (1001, 1250), (1251, 1500), (1501, 1796)]
INHERITED = [(1, 291), (402, 658)]
INCREMENT = [(292, 401), (659, 1796)]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def json_write(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n',
                            encoding='utf-8', newline='\n')


queue = json.loads((ROOT / 'input' / 'QUEUE.json').read_text(encoding='utf-8'))
assert len(queue) == 1 and queue[0]['fact_id'] == FACT and queue[0]['sha256'] == SHA
item = queue[0]
source = ROOT / 'input' / 'public_corpus' / (SHA + item['ext'])
assert source.resolve().is_relative_to(ROOT)
raw = source.read_bytes()
assert len(raw) == item['bytes'] == 62586 and sha(raw) == SHA
text = raw.decode('utf-8')
lines = text.splitlines(keepends=True)
assert len(lines) == 1796
offsets = [0]
for line in lines:
    offsets.append(offsets[-1] + len(line.encode('utf-8')))
assert offsets[-1] == len(raw)


def interval(first, last):
    start, end = offsets[first - 1], offsets[last]
    return {'line_start': first, 'line_end_inclusive': last,
            'line_count': last - first + 1,
            'byte_start_inclusive': start, 'byte_end_exclusive': end,
            'byte_count': end - start, 'interval_sha256': sha(raw[start:end])}


deliveries = [json.loads(s) for s in (OUT / 'DELIVERED_INTERVALS.jsonl').read_text(
    encoding='utf-8').splitlines() if s.strip()]
assert [(r['start'], r['end']) for r in deliveries] == PERSONAL
assert all(r['sha256'] == SHA and r['total_lines'] == 1796 for r in deliveries)
assert deliveries[-1]['eof'] is True
events_file = ROOT / 'memory' / 'history_002' / 'events.jsonl'
events = [json.loads(s) for s in events_file.read_text(encoding='utf-8').splitlines()
          if s.strip()]
attestations = [e for e in events if e.get('record', {}).get('event') ==
                'personal_archival_read_chunk' and
                e.get('record', {}).get('fact_id') == FACT]
assert [tuple(e['record']['lines']) for e in attestations] == PERSONAL
assert all(e['record'].get('personally_read') is True for e in attestations)
assert attestations[-1]['record']['eof'] is True
assert all(b - a + 1 <= 300 for a, b in PERSONAL)
assert all(PERSONAL[i][1] + 1 == PERSONAL[i + 1][0]
           for i in range(len(PERSONAL) - 1))
now = datetime.now(timezone.utc).isoformat()
base = {'problem_id': 'history_002', 'batch': 'staged_002', 'fact_id': FACT,
        'sha256': SHA, 'source_bytes': len(raw), 'source_lines': len(lines),
        'staged_path': source.relative_to(ROOT).as_posix(),
        'logical_path': item['representative'],
        'line_convention': 'one-based inclusive, splitlines(keepends=True)',
        'byte_convention': 'zero-based half-open offsets in original UTF-8 bytes; includes line terminators'}
inherited_intervals = [interval(*r) for r in INHERITED]
increment_intervals = [interval(*r) for r in INCREMENT]
receipts = [{**base, 'record_type': 'inherited_partial_context',
             'coverage_origin': 'user-provided inherited partial receipt',
             'coverage_status': 'PARTIAL', 'personally_read_credit': False,
             'prior_receipt_file_opened': False,
             'intervals': inherited_intervals,
             'line_count': sum(r['line_count'] for r in inherited_intervals),
             'byte_count': sum(r['byte_count'] for r in inherited_intervals),
             'offsets_reconstructed_from_current_exact_source': True,
             'eof': False}]
for index, ((a, b), delivery, attestation) in enumerate(
        zip(PERSONAL, deliveries, attestations), 1):
    receipts.append({**base, 'record_type': 'personal_chunk',
                     'coverage_origin': 'current archival reader', 'chunk_index': index,
                     **interval(a, b), 'personally_read': True,
                     'inherited_credit_used': False, 'output_truncated': False,
                     'delivery_at': delivery['at'],
                     'personal_attestation_at': attestation['timestamp_utc'],
                     'native_memory': 'memory/history_002/events.jsonl',
                     'mathematical_summary': attestation['record']['summary'],
                     'eof': b == len(lines),
                     'next_unread_line': None if b == len(lines) else b + 1,
                     'delivery_cursor_after_chunk': b + 1})
receipts.append({**base, 'record_type': 'personal_full_source',
                 'coverage_status': 'PERSONAL_FULL_EOF',
                 'coverage_origin': 'current archival reader',
                 **interval(1, len(lines)), 'personally_read': True,
                 'inherited_credit_used': False, 'eof': True,
                 'unread_intervals': [], 'next_unread_line': None,
                 'next_unread_byte': None, 'end_position_byte': len(raw),
                 'eof_line_sentinel': len(lines) + 1,
                 'chunk_count': len(PERSONAL), 'max_chunk_lines': 296,
                 'summary_path': 'results/staged_002/MATHEMATICAL_SUMMARY.md',
                 'accounted_at': now,
                 'scope': 'one source personally read and classified; no proof acceptance or global-history completion'})
(OUT / 'READ_RECEIPTS.jsonl').write_text(
    ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in receipts),
    encoding='utf-8', newline='\n')

status = {**base, 'terminal_verdict': 'CHECKPOINT',
          'batch_execution_status': 'COMPLETED_SINGLE_SOURCE',
          'RH_MODE': 'RETHLAS_ONLY', 'role': 'ARCHIVAL_READER',
          'requested_model': 'gpt-6-astra', 'requested_reasoning_effort': 'ultra',
          'model_backed_helpers_launched': 0,
          'history_visibility': 'input contracts/queue and sole staged historical source',
          'personal_coverage_status': 'PERSONAL_FULL_EOF',
          'personal_intervals': [interval(1, len(lines))],
          'personal_chunks': [interval(*r) for r in PERSONAL],
          'inherited_coverage_status': 'PARTIAL_REPORTED_BY_USER',
          'inherited_intervals': inherited_intervals,
          'inherited_coverage_credited_as_personal': False,
          'new_coverage_beyond_reported_inherited': increment_intervals,
          'new_lines_beyond_reported_inherited': sum(r['line_count'] for r in increment_intervals),
          'new_bytes_beyond_reported_inherited': sum(r['byte_count'] for r in increment_intervals),
          'eof': True, 'unread_intervals': [], 'next_unread_line': None,
          'next_unread_byte': None, 'eof_line_sentinel': 1797,
          'end_position_byte': 62586, 'queued_source_count': 1,
          'completed_source_count': 1, 'remaining_source_count_this_batch': 0,
          'historical_verifier_verdict_in_source': 'NONE_EMBEDDED',
          'historical_acceptance_language': 'predecessor 8648267cb5989c98 is described as accepted/verified; no predecessor or review artifact opened here',
          'new_verification': 'NOT_RUN_ROLE_EXCLUDED',
          'new_mathematical_acceptance_claim': False,
          'w2_research_or_derivation': 'NOT_PERFORMED',
          'global_history_completion_claim': False,
          'global_history_state': 'OUTSIDE_THIS_FINITE_BATCH',
          'coordinator_owns': ['ledger reconciliation', 'publication', 'claim adjudication'],
          'first_open_arrow': {
              'scope': 'historical source consumer only; not a new task',
              'from': 'full original two-wall geometry and original-source equations under all exact collar hypotheses',
              'to': 'independently establish L_j(s) >= -C(s)-E_D/k for at least one j,s',
              'source_lines': [1641, 1664],
              'status': 'explicitly unproved in source; cannot be inferred from matrix positivity'},
          'native_memory_status': 'INITIALIZED_AND_APPENDED_SUCCESSFULLY',
          'stop_after_batch': True, 'accounted_at': now}
json_write('FINAL_READ_STATUS.json', status)
json_write('STATE_DELTA.json', {
    'terminal_verdict': 'CHECKPOINT', 'problem_id': 'history_002',
    'batch': 'staged_002', 'fact_id': FACT, 'sha256': SHA,
    'delta_type': 'LOCAL_ARCHIVAL_READ_COVERAGE_ONLY',
    'before': {'reported_inherited_status': 'PARTIAL', 'intervals': inherited_intervals},
    'after': {'personal_status': 'PERSONAL_FULL_EOF', 'intervals': [interval(1, 1796)]},
    'additional_coverage_relative_to_reported_inherited': increment_intervals,
    'canonical_control_modified': False, 'mathematical_claim_promotions': [],
    'global_totals_reconciled': False, 'publication_performed': False,
    'first_open_arrow': status['first_open_arrow'],
    'next_unread_line': None, 'remaining_source_count_this_batch': 0})
log = {'operation': 'exact source identity and interval accounting',
       'mathematical_computation': False, 'hash_matches': True,
       'bytes_match': True, 'lines_match': True, 'raw_bytes': len(raw),
       'total_lines': len(lines), 'ends_in_newline': raw.endswith(b'\n'),
       'utf8_bom': raw.startswith(b'\xef\xbb\xbf'),
       'crlf_count': raw.count(b'\r\n'), 'lf_count': raw.count(b'\n'),
       'chunk_table': [interval(*r) for r in PERSONAL],
       'inherited_table': inherited_intervals, 'increment_table': increment_intervals,
       'native_memory_personal_attestation_count': len(attestations),
       'accounted_at': now}
json_write('ACCOUNTING_LOG.json', log)
print(json.dumps(log, ensure_ascii=False, indent=2))
