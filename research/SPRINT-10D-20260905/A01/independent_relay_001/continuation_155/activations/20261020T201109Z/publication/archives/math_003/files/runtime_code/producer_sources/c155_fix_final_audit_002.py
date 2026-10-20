from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_155/activations/20261020T201109Z');R=A/'runtime'
old=Path('G:/c155_final_audit_and_snapshot_001.py');s=old.read_text(encoding='utf8').replace("encoding='utf8-sig'","encoding='utf-8-sig'")
p=Path('G:/c155_final_audit_and_snapshot_002.py');assert not p.exists();p.write_text(s,encoding='utf8',newline='\n')
failure={'at':datetime.now(timezone.utc).isoformat(),'operation':'final input audit 001','error_type':'LookupError','error':'unknown encoding: utf8-sig','failed_script_sha256':hashlib.sha256(old.read_bytes()).hexdigest(),'mathematical_failure':False,'remote_writes_before_failure':0,'accidental_following_local_snapshot':'math_001 was created by a following shell command despite the audit failure; it is abandoned and must not be published.','frozen_proof_bytes_changed':False,'repair':'Use standard utf-8-sig; run dependent audit and snapshot as separate observed operations.'}
(R/'FINAL_AUDIT_FAILURE_001.json').write_text(json.dumps(failure,indent=2)+'\n',encoding='utf8')
(A/'publication/snapshots/math_001/ABANDONED.json').write_text(json.dumps(failure,indent=2)+'\n',encoding='utf8')
p=R/'finish_c155_controls_001.py';s=p.read_text(encoding='utf8').replace('assert "math_001" in last["readback_file"]','assert "math_002" in last["readback_file"]');p.write_text(s,encoding='utf8',newline='\n')
p=A/'publication/archive_nonmodel_002.py';s=p.read_text(encoding='utf8').replace("'CLOSEOUT_PREPARATION_BINDING.json','PREVIOUS_MODEL_PROCESS_READBACK_002.json'):","'CLOSEOUT_PREPARATION_BINDING.json','PREVIOUS_MODEL_PROCESS_READBACK_002.json','FINAL_AUDIT_FAILURE_001.json'):");p.write_text(s,encoding='utf8',newline='\n')
print('Failure preserved; unuploaded math_001 abandoned; new audit prepared without changing any frozen mathematical input.')
