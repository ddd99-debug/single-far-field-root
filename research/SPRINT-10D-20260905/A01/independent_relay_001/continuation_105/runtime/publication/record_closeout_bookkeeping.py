"""Record current helper adaptations and actual operational errors separately."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

H = Path(__file__).resolve().parent
A = H.parents[1]
def save(path, value):
    assert not path.exists()
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
now = datetime.now(timezone.utc).isoformat()
names = ['publish_stage.py', 'curate_stage.py', 'c105_contract.py',
    'finalize_root.py', 'build_finalization_input.py',
    'prepare_native_curation_boundary.py', 'record_root_review.py',
    'record_closeout_bookkeeping.py']
save(H / 'CURRENT_STAGE_HELPER_CHANGE.json', {
    'schema': 'c105-current-stage-helper-change-v1', 'observed_utc': now,
    'basis': 'Existing guarded private additive publication flow; current continuation_105 helpers only.',
    'previous_adaptation_receipts': ['HELPER_ADAPTATION.json',
        'CURATION_CURRENT_ADAPTATION.json', 'CURATION_FINAL_ADAPTATION.json'],
    'current_helpers': [{'path': name, 'sha256': hashlib.sha256((H / name).read_bytes()).hexdigest()} for name in names],
    'changes': ['Exact actual combined proof and return bindings; full carrying dependencies and local G1/terminal grades separated',
        'Actual native LOCAL_ONLY entries and all-file checksum schema; complete public corpora kept local',
        'Current explicit root read/correction/Goal/process metadata and author notes preserved',
        'Runtime service-layout and current-only helper source revisions retained separately'],
    'prior_helpers_changed': False, 'new_platform_service_model_Goal_or_remote_requests': 0})
save(A / 'runtime/ROOT_OPERATIONAL_FAILURES.json', {
    'schema': 'c105-root-operational-failures-v1', 'observed_utc': now,
    'exact_receipts': ['publication/CONTRACT_BINDING_TOOL_REPAIR_001.md',
        'SERVICE_BINDING_LAYOUT_ADAPTATION.json', 'ROOT_READ_CHECKPOINT_002.json'],
    'observations': [
        {'operation': 'Initial readonly doctor invocation', 'cause': 'Guessed PowerShell binary absent before execution', 'recovery': 'Located existing bundled PowerShell; same native doctor returned exit0; no install/restart'},
        {'operation': 'Initial generic public-source find/open', 'cause': 'HTTP400/timeouts', 'recovery': 'Primary BM PDF downloaded and parsed/rendered through existing tools; no private proof search payload'},
        {'operation': 'A006 and combined review/helper displays', 'cause': 'Output-budget truncation', 'recovery': 'Carrying assembled proof and both complete reports read in bounded chunks. A006 original and optional old helper are not claimed fully read.'},
        {'operation': 'First current contract-binding helper', 'cause': 'Supplement schema not counted before output', 'recovery': 'Failed source preserved; exact28 dependencies checked against frozen/local/baseline bytes'},
        {'operation': 'Optional path lookups', 'cause': 'adapt_finalizer.py, packet03/ASSEMBLY_RECORD.md and prepare_finalization_input.py absent', 'recovery': 'Actual helpers/CHANGE_AND_SCOPE/current build filename used; no frozen source mutation'},
        {'operation': 'Current native-boundary helper replacement', 'cause': 'apply_patch rejected delete/add operations for the same target', 'recovery': 'No patch mutation occurred; inherited helper preserved. Current helper then written with actual inventory schema and validated18 LOCAL_ONLY entries/all182 native seal entries.'}],
    'proof_service_mathematical_rejections': 0,
    'service_timeout_or_error_inferred': False,
    'author_mathematical_failures': 'Separately preserved in the exact native ATTEMPTS_AND_FAILURES and original author attempts; no acceptance attached retrospectively.',
    'accepted_packet_or_old_source_changes_from_tool_repairs': False,
    'configuration_install_restart_or_database_changes': False})
print(json.dumps({'current_helper_hashes_pinned': len(names),
    'operational_errors_separate_from_mathematics': True,
    'new_model_or_remote_requests': 0}))
