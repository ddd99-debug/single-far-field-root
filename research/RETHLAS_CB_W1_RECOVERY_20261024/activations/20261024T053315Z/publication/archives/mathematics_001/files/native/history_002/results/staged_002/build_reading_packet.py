"""Package already-recorded personal reads; never infer reading from delivery alone.

Only the two queued originals, task metadata, this batch's memory and outputs are
read. This performs byte/coverage bookkeeping, not mathematical verification.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

OUT = Path(__file__).resolve().parent
WORK = OUT.parents[1]

def inside(path):
    path = path.resolve()
    path.relative_to(WORK)
    return path

def raw(path):
    return inside(path).read_bytes()

def sha(data):
    return hashlib.sha256(data).hexdigest()

def read_json(path):
    return json.loads(raw(path).decode('utf-8'))

def read_jsonl(path):
    return [json.loads(s) for s in raw(path).decode('utf-8').splitlines() if s]

def write(path, value):
    path = inside(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value, encoding='utf-8', newline='\n')

def write_json(path, value):
    write(path, json.dumps(value, ensure_ascii=False, indent=2) + '\n')

def write_jsonl(path, values):
    write(path, ''.join(json.dumps(v, ensure_ascii=False) + '\n' for v in values))

EXPECTED = [
    ('be009316fe50f7a8',
     '289b44b640c9577ccd2abda2601b3755d4131bce0935cb7ff6e1dd738dd4bf67',
     62369, 1279,
     [(1,180,'3cc14b',180), (181,430,'9c5425',250),
      (431,680,'0ed716',250), (681,930,'de91cc',250),
      (931,1180,'edc99a',250), (1181,1279,'cad213',180)]),
    ('91c17995419db195',
     '68ba416df145da62a8808c38c7031c6660c803a2226d759150f14049396d7fbe',
     99917, 1593,
     [(1,250,'5178f3',250), (251,500,'79bc0d',250),
      (501,750,'457192',250), (751,1000,'0bfd76',250),
      (1001,1250,'0931d4',250), (1251,1430,'bf7c84',180),
      (1431,1593,'afc4a2',180)])
]

queue = read_json(WORK / 'input/QUEUE.json')
assert len(queue) == 2
assert [(q['fact_id'], q['sha256']) for q in queue] == [(x[0], x[1]) for x in EXPECTED]
deliveries = read_jsonl(OUT / 'DELIVERED_INTERVALS.jsonl')
events = read_jsonl(WORK / 'memory/history_002/events.jsonl')
personal = [e for e in events if e.get('record', {}).get('event') == 'personal_chunk_read']
assert len(deliveries) == len(personal) == 13
assert {d['sha256'] for d in deliveries} == {x[1] for x in EXPECTED}
assert {e['record']['sha256'] for e in personal} == {x[1] for x in EXPECTED}
now = datetime.now(timezone.utc).isoformat()
receipts, byte_map, source_checks = [], [], []

for q, (fact, digest, size, line_count, intervals) in zip(queue, EXPECTED):
    path = WORK / 'input/public_corpus' / (digest + '.md')
    content = raw(path)
    assert len(content) == q['bytes'] == size
    assert sha(content) == digest
    lines = content.decode('utf-8').splitlines(keepends=True)
    assert len(lines) == line_count
    encoded = [line.encode('utf-8') for line in lines]
    assert b''.join(encoded) == content
    offsets = [0]
    for line in encoded:
        offsets.append(offsets[-1] + len(line))
    observed = []
    cursor = 1
    for start, end, chunk_id, requested_count in intervals:
        assert start == cursor and end >= start
        dm = [d for d in deliveries if d['sha256'] == digest and d['start'] == start and d['end'] == end]
        pm = [e for e in personal if e['record']['sha256'] == digest and e['record']['interval'] == [start, end]]
        assert len(dm) == len(pm) == 1
        delivery, attestation = dm[0], pm[0]
        assert delivery['delivery_not_reading'] is True
        assert delivery['bytes'] == size and delivery['total_lines'] == line_count
        assert delivery['eof'] == attestation['record']['eof'] == (end == line_count)
        assert attestation['record']['tool_chunk_id'] == chunk_id
        assert attestation['record']['new_verification'] == 'NOT_RUN'
        assert datetime.fromisoformat(attestation['timestamp_utc']) >= datetime.fromisoformat(delivery['at'])
        entry = {
            'lines_inclusive': [start, end],
            'bytes_zero_based_half_open': [offsets[start-1], offsets[end]],
            'byte_count': offsets[end] - offsets[start-1],
            'interval_sha256': sha(b''.join(encoded[start-1:end])),
            'eof': end == line_count,
            'next_line': end + 1,
            'requested_count': requested_count,
            'tool_output_chunk_id': chunk_id,
            'personally_consumed': True,
            'personal_attestation_utc': attestation['timestamp_utc'],
            'personal_memory_event_notes': attestation['record']['notes'],
            'delivery_reference': {
                'file': 'DELIVERED_INTERVALS.jsonl',
                'line_1_based': deliveries.index(delivery) + 1,
                'delivery_utc': delivery['at']
            }
        }
        observed.append(entry)
        byte_map.append({
            **delivery,
            'bytes_zero_based_half_open': entry['bytes_zero_based_half_open'],
            'interval_sha256': entry['interval_sha256'],
            'classification': 'MACHINE_DELIVERY_AND_BYTE_MAP_ONLY',
            'reading_inferred': False
        })
        cursor = end + 1
    assert cursor == line_count + 1
    assert sum(x['byte_count'] for x in observed) == size
    summary_path = OUT / 'summaries' / (digest + '.md')
    summary_bytes = raw(summary_path)
    assert digest.encode('ascii') in summary_bytes
    historical = {
        'container': 'queued archived fact_graph original',
        'frozen_author_status': 'AUTHOR_UNVERIFIED',
        'queue_acceptance_alias': next(s for s in q['logical_paths'] if 'ACCEPTED_FACT' in s),
        'acceptance_alias_evidence': 'filename/provenance only; not a native terminal report',
        'later_correct_terminal_embedded': False,
        'later_terminal_retrieved': False,
        'canonical_historical_status': 'UNCHANGED; not adjudicated by this reader',
        'no_historical_acceptance_revoked_or_promoted': True
    }
    if fact == 'be009316fe50f7a8':
        historical['source_status_anchors'] = [[13,16], [181,186], [1269,1276]]
        historical['prior_gate'] = None
    else:
        historical['source_status_anchors'] = [[13,15], [154,182], [1130,1134], [1476,1491]]
        historical['prior_gate'] = {
            'run_id': 'run20261022T051406Z_210ac2666700',
            'reported_verdict': 'wrong',
            'reported_critical_errors': 1,
            'reported_listed_gaps': 0,
            'evidence_kind': 'description inside original; raw terminal not embedded',
            'scope': 'previous N37 proof, before repaired sections 6-7',
            'reported_defect': 'P5: unsourced calculus and unproved uniform oscillatory remainder',
            'conclusion_refuted': False,
            'distinction': 'source explicitly distinguishes rejected proof from refuted conclusion'
        }
        historical['C127_status_as_reported'] = {
            'service': 'NOT_SUBMITTED', 'formalization': 'NOT_FORMALIZED',
            'review_scope': 'separately bound R1/R2 addenda; no original review accepts new N37 claims'
        }
    receipt = {
        'schema': 'history_002.personal_read_receipt.v1',
        'reader': 'history_002', 'problem_id': 'history_002',
        'created_utc': now,
        'role': 'finite archive-only native Rethlas reader',
        'RH_MODE': 'RETHLAS_ONLY',
        'fact_id': fact, 'sha256': digest, 'bytes': size,
        'source_file': path.relative_to(WORK).as_posix(),
        'logical_representative': q['representative'],
        'encoding': 'UTF-8', 'total_lines': line_count,
        'line_convention': '1-based inclusive; Python str.splitlines(keepends=True)',
        'byte_convention': '0-based half-open, original UTF-8 bytes with original line endings',
        'read_method': 'unchanged read_staged.py in bounded consecutive chunks',
        'personal_coverage_basis': 'current reader consumed each untruncated tool output, then appended MCP personal_chunk_read event; delivery alone is insufficient',
        'personal_intervals': observed,
        'coverage': {
            'status': 'FULL_FILE_READ', 'lines_inclusive': [1, line_count],
            'bytes_zero_based_half_open': [0, size],
            'gaps': [], 'overlaps': [], 'eof_observed': True,
            'next_line': cursor, 'next_byte_offset': size
        },
        'byte_identity': {
            'queue_match': True, 'checked_by_read_staged_each_chunk': True,
            'checked_again_by_packet_bookkeeping': True,
            'computed_sha256': digest, 'computed_bytes': size,
            'this_is_not_mathematical_verification': True
        },
        'historical_theorem_status': historical,
        'new_verification': 'NOT_RUN',
        'research': 'NOT_RUN', 'W1_derivation': 'NOT_RUN',
        'new_source_acceptance': False,
        'summary': summary_path.relative_to(OUT).as_posix(),
        'summary_sha256': sha(summary_bytes),
        'accounting': {
            'current_personal_full_file_reads': 1,
            'inherited_receipts_recounted': 0,
            'alias_paths_counted_as_extra_reads': 0,
            'embedded_sources_counted_as_extra_queue_items': 0,
            'global_ledger_updated': False
        }
    }
    receipts.append(receipt)
    write_json(OUT / 'receipts' / (digest + '.json'), receipt)
    source_checks.append({'fact_id': fact, 'sha256': digest, 'bytes': size,
                          'lines': line_count, 'chunks': len(observed), 'eof': True})

write_jsonl(OUT / 'READ_RECEIPTS.jsonl', receipts)
write_jsonl(OUT / 'DELIVERY_BYTE_MAP.jsonl', byte_map)

status = {
    'schema': 'history_002.final_read_status.v1',
    'problem_id': 'history_002', 'reader': 'history_002',
    'created_utc': now, 'terminal_status': 'BATCH_DONE',
    'RH_MODE': 'RETHLAS_ONLY', 'mode_detail': 'archive reader; no RH model-backed roles invoked',
    'allowed_history_visibility': 'exact two originals in input/QUEUE.json; task instructions and own native memory/packet metadata',
    'queue_sha256': sha(raw(WORK / 'input/QUEUE.json')),
    'done_when': {
        'exact_two_originals_read_through_eof': True,
        'bounded_consecutive_untruncated_deliveries': True,
        'source_byte_identities_match': True,
        'personal_receipts_separate_from_delivery': True,
        'per_sha_scoped_summaries_written': True,
        'historical_status_separate_from_new_verification': True
    },
    'files': source_checks,
    'batch_totals': {'originals': 2, 'bytes': 162286, 'lines': 2872, 'chunks': 13},
    'next_cursor': {
        'queue_index_zero_based': 2, 'batch_exhausted': True,
        'next_sha256': None, 'next_line': None,
        'per_file_after_eof': [
            {'sha256': r['sha256'], 'next_line': r['coverage']['next_line'],
             'next_byte_offset': r['bytes']} for r in receipts
        ],
        'automatic_next_batch': False
    },
    'new_verification': 'NOT_RUN', 'W1_derivation': 'NOT_RUN',
    'independent_audit': 'NOT_RUN', 'formalization': 'NOT_RUN',
    'mathematical_computation': 'NOT_RUN', 'new_source_acceptance': False,
    'inherited_reads_recounted': 0, 'mathematical_claims_promoted': 0,
    'HISTORY_READ_COVERAGE': 'IN_PROGRESS',
    'full_history_completion_claimed': False,
    'global_remaining_count': 'NOT_RECOMPUTED',
    'W1_DEPENDENCIES_READY': 'NOT_ADJUDICATED_BY_ARCHIVE_READER',
    'W1_global_state': 'UNCHANGED',
    'canonical_control_modified': False,
    'delivery_metadata': ['DELIVERED_INTERVALS.jsonl', 'DELIVERY_BYTE_MAP.jsonl'],
    'personal_receipts': ['READ_RECEIPTS.jsonl'] + [
        'receipts/' + r['sha256'] + '.json' for r in receipts],
    'summaries': [r['summary'] for r in receipts],
    'runtime_note': 'Windows python alias did not run; interpreter command discovered in workspace .codex/config.toml executed unchanged read_staged.py with -I. No external source/config file was read.',
    'prohibited_actions_performed': {
        'subagents': False, 'model_backed_tools': False, 'Goal': False,
        'Pharos': False, 'permission_changes': False,
        'outside_workspace_source_reads': False, 'external_search': False,
        'publication': False, 'automatic_next_batch': False
    },
    'resource_accounting': {
        'visible_billable_token_breakdown': 'NOT_AVAILABLE',
        'cached_input_tokens': None, 'uncached_input_tokens': None,
        'output_tokens': None, 'cost': None,
        'note': 'Tool output token-size diagnostics are not a billing or new-reading-quantity ledger.'
    },
    'handoff': 'Current coordinator archives and integrates this finite batch inside the existing W1 package; no publication or further source read by this reader.'
}
write_json(OUT / 'FINAL_READ_STATUS.json', status)

write_json(OUT / 'STATE_DELTA.json', {
    'schema': 'history_002.proposed_reading_delta.v1',
    'terminal_status': 'BATCH_DONE',
    'authority': 'archive-reader-local delivery metadata only; no canonical mutation',
    'personal_full_file_receipts_added': [r['sha256'] for r in receipts],
    'inherited_reads_recounted': 0,
    'new_unique_mathematical_results_asserted': 0,
    'claim_promotions': [], 'canonical_changes': [],
    'HISTORY_READ_COVERAGE': 'IN_PROGRESS',
    'W1_dependencies_research_review': 'UNCHANGED / NOT_ADJUDICATED',
    'next_cursor': status['next_cursor'],
    'integration_owner': 'current coordinator',
    'publication': 'NOT_RUN'
})

write(OUT / 'DEPENDENCY_GRAPH.mmd', '''flowchart TD
    Contract[READING_AMENDMENT and EXECUTION_CONTRACT plus finite user scope] --> Queue[Exact two-item QUEUE]
    Queue --> BE[be009 original: 62369 bytes / 1279 lines]
    Queue --> N37[91c original including C127 appendix: 99917 bytes / 1593 lines]
    BE --> BReceipt[Personal full-file receipt and scoped summary]
    N37 --> NReceipt[Personal full-file receipt and scoped summary]
    Delivery[Machine delivery metadata: not a personal read] -. byte and interval cross-check only .-> BReceipt
    Delivery -. byte and interval cross-check only .-> NReceipt
    Memory[Current personal MCP chunk attestations] --> BReceipt
    Memory --> NReceipt
    BReceipt --> Done[BATCH_DONE: exactly two originals]
    NReceipt --> Done
    Done --> Coordinator[Current coordinator archives and integrates]
    Done --> Limit[History IN_PROGRESS; verification NOT_RUN; no W1 claim]
''')

write(OUT / 'RESULT.md', '''# Finite archive batch history_002

Terminal status: **BATCH_DONE**.

Exactly the two originals in `input/QUEUE.json` were personally read through EOF with unchanged `read_staged.py`, in 13 bounded consecutive deliveries. Their original byte counts and SHA256 values match the queue. No source output was truncated. This is archive reading only; new verification is **NOT_RUN**.

| Original | SHA256 | Bytes | Complete line coverage | Next line after EOF |
|---|---|---:|---|---:|
| be009316fe50f7a8 | 289b44b640c9577ccd2abda2601b3755d4131bce0935cb7ff6e1dd738dd4bf67 | 62,369 | 1–1279 | 1280 |
| 91c17995419db195 | 68ba416df145da62a8808c38c7031c6660c803a2226d759150f14049396d7fbe | 99,917 | 1–1593, including all appendices | 1594 |

The batch contains 162,286 bytes and 2,872 lines. Queue cursor is zero-based index 2, exhausted; there is no next file or automatic next batch. Inherited reads and alias paths were not recounted. Embedded C127 material remains part of the second original.

## Deliverables

- [Final machine status](FINAL_READ_STATUS.json).
- [Personal receipts](READ_RECEIPTS.jsonl), also separately under `receipts/` by SHA. These include exact inclusive line intervals, zero-based half-open original byte intervals, interval hashes, observed EOF, output identifiers and personal MCP attestation references.
- [be009 scoped summary](summaries/289b44b640c9577ccd2abda2601b3755d4131bce0935cb7ff6e1dd738dd4bf67.md).
- [91c/N37 scoped summary](summaries/68ba416df145da62a8808c38c7031c6660c803a2226d759150f14049396d7fbe.md).
- Separate machine delivery records: `DELIVERED_INTERVALS.jsonl` and `DELIVERY_BYTE_MAP.jsonl`. Delivery is not treated as reading without the current reader's MCP chunk attestation.
- `STATE_DELTA.json`, `DEPENDENCY_GRAPH.mmd`, `PACKET_CHECK.json`, `CHECKSUMS.sha256`, and the bookkeeping source `build_reading_packet.py`.

## Scope preserved

be009 describes finite target-adapted toroidal physical seeds and actual protected conormal zeros on the same positive-h body, with fixed original k,d,p and complete field/far-field observation. It excludes residual/reach or physical correction-budget comparisons, deep-cavity target continuation and an exact CB pair.

91c/N37 describes a fixed-body, fixed-observer, supported mean-zero annular functional class of separately realized positive and negative normalized increments. It retains all physical operators, finite-carrier cross terms and nonlinear costs. It excludes actual mismatch membership, bounded physical inverse, moving-observer transport cancellation and iteration; its constructed normalized geometric cost diverges. No identification with a W1 state or derivation is made.

Both originals preserve AUTHOR_UNVERIFIED author-version headers while the queue has acceptance-labeled aliases. Neither original embeds a later successful native terminal. The second describes the previous rejected N37 proof and its repair; that rejection is not a refutation of its conclusion. These are distinct historical evidence layers. This reader neither revokes nor promotes canonical acceptance and performs no new correctness verification. Historical source-reading records are not counted as this reader's external reads.

## Stop and handoff

HISTORY_READ_COVERAGE remains **IN_PROGRESS**. No full-history completion, mathematical claim, new source acceptance, W1 derivation, proof service, independent audit, formalization, model-backed tool, subagent, Goal, Pharos, permission change or publication was performed. The current coordinator will archive and integrate this finite batch within the existing W1 package. Canonical control state is unchanged.

Bookkeeping checks establish byte identity, interval continuity and packet integrity only. They are not mathematical verification. Actual billing-token breakdown and cost are unavailable and are not invented.
''')

checks = {
    'kind': 'BYTE_COVERAGE_AND_PACKET_BOOKKEEPING_ONLY',
    'created_utc': now, 'passed': True,
    'queue_exactly_two': True, 'source_hashes_match': True,
    'source_checks': source_checks,
    'personal_attestations': len(personal), 'delivery_records': len(deliveries),
    'delivery_to_personal_one_to_one': True,
    'personal_attestations_follow_deliveries': True,
    'line_and_byte_unions_complete_without_gaps_or_overlaps': True,
    'eof_observed_both': True,
    'separate_receipt_files_equal_jsonl_records': True,
    'new_mathematical_verification': 'NOT_RUN'
}
assert read_jsonl(OUT / 'READ_RECEIPTS.jsonl') == receipts
for receipt in receipts:
    assert read_json(OUT / 'receipts' / (receipt['sha256'] + '.json')) == receipt
assert read_json(OUT / 'FINAL_READ_STATUS.json')['terminal_status'] == 'BATCH_DONE'
write_json(OUT / 'PACKET_CHECK.json', checks)

packet_paths = [
    OUT / 'RESULT.md', OUT / 'FINAL_READ_STATUS.json', OUT / 'STATE_DELTA.json',
    OUT / 'DEPENDENCY_GRAPH.mmd', OUT / 'PACKET_CHECK.json',
    OUT / 'DELIVERED_INTERVALS.jsonl', OUT / 'DELIVERY_BYTE_MAP.jsonl',
    OUT / 'READ_RECEIPTS.jsonl', OUT / 'build_reading_packet.py',
    WORK / 'input/QUEUE.json', WORK / 'input/READING_AMENDMENT.md',
    WORK / 'input/EXECUTION_CONTRACT.md', WORK / 'read_staged.py'
]
for r in receipts:
    packet_paths.extend([OUT / r['summary'], OUT / 'receipts' / (r['sha256'] + '.json'), WORK / r['source_file']])
checksum_lines = [sha(raw(p)) + '  ' + p.relative_to(WORK).as_posix() for p in packet_paths]
write(OUT / 'CHECKSUMS.sha256', '\n'.join(checksum_lines) + '\n')
for p, line in zip(packet_paths, checksum_lines):
    assert sha(raw(p)) == line.split('  ', 1)[0]
print(json.dumps({'terminal_status': 'BATCH_DONE', 'source_checks': source_checks,
                  'personal_receipts': len(receipts), 'chunks': len(personal),
                  'checksums_verified': len(checksum_lines),
                  'new_verification': 'NOT_RUN', 'output': OUT.relative_to(WORK).as_posix()}))
