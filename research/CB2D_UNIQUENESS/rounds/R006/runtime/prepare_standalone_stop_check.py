"""Preserve the first closure probe and prepare a standalone repeat; no stop action."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
R=Path(__file__).resolve().parent
source=R/'inspect_stop_state.py'
dest=R/'verify_final_stop_002.py'
assert not dest.exists()
dest.write_text(source.read_text(encoding='utf-8').replace('STOP_EVIDENCE.json','FINAL_STOP_EVIDENCE_002.json'),encoding='utf-8',newline='\n')
first=R/'prepare_final_closure_first_attempt.py'
assert not first.exists()
first.write_bytes((R/'prepare_final_closure.py').read_bytes())
record={'at_utc':datetime.now(timezone.utc).isoformat(),
 'first_closure_call':'public tool chunk b0c518 returned AssertionError at the stop-check gate before any closure stage/commit',
 'first_observation':'FINAL_STOP_EVIDENCE.json retained: port closed and old owned PIDs absent, but two matching Python processes created during this archival command were included by the broad R006-path query',
 'response':'Do not kill any such process. The enclosing archival command has returned; repeat the same read-only check standalone with a distinct output file.',
 'original_probe_unchanged':True,'first_probe_sha256':hashlib.sha256((R/'FINAL_STOP_EVIDENCE.json').read_bytes()).hexdigest(),
 'new_probe':dest.name,'new_probe_sha256':hashlib.sha256(dest.read_bytes()).hexdigest()}
(R/'CLOSURE_FIRST_CHECK_NOTE.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,ensure_ascii=False))
