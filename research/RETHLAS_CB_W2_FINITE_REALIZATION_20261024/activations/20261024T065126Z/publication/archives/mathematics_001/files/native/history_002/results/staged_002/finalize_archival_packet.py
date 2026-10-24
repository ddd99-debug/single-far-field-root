"""Check the local archival packet and bind its final bytes; no proof audit."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'results' / 'staged_002'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def get_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


required = ['RESULT.md', 'STATE_DELTA.json', 'DEPENDENCY_GRAPH.mmd',
            'MATHEMATICAL_SUMMARY.md', 'READ_RECEIPTS.jsonl',
            'FINAL_READ_STATUS.json', 'ACCOUNTING_LOG.json',
            'DELIVERED_INTERVALS.jsonl', 'build_archival_receipts.py']
assert all((OUT / name).is_file() for name in required)
status = get_json(OUT / 'FINAL_READ_STATUS.json')
source = ROOT / status['staged_path']
assert source.resolve().is_relative_to(ROOT)
assert digest(source) == status['sha256']
assert source.stat().st_size == status['source_bytes'] == 62586
receipts = [json.loads(s) for s in (OUT / 'READ_RECEIPTS.jsonl').read_text(
    encoding='utf-8').splitlines()]
chunks = [r for r in receipts if r['record_type'] == 'personal_chunk']
full = [r for r in receipts if r['record_type'] == 'personal_full_source']
inherited = [r for r in receipts if r['record_type'] == 'inherited_partial_context']
assert len(chunks) == 7 and len(full) == 1 and len(inherited) == 1
assert chunks[0]['line_start'] == 1 and chunks[-1]['line_end_inclusive'] == 1796
assert chunks[0]['byte_start_inclusive'] == 0 and chunks[-1]['byte_end_exclusive'] == 62586
assert all(a['byte_end_exclusive'] == b['byte_start_inclusive']
           and a['line_end_inclusive'] + 1 == b['line_start']
           for a, b in zip(chunks, chunks[1:]))
assert sum(r['line_count'] for r in chunks) == 1796
assert sum(r['byte_count'] for r in chunks) == 62586
assert max(r['line_count'] for r in chunks) == 296
assert all(r['personally_read'] and not r['output_truncated'] for r in chunks)
assert inherited[0]['line_count'] == 548 and inherited[0]['byte_count'] == 22996
assert not inherited[0]['personally_read_credit']
assert status['new_lines_beyond_reported_inherited'] == 1248
assert status['new_bytes_beyond_reported_inherited'] == 39590
assert full[0]['eof'] and status['eof']
assert status['next_unread_line'] is None and status['next_unread_byte'] is None
assert status['remaining_source_count_this_batch'] == 0
assert status['terminal_verdict'] == 'CHECKPOINT'
assert status['new_mathematical_acceptance_claim'] is False
assert status['global_history_completion_claim'] is False
summary = (OUT / 'MATHEMATICAL_SUMMARY.md').read_text(encoding='utf-8')
assert '## 13. Reproduction and evidence files' in summary
assert summary.endswith('The finite reading assignment itself is complete.\n')
memory_path = ROOT / 'memory' / 'history_002'
decisions = [json.loads(s) for s in (memory_path / 'big_decisions.jsonl').read_text(
    encoding='utf-8').splitlines()]
stored = [e['record'] for e in decisions if e['record'].get('event') ==
          'complete_single_source_archival_classification']
assert len(stored) == 1 and stored[0]['summary_markdown'].strip() == summary.strip()
report = {
    'checked_at': datetime.now(timezone.utc).isoformat(),
    'check_type': 'ARTIFACT_ACCOUNTING_ONLY_NOT_MATHEMATICAL_VERIFICATION',
    'required_outputs_present': True, 'source_identity_matches': True,
    'personal_chunk_count': 7, 'maximum_chunk_lines': 296,
    'personal_coverage_exact_without_gaps_or_overlap': True,
    'personal_lines': 1796, 'personal_bytes': 62586,
    'inherited_partial_separate': True, 'inherited_lines': 548,
    'inherited_bytes': 22996, 'additional_lines': 1248,
    'additional_bytes': 39590, 'native_summary_matches': True,
    'eof': True, 'next_unread_line': None,
    'remaining_source_count_this_batch': 0
}
(OUT / 'ARTIFACT_CHECK_LOG.json').write_text(
    json.dumps(report, ensure_ascii=False, indent=2) + '\n',
    encoding='utf-8', newline='\n')
paths = [source, ROOT / 'input' / 'EVIDENCE_AND_READING.md',
         ROOT / 'input' / 'EXECUTION_CONTRACT.md', ROOT / 'input' / 'QUEUE.json',
         ROOT / 'read_staged.py']
paths += sorted(p for p in OUT.iterdir() if p.is_file()
                and p.name != 'CHECKSUMS.sha256')
paths += [memory_path / name for name in
          ['meta.json', 'events.jsonl', 'big_decisions.jsonl', 'branch_states.jsonl']]
assert len(paths) == len(set(paths))
manifest = ''.join(digest(p) + '  ' + p.relative_to(ROOT).as_posix() + '\n'
                   for p in paths)
(OUT / 'CHECKSUMS.sha256').write_text(manifest, encoding='utf-8', newline='\n')
for line in manifest.splitlines():
    expected, relative = line.split('  ', 1)
    assert digest(ROOT / relative) == expected
print(json.dumps({**report, 'checksum_entries_verified': len(paths)},
                 ensure_ascii=False, indent=2))
