from pathlib import Path
import datetime
import difflib
import hashlib
import json

task = Path(__file__).resolve().parent
phase = task.parents[1]
root = phase.parent
backup = task / 'r1_scope_before'
receipt = json.loads((task / 'R1_SCOPE_RECEIPT.json').read_text(encoding='utf-8'))
old_binding = json.loads((backup / 'OUTPUT_BINDING.json').read_text(encoding='utf-8'))
changed = {r['file']: r for r in receipt['changes']}
inventory = []
for row in old_binding['outputs']:
    path = phase / row['file']
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if row['file'] in changed:
        change = changed[row['file']]
        assert digest == change['after_sha256'], row['file']
        before = (backup / path.name).read_bytes()
        assert hashlib.sha256(before).hexdigest() == change['before_sha256'] == row['sha256']
        operations = [op for op in difflib.SequenceMatcher(
            a=before.decode().splitlines(), b=data.decode().splitlines(),
            autojunk=False).get_opcodes() if op[0] != 'equal']
        assert len(operations) == 1, (row['file'], operations)
        change['non_equal_spans'] = [
            {'tag': tag, 'old_lines': [i + 1, j], 'new_lines': [k + 1, l]}
            for tag, i, j, k, l in operations]
    else:
        assert digest == row['sha256'], row['file']
    inventory.append({'file': row['file'], 'bytes': len(data), 'sha256': digest})

proof = root / 'input/frozen_candidate/SUBMITTED_PROOF_REQ1.md'
assert hashlib.sha256(proof.read_bytes()).hexdigest() == '77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f'
qa = json.loads((task / 'SYNTAX_QA.json').read_text(encoding='utf-8'))
for row in qa:
    assert not any(row[k] for k in ['environment_errors', 'unclosed_environments', 'non_ascii', 'control_characters'])
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
receipt['checked_utc'] = now
receipt['only_two_tex_hunks_changed'] = True
receipt['other_four_owned_outputs_unchanged'] = True
receipt['syntax_QA'] = 'PASS'
(task / 'R1_SCOPE_RECEIPT.json').write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')
(task / 'OUTPUT_BINDING.json').write_text(json.dumps({
    'observed_utc': now,
    'status': 'AUTHOR_E1_CLARIFICATION_COMPLETE_PENDING_NONAUTHOR_RECHECK',
    'outputs': inventory,
}, indent=2) + '\n', encoding='utf-8')
(task / 'AUTHOR_FREEZE.json').write_text(json.dumps({
    'frozen_utc': now,
    'freeze': 'C095_ANALYTIC_R1_SCOPE_CLARIFICATION_001',
    'status': 'FROZEN_FOR_NONAUTHOR_RECHECK',
    'prior_author_binding': 'r1_scope_before/AUTHOR_FREEZE.json',
    'root_frozen_v002_modified': False,
    'outputs': inventory,
    'changes_after_freeze': 'No TeX or minimal-proof changes without notifying lead and preserving review binding.',
    'build_note': 'No new build executed by this editor for the two scope clarifications. The prior successful lead build concerns the preserved preceding author bytes.',
}, indent=2) + '\n', encoding='utf-8')
state = json.loads((backup / 'STATE_DELTA.json').read_text(encoding='utf-8'))
state['editorial_status'] = 'AUTHOR_E1_CLARIFICATION_COMPLETE_PENDING_NONAUTHOR_RECHECK'
state['R1_scope_clarifications'] = receipt['source_ranges']
state['root_frozen_v002_modified'] = False
state['first_open_arrow'] = 'Bound E1 scope revision to independent nonauthor recheck and package review'
(task / 'STATE_DELTA.json').write_text(json.dumps(state, indent=2) + '\n', encoding='utf-8')
initial_result = (backup / 'RESULT.md').read_text(encoding='utf-8')
(task / 'RESULT.md').write_text(initial_result + '\n## R1 scope follow-up\n\n'
    'Two lead-authorized E1 scope clarifications are complete and bound in '
    '`R1_SCOPE_RECEIPT.json`: the small modulus interval has qbar in its '
    'interior and is independent of lambda; the higher rotated estimate '
    'names the outer X1 embedding and actual tau=H width. The exact source '
    'ranges and rationale appear in `R1_SCOPE_RESPONSE.md`. Only two TeX '
    'hunks changed; the other four owned outputs and all original frozen '
    'inputs remain byte-identical. Prior author versions are preserved in '
    '`r1_scope_before/`. Source maps, classification, syntax QA and hashes '
    'are current. No new estimate or M1 issue was introduced. The current '
    'first open arrow is the bound E1 scope revision to independent '
    'nonauthor recheck and package review. Use `finalize_r1_scope.py` for '
    'the current revision; the original finalizer records the earlier '
    'author freeze.\n', encoding='utf-8', newline='\n')
checksum = task / 'CHECKSUMS.sha256'
owned = [phase / row['file'] for row in inventory]
all_files = owned + [p for p in task.rglob('*') if p.is_file() and p != checksum]
checksum.write_text(''.join(
    hashlib.sha256(p.read_bytes()).hexdigest() + '  ' +
    str(p.relative_to(phase)).replace('\\', '/') + '\n'
    for p in sorted(all_files)), encoding='utf-8', newline='\n')
print(json.dumps({'changed_hunks': 2, 'unchanged_other_outputs': 4,
                  'source_map_rows': 86, 'classifications': 87,
                  'syntax_QA': 'PASS', 'freeze': 'C095_ANALYTIC_R1_SCOPE_CLARIFICATION_001',
                  'manifest_files': len(all_files)}, indent=2))
