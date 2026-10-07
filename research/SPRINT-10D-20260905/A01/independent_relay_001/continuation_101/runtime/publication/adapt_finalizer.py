"""Adapt existing stage finalization, preserving all actual-state guards.

Unlike C100's no-service stage, C101 may carry a limited new exclusion. Every
actual service call must therefore bind a completed actual item and the exact
submitted packet/return, without promoting the unresolved CB/SC targets.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

H = Path(__file__).resolve().parent
R = H.parents[2]
source = R / 'continuation_100/runtime/publication/finalize_root.py'
raw = source.read_bytes()
text = raw.decode('utf-8').replace('560a46045a1b415a566534b27744262057a8646d',
                                 '31e2f8d81b27c189c7e67a2755442c879aa2b6de')
text = text.replace('C100', 'C101').replace('c100', 'c101')
text = text.replace('T005', 'T006').replace('automatic_C101', 'automatic_C102')
text = text.replace('adapted to a stage with\nno newly submitted theorem',
                    'adapted to a stage with\nexact scoped service bindings, if a new limited theorem is submitted')
old_guard = "assert fresh == [], 'A service was called; review its actual binding instead.'"
assert old_guard in text
guard = r'''# Bind every observed service item to the current explicitly reviewed receipts.
fresh_started = {r['id']: r for r in fresh if r['event'] == 'item/started'}
fresh_completed = {r['id']: r for r in fresh if r['event'] == 'item/completed'}
assert len(fresh_started) <= 2
assert set(fresh_started) == set(fresh_completed), 'Owned verification still pending.'
assert all(r['thread'] == LEAD for r in fresh), 'Unexpected non-lead service owner.'
binding_rows = inp['actual_service_bindings']
assert len(binding_rows) == len(fresh_started)
binding_ids = set()
for row in binding_rows:
    path = A / 'runtime' / row['file']
    assert path.resolve().is_relative_to((A / 'runtime').resolve())
    assert sha(path.read_bytes()) == row['sha256']
    binding = load(path)
    identifier = binding['actual_item_id']
    assert identifier in fresh_started and identifier not in binding_ids
    binding_ids.add(identifier)
    assert binding['same_native_thread'] == LEAD
    assert binding['actual_input_exact_packet_match'] is True
    assert binding['actual_content_and_structuredContent_exact_archive_match'] is True
    assert sha((P / binding['archived_return']).read_bytes()) == binding['archived_return_sha256']
    packet = P / binding['packet']
    assert sha((packet / 'STATEMENT.md').read_bytes()) == binding['statement_sha256']
    assert sha((packet / 'PROOF.md').read_bytes()) == binding['complete_proof_sha256']
assert binding_ids == set(fresh_started)
verifier_state = {'started': len(fresh_started), 'returned': len(fresh_completed),
                  'pending': 0, 'status': inp['actual_fresh_status'],
                  'actual_binding_receipts': binding_rows,
                  'original_targets_promoted': False}
'''
text = text.replace(old_guard, guard)
start = text.index("    'owned_verifier_requests': {")
end = text.index("    'hidden_global_queue':", start)
text = text[:start] + "    'owned_verifier_requests': verifier_state,\n" + text[end:]
text = text.replace("'fresh_actual_verdict': 'NOT_SUBMITTED', 'actual_service_calls': 0,",
                    "'fresh_actual_verdict': inp['actual_fresh_verdict'], 'actual_service_calls': len(fresh_started),")
text = text.replace("'fresh_review_meaning': 'Actual event stream checked: no service call or return exists; no verdict claimed.',",
                    "'fresh_review_meaning': inp['fresh_review_meaning'],")
text = text.replace("    write(A / name, text.replace('{{EXIT_TIME}}', ending['at']).replace('{{FINAL_OBSERVATION}}', now))",
                    "    if name in inp.get('byte_exact_documents', {}):\n"
                    "        source = P / inp['byte_exact_documents'][name]\n"
                    "        assert not (A / name).exists()\n"
                    "        (A / name).write_bytes(source.read_bytes())\n"
                    "    else:\n"
                    "        write(A / name, text.replace('{{EXIT_TIME}}', ending['at']).replace('{{FINAL_OBSERVATION}}', now))")
text = text.replace("'fresh': 'NOT_SUBMITTED',", "'fresh': inp['actual_fresh_status'],")
target = H / 'finalize_root.py'
assert not target.exists()
compile(text, str(target), 'exec')
target.write_bytes(text.encode('utf-8'))
receipt = H / 'FINALIZER_ADAPTATION.json'
assert not receipt.exists()
receipt.write_text(json.dumps({
    'schema': 'c101-existing-finalizer-adaptation-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'source': str(source), 'source_sha256': hashlib.sha256(raw).hexdigest(),
    'target_sha256': hashlib.sha256(target.read_bytes()).hexdigest(),
    'actual_supported_pause_native_exit_all_five_closes_frozen_hash_and_root_review_guards_preserved': True,
    'no_service_assumption_replaced_with_exact_completed_call_binding_guard': True,
    'original_targets_must_remain_UNRESOLVED': True,
    'remote_Git_model_Goal_or_config_actions': 0,
    'finalizer_not_yet_executed': True,
}, indent=2) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({'existing_finalizer_ready': True, 'finalization_performed': False}))
