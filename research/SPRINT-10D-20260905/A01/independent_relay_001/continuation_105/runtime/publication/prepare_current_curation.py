"""Adapt only the unexecuted current curator to the C105 artifact inventory.

No historical helper, native proof, Goal, model, Git ref/index or remote mutation.
Finalization and explicit current root adjudication are still required.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

here = Path(__file__).resolve().parent
target = here / 'curate_stage.py'
raw = target.read_bytes()
content = raw.decode('utf-8')
start = content.index('static_root_names = (')
end = content.index('\nroots = ', start)
content = content[:start] + '''static_root_names = (
    'USER_TASK.md', 'NATIVE_STAGE_PROMPT.md', 'TARGET_CONTRACT.md',
    'BOUNDARY.json', 'NATIVE_ARCHIVE_BOUNDARY.json', 'INPUT_MANIFEST.json',
    'INPUT_MANIFEST_SUPPLEMENT_001.json', 'C095_DEPENDENCY_BINDING.json',
    'GOAL_BINDING.json', 'CURRENT_GOAL_OBJECTIVE.md', 'CURRENT_STAGE_REGISTRATION.md',
    'ROOT_PARAMETER_REGULARITY_ATTACK_001.md', 'ROOT_ARC_INTERFACE_ATTACK_002.md',
    'ROOT_SEED_RATIONAL_PHASE_REDUCTION_003.md', 'ROOT_ANALYTIC_BRANCH_SCOPE_TEST_004.md',
    'ROOT_ADJUDICATION.json', 'FINAL_CONTROL_STATE.json', 'ARCHIVE_CURATION.json',
)
root_names = tuple(sorted(set(static_root_names) |
    set(load(H / 'FINALIZATION_INPUT.json')['documents']) |
    {name for name in ('STATE_DELTA.json', 'DEPENDENCY_GRAPH.mmd') if (A / name).exists()}))
''' + content[end:]
marker = "runtime_names.update(file.name for file in (A / 'runtime').glob('ACTUAL_*_BINDING.json'))"
assert marker in content
extra = '''runtime_names.update({
    'ENTRY_ADAPTATION.json', 'ROOT_SCOPE_INPUT_BINDING_005.json',
    'ROOT_STAGED_RESUME_000.md', 'ROOT_OPERATIONAL_FAILURES.json',
    'HORIZON_READONLY_DOCTOR_EXIT.txt', 'HORIZON_READONLY_DOCTOR.stdout.txt',
    'HORIZON_READONLY_DOCTOR.stderr.txt',
    'check_readonly_health.py', 'stage_root_step005.py', 'stage_editorial_scope.py',
    'ROOT_SCOPE_READ_RECEIPT.json', 'ROOT_CHECKPOINT_90MIN_001.json',
})
'''
content = content.replace(marker, extra + marker)
needle = "'record_closeout_bookkeeping.py'))"
assert needle in content
content = content.replace(needle, """'record_closeout_bookkeeping.py',
    'prepare_contract_bindings.failed_001.py', 'CONTRACT_BINDING_TOOL_REPAIR_001.md'))""")
target.write_text(content, encoding='utf-8', newline='\n')
receipt = here / 'CURATION_CURRENT_ADAPTATION.json'
assert not receipt.exists()
receipt.write_text(json.dumps({
    'schema': 'c105-current-curation-adaptation-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'previous_current_helper_sha256': hashlib.sha256(raw).hexdigest(),
    'adapted_helper_sha256': hashlib.sha256(target.read_bytes()).hexdigest(),
    'scope': 'Only current C105 root proposals, precise supplemented input '
             'bindings and actual checkpoint/tool failure receipts. Native '
             'mathematical results remain governed by exact final adjudication.',
    'curator_executed': False, 'old_helpers_changed': False,
    'Git_API_Goal_model_or_service_requests': 0}, indent=2) + '\n',
    encoding='utf-8', newline='\n')
print(json.dumps({'current_helper_inventory_adapted': True,
                  'remote_or_model_requests': 0}))
