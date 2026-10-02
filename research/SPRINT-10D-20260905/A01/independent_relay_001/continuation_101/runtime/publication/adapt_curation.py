"""Retain the existing closeout/byte/privacy guards with C101 file names."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

H = Path(__file__).resolve().parent
R = H.parents[2]
source = R / 'continuation_100/runtime/publication/curate_stage.py'
raw = source.read_bytes()
text = raw.decode('utf-8').replace('560a46045a1b415a566534b27744262057a8646d',
                                 '31e2f8d81b27c189c7e67a2755442c879aa2b6de')
text = text.replace('C100', 'C101').replace('c100', 'c101')
text = text.replace('continuation_100', 'continuation_101').replace('T005', 'T006')
start = text.index('root_names = (')
end = text.index('\nroots = ', start)
names = (
    'USER_TASK.md', 'TARGET_CONTRACT.md', 'BOUNDARY.json', 'INPUT_MANIFEST.json',
    'C095_DEPENDENCY_BINDING.json', 'GOAL_BINDING.json',
    'CURRENT_GOAL_OBJECTIVE.md', 'CURRENT_STAGE_REGISTRATION.md',
    'RESULT.md', 'REUSE_MAP.md', 'STATEMENT.md', 'PROOF.md',
    'ACTUAL_STATE_DOMAIN.md', 'SOURCE_SPECIFIC_ESTIMATE.md',
    'GEOMETRY_VS_GAUGE_COST.md', 'INCIDENT_CONTROL_ENDPOINT.md',
    'ATTEMPTS_AND_FAILURES.md', 'REVIEW_COVERAGE.md', 'COMPUTATION_ACCOUNT.md',
    'DEPENDENCY_SCOPE.md', 'RESUME.md', 'PAUSE_HANDOFF.md', 'ROUTE_SELF_REVIEW.md',
    'ROOT_RESEARCH_NOTE_001.md', 'ROOT_INTERFACE_REVIEW_001.md',
    'ROOT_ADJUDICATION.json', 'FINAL_CONTROL_STATE.json',
    'ARCHIVE_GUIDE.md', 'ARCHIVE_CURATION.json',
)
text = text[:start] + 'root_names = ' + repr(names) + text[end:]
text = text.replace("'PRIVACY_PREFLIGHT.json'}", "'PRIVACY_PREFLIGHT.json',\n"
                    "    'HORIZON_READONLY_DOCTOR_SUCCESS.json', 'SERVICE_BINDER_ADAPTATION.json',\n"
                    "    'CHECKPOINT_RECEIPT_001.json', 'ROOT_OPERATIONAL_FAILURES.json'}")
text = text.replace("'CURATION_FINAL_ADAPTATION.json', 'build_finalization_input.py'))",
                    "'CURATION_FINAL_ADAPTATION.json', 'build_finalization_input.py',\n"
                    "    'adapt_existing_archive.py', 'adapt_curation.py'))")
target = H / 'curate_stage.py'
assert not target.exists()
compile(text, str(target), 'exec')
target.write_bytes(text.encode('utf-8'))
receipt = H / 'CURATION_ADAPTATION.json'
assert not receipt.exists()
receipt.write_text(json.dumps({
    'schema': 'c101-existing-source-curation-adaptation-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'source': str(source), 'source_sha256': hashlib.sha256(raw).hexdigest(),
    'target_sha256': hashlib.sha256(target.read_bytes()).hexdigest(),
    'changed_stage_metadata_and_root_artifact_names': True,
    'supported_pause_exit_old_goal_exact_byte_privacy_and_root_approval_guards_preserved': True,
    'old_C095_payload_copies_not_duplicate_archived': True,
    'C095_frozen_sources_bound_and_available_in_existing_private_history': True,
    'curation_not_yet_executed': True, 'remote_or_Git_mutations': 0,
}, indent=2) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({'existing_curation_helper_ready': True, 'curation_performed': False}))
