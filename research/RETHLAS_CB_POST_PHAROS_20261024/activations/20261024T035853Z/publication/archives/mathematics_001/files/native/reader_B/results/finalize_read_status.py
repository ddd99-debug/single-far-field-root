"""Close this finite reader at an observed access boundary; never access corpus."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

W = Path(__file__).resolve().parents[1]
R = W / 'results'
Q = json.loads((W / 'input/QUEUE.json').read_text(encoding='utf-8'))
SOURCE = '4f0041b4e47e4bc56b90c3a48788cb9bf2d8a71f'
NOW = datetime.now(timezone.utc).isoformat()
FIRST = '064c7fe5c240f8af38f76e7ab722a4a846abb4e7329e4620f4267211ad68f815'
assert Q[0]['sha256'] == FIRST
assert len(Q) == len({x['sha256'] for x in Q}) == 2608
assert sum(len(x['logical_paths']) for x in Q) == 2837
assert sum(x['bytes'] for x in Q) == 309808802

def write_json(name, value):
    (R / name).write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')

def write_jsonl(name, values):
    (R / name).write_text(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in values), encoding='utf-8')

# An access failure is neither a missing file nor evidence of NON_MATH.
# Queue metadata is retained as supplied; no corpus hash has been verified.
remaining = []
manifest = []
for i, x in enumerate(Q):
    item = dict(x)
    item.update(queue_index=i, source_commit=SOURCE,
                canonical_content_id=x['sha256'], status='UNREAD',
                classification='NEEDS_CLASSIFICATION', corpus_hash_verified=False,
                covered_intervals=[], eof_reached=False,
                attempt_status='ACCESS_DENIED' if i == 0 else 'NOT_ATTEMPTED')
    remaining.append(item)
    for path in x['logical_paths']:
        manifest.append({
            'source_commit': SOURCE, 'queue_index': i, 'logical_path': path,
            'repository_path': None,
            'repository_path_note': 'Not supplied in this role queue; not inferred.',
            'representative': x['representative'], 'dimension': x['dimension'],
            'project': path.split('/')[1] if path.startswith('projects/') else None,
            'sha256': x['sha256'], 'bytes': x['bytes'],
            'canonical_content_id': x['sha256'],
            'classification': 'NEEDS_CLASSIFICATION', 'status': 'UNREAD',
            'metadata_provenance': 'input/QUEUE.json; corpus bytes not accessed',
            'read_or_exclusion_basis': 'NONE: permission boundary before first corpus delivery',
        })
write_json('REMAINING_INVENTORY.json', remaining)
write_jsonl('READ_MANIFEST.jsonl', manifest)
write_jsonl('CLASSIFICATION_PARTIAL_LEDGER.jsonl', [{
    'at': NOW, 'source_commit': SOURCE, 'queue_index': 0,
    'canonical_content_id': FIRST, 'sha256': FIRST,
    'logical_paths': Q[0]['logical_paths'], 'bytes': Q[0]['bytes'],
    'reader': 'reader_B', 'classification': 'NEEDS_CLASSIFICATION',
    'status': 'UNREAD', 'attempt_status': 'ACCESS_DENIED',
    'requested_interval': {'unit': 'lines', 'start': 1, 'count': 180},
    'covered_intervals': [], 'eof_reached': False,
    'corpus_hash_verified': False,
    'reason': 'Python read_document.py failed at Path.read_bytes with PermissionError; require_escalated retry rejected by user.',
    'missing_file_claimed': False, 'evidence': 'results/ACCESS_ATTEMPTS.log',
}])
for name in ('READ_RECEIPTS.jsonl', 'DELIVERED_INTERVALS.jsonl'):
    path = R / name
    if path.exists():
        assert path.stat().st_size == 0, 'Do not overwrite existing delivery/receipt evidence'
    else:
        path.write_text('', encoding='utf-8')
(R / 'summaries').mkdir(exist_ok=True)

status = {
    'source_commit': SOURCE, 'reader': 'reader_B', 'recorded_at': NOW,
    'terminal_verdict': 'CHECKPOINT', 'stage_outcome': 'READ_INCOMPLETE',
    'RH_MODE': 'RETHLAS_ONLY', 'history_visibility': 'Assigned queue and role inputs only',
    'requested_model': 'gpt-6-astra', 'requested_reasoning_effort': 'ultra',
    'configuration_evidence': '.codex/config.toml declares requested model and effort; runtime identity not independently observable',
    'fallback_used': False, 'finite_pass_complete': False,
    'closure_package_complete': True, 'full_read_complete': False,
    'boundary': {
        'type': 'PERMISSION', 'sandbox_error': 'PermissionError: [Errno 13] Permission denied',
        'escalation_result': 'CreateProcess: Rejected("rejected by user")',
        'location': 'First assigned corpus file, before any text delivery',
        'no_access_workaround_attempted': True,
    },
    'counts': {
        'queue_entries': len(Q), 'assigned_unique_contents': len(Q),
        'assigned_logical_paths': len(manifest),
        'exact_duplicate_aliases_beyond_representatives': len(manifest) - len(Q),
        'assigned_unique_bytes_from_queue': sum(x['bytes'] for x in Q),
        'corpus_items_attempted': 1, 'corpus_items_unattempted': len(Q)-1,
        'current_full_read': 0, 'reused_prior_full_read': 0,
        'full_read_logical_paths': 0, 'delivered_corpus_bytes': 0,
        'delivered_intervals': 0, 'summaries': 0, 'receipts': 0,
        'unread_unique_contents': len(Q), 'partial': 0, 'truncated': 0,
        'confirmed_missing': 0, 'confirmed_non_math': 0,
        'needs_classification_unique': len(Q),
        'needs_classification_logical_paths': len(manifest),
        'unique_mathematical_content_count': None,
    },
    'counts_are_inventory_not_reading': True,
    'governing_inputs_fully_read': ['input/TASK.md', 'input/FULL_READ_PROTOCOL.md',
                                  'input/EXECUTION_CONTRACT.md', 'input/READ_RECEIPT_SCHEMA.json',
                                  'input/ACTUAL_DISPATCH.md'],
    'queue_handling': 'Entire JSON parsed for exact inventory; this is not a corpus read receipt.',
    'remaining_inventory': 'results/REMAINING_INVENTORY.json',
    'attempt_ledger': 'results/CLASSIFICATION_PARTIAL_LEDGER.jsonl',
    'first_open_arrow': 'Successful authorized bounded delivery of projects/sff2d-connected/PROBLEM.md before actual reading can begin.',
    'new_mathematical_claims': [], 'historical_claims_promoted': False,
    'new_research_started': False, 'new_verification_runs': 0,
    'Lean': 'NOT_RUN', 'Horizon': 'NOT_RUN', 'subagents_launched': 0,
    'external_models_launched': 0, 'goals_created_or_modified': 0,
    'archived_scripts_executed': False, 'corpus_modified': False,
    'publications_or_messages_sent': False, 'self_owned_background_processes': 0,
    'old_goal_state': 'UNKNOWN; no query made by this reader',
    'model_token_usage': 'UNKNOWN', 'model_cost': 'UNKNOWN',
    'next_action': 'Stopped; no automatic restart, resubmission or additional role.'
}
write_json('FINAL_READ_STATUS.json', status)
write_json('STATE_DELTA.json', {
    'source_commit': SOURCE, 'reader': 'reader_B', 'verdict': 'CHECKPOINT',
    'stage_outcome': 'READ_INCOMPLETE', 'canonical_control_state_changed': False,
    'claim_promotions': [], 'new_proofs': [], 'new_verification_runs': [],
    'reader_state': 'STOPPED_AT_PERMISSION_BOUNDARY',
    'first_open_arrow': status['first_open_arrow'],
    'completed_read_receipts': 0, 'remaining_unique_contents': len(Q),
})
(R / 'CLAIM_STATUS_MAP.csv').write_text(
    'claim_id,dimension,original_statement_path,complete_proof,dependencies,frozen_hash,native_run,native_verdict,accepted_scope,current_usable_scope\n',
    encoding='utf-8')
print(json.dumps({'inventory_reconciled': len(manifest) == 2837, 'remaining': len(remaining),
                  'full_reads': 0, 'verdict': 'CHECKPOINT'}))
