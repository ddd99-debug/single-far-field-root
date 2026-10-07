from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, runpy

base=Path(__file__).resolve().parent
critical=['STATEMENT.md','PROOF.md','ATTEMPT_AND_FAILURES.md','RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd']
receipt={
 'recorded_utc':datetime.now(timezone.utc).isoformat(),
 'role':'C092 A2',
 'role_status':'bounded_saves_complete_returning',
 'terminal_verdict':'CHECKPOINT',
 'original_status':'UNRESOLVED',
 'candidate_status':'AUTHOR_ONLY_NOT_INDEPENDENTLY_VERIFIED',
 'freeze_scope':'Exact current saturation argument and full failed paired return; no additional variants.',
 'verifier_requests_by_A2':0,
 'active_tool_or_exec_sessions_by_A2':0,
 'descendants_by_A2':0,
 'model_helper_sessions_by_A2':0,
 'new_numerical_scattering_runs_by_A2':0,
 'formalization':'NOT_FORMALIZED',
 'main_selected_route':'Lead/A1 actual far-translation S exclusion, separate from A2 auxiliary strictness result.',
 'critical_file_hashes':{name:hashlib.sha256((base/name).read_bytes()).hexdigest() for name in critical},
 'first_open_arrow':'Force a complete paired Hessian violation from actual nonzero shared residual, or realize a genuine stationary semistable pair.',
 'process_scope':'This receipt covers this A2 role only; it does not claim the root native process has exited.'
}
(base/'TERMINAL_RECEIPT.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
runpy.run_path(str(base/'check_files.py'),run_name='__main__')
print(json.dumps(receipt,indent=2))
