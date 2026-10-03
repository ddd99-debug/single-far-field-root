"""Retarget the established curator to the current adjudicated document inventory.

Only the unexecuted current helper is edited. No historical source, model, service,
Goal, Git ref/index or remote request. Run the curator only after actual closeout.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
H=Path(__file__).resolve().parent
target=H/'curate_stage.py';raw=target.read_bytes();text=raw.decode('utf-8')
start=text.index("root_names = (")
end=text.index("\nroots = ",start)
text=text[:start]+'''static_root_names = (
    'USER_TASK.md', 'NATIVE_STAGE_PROMPT.md', 'TARGET_CONTRACT.md',
    'BOUNDARY.json', 'NATIVE_ARCHIVE_BOUNDARY.json', 'INPUT_MANIFEST.json',
    'INPUT_INCREMENT_001.json', 'INPUT_INCREMENT_002.json', 'HISTORY_SOURCE_NOTICE_001.md',
    'C095_DEPENDENCY_BINDING.json', 'GOAL_BINDING.json',
    'CURRENT_GOAL_OBJECTIVE.md', 'CURRENT_STAGE_REGISTRATION.md',
    'ROOT_JOINT_LINEARIZATION_NOTE_001.md', 'ROOT_MONOPOLE_TEST_002.md',
    'ROOT_MONOPOLE_LIMIT_ADDENDUM_003.md', 'ROOT_MONOPOLE_SCOPE_CORRECTION_004.md',
    'ROOT_ADJUDICATION.json', 'FINAL_CONTROL_STATE.json', 'ARCHIVE_CURATION.json',
)
root_names = tuple(sorted(set(static_root_names) |
    set(load(H / 'FINALIZATION_INPUT.json')['documents']) |
    {name for name in ('STATE_DELTA.json', 'DEPENDENCY_GRAPH.mmd') if (A / name).exists()}))
''' + text[end:]
text=text.replace("'ROOT_NOTE_INPUT_BINDING.json', 'ROOT_CURRENT_SOURCE_REVIEW.json'",
                  "'ROOT_NOTE_INPUT_BINDING.json', 'ROOT_CURRENT_SOURCE_REVIEW.json', "
                  "'ROOT_CHECKPOINT_90MIN_001.json', 'ROOT_LOOKUP_ERRORS_002.json', "
                  "'ROOT_TOOL_ERROR_001.json', 'RUNTIME_HEALTH.json', 'INITIAL_EXECUTION_RECEIPT.json'")
text=text.replace("'CURRENT_STAGE_HELPER_CHANGE.json', 'record_root_review.py'",
                  "'CURRENT_STAGE_HELPER_CHANGE.json', 'record_root_review.py', "
                  "'prepare_current_curation.py', 'CURATION_CURRENT_ADAPTATION.json'")
target.write_text(text,encoding='utf-8',newline='\n')
receipt=H/'CURATION_CURRENT_ADAPTATION.json';assert not receipt.exists()
receipt.write_text(json.dumps({'schema':'c104-current-curation-adaptation-v1',
 'observed_utc':datetime.now(timezone.utc).isoformat(),
 'previous_current_helper_sha256':hashlib.sha256(raw).hexdigest(),
 'adapted_helper_sha256':hashlib.sha256(target.read_bytes()).hexdigest(),
 'scope':'Current root document inventory, root mathematical proposals/corrections and actual checkpoint/lookup receipts; historical helpers stay unchanged.',
 'curator_executed':False,'Git_API_Goal_model_or_service_requests':0},indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'current_helper_inventory_adapted':True,'remote_or_model_requests':0}))
