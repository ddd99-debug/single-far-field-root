"""Record only current helper adaptations and observed operational lookup errors."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

H = Path(__file__).resolve().parent
A = H.parents[1]
def save(path, value):
    assert not path.exists()
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
now = datetime.now(timezone.utc).isoformat()
names = ['publish_stage.py', 'curate_stage.py', 'c104_contract.py', 'finalize_root.py',
    'build_finalization_input.py', 'prepare_native_curation_boundary.py',
    'record_root_review.py', 'record_closeout_bookkeeping.py']
save(H / 'CURRENT_STAGE_HELPER_CHANGE.json', {
    'schema': 'c104-current-stage-helper-change-v1', 'observed_utc': now,
    'basis': 'Existing guarded private additive publication flow; current continuation_104 helpers only.',
    'previous_adaptation_receipts': ['HELPER_ADAPTATION.json', 'CURATION_CURRENT_ADAPTATION.json'],
    'current_helpers': [{'path': name, 'sha256': hashlib.sha256((H / name).read_bytes()).hexdigest()} for name in names],
    'changes': ['Bind actual SERVICE_PROOF rather than standalone PROOF',
        'Explicit final root scope, current proof/read records and mathematical corrections',
        'Discover the actual final LOCAL_ONLY inventory; preserve its seal',
        'Preserve exact fresh-start and operational-failure receipts'],
    'prior_helpers_changed': False, 'new_platform_service_model_Goal_or_remote_requests': 0})
save(A / 'runtime/ROOT_OPERATIONAL_FAILURES.json', {
    'schema': 'c104-root-operational-failures-v1', 'observed_utc': now,
    'earlier_exact_receipts': ['ROOT_TOOL_ERROR_001.json', 'ROOT_LOOKUP_ERRORS_002.json', 'ROOT_BOOKKEEPING_ERROR_003.json'],
    'additional_observations': [
        {'tool_chunk': 'd7a472', 'operation': 'Optional current prepare_native_curation_boundary.py lookup before that helper was created', 'cause': 'File not yet present', 'mutation': False},
        {'tool_chunk': '5ec214', 'operation': 'Optional native CONTRIBUTION_MAP.md lookup', 'cause': 'File absent; actual REUSE_MAP and dependency scope read and preserved', 'mutation': False},
        {'operation': 'First current curator apply_patch context mismatch', 'cause': 'Patch context did not match; exact current context then used', 'mutation_from_failed_patch': False},
        {'operation': 'Combined read outputs c323d1/01576c and dd2ad1', 'cause': 'Tool display budget truncation', 'recovery': 'Required final mathematics/scope files read fully in 31fde7,79c69d,5ec214,4954c6; complete proof/reports already bound by prior full-read receipts. Publication helper later read separately.', 'mathematical_source_bytes_changed': False}],
    'mathematical_rejections': 0,
    'model_or_service_error_inferred': False,
    'configuration_install_restart_or_frozen_source_changes': False})
print(json.dumps({'current_helper_hashes_pinned': len(names), 'operational_errors_separate_from_mathematics': True, 'new_model_or_remote_requests': 0}))
