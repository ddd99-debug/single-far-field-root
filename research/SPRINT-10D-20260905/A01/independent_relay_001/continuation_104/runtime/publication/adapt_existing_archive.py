"""Copy established private additive archive helpers into C104; no execution.

No model, Goal, service, Git ref/index or API mutation. Prior helpers stay frozen.
Current proof/review/curation adjudication is still required.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
H=Path(__file__).resolve().parent
A=H.parents[1]
R=A.parent
previous=R/'continuation_103'
oldbase='b599fe11b39db1be34a4dedc92e6807c8d256107'
base='2cf802afbfcf469bbb0663b1fb6499ac0c0128c6'
rows=[]
for old,new in [
 ('runtime/publication/publish_stage.py','runtime/publication/publish_stage.py'),
 ('runtime/publication/c103_contract.py','runtime/publication/c104_contract.py'),
 ('runtime/publication/curate_stage.py','runtime/publication/curate_stage.py'),
 ('runtime/publication/finalize_root.py','runtime/publication/finalize_root.py'),
 ('runtime/audit_actual_service_binding.py','runtime/audit_actual_service_binding.py'),
]:
    source=previous/old
    raw=source.read_bytes()
    text=raw.decode('utf-8').replace(oldbase,base)
    text=text.replace('automatic_C104','automatic_C105')
    text=text.replace('continuation_103','continuation_104').replace('T008','T009')
    text=text.replace('c103','c104').replace('C103','C104').replace('stage103.index','stage104.index')
    if new.endswith('publish_stage.py'):
        text=text.replace("old_tail='<!-- A01-C102-T -->\\nC102: #89; CB/SC UNRESOLVED.'",
                          "old_tail='<!-- A01-C103-T -->\\nC103: #89; CB/SC UNRESOLVED.'")
        text=text.replace('Archive C104 zero-control research and complete source-center mirror-route exclusion',
                          'Archive C104 joint spectral and actual radiation research')
    if new.endswith('finalize_root.py'):
        text=text.replace("assert inp['grade'] == 'NO_NEW_TERMINAL_BRIDGE'",
                          "assert inp['grade'] in ('NO_NEW_TERMINAL_BRIDGE', 'ACTUAL_MECHANISM_OBSTRUCTION')")
    destination=A/new
    assert not destination.exists(),destination
    destination.write_text(text,encoding='utf-8',newline='\n')
    rows.append({'source':str(source),'source_sha256':hashlib.sha256(raw).hexdigest(),
                 'destination':str(destination),'destination_sha256':hashlib.sha256(destination.read_bytes()).hexdigest()})
receipt={'schema':'c104-existing-private-archive-adaptation-v1',
 'at_utc':datetime.now(timezone.utc).isoformat(),'baseline':base,'files':rows,
 'new_platform':False,'old_helpers_changed':False,'executed':False,
 'current_final_scope_and_privacy_adjudication_required':True,
 'Git_API_Goal_model_or_service_requests':0}
target=H/'HELPER_ADAPTATION.json'
assert not target.exists()
target.write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'copied_helpers':len(rows),'Git_API_Goal_model_or_service_requests':0}))
