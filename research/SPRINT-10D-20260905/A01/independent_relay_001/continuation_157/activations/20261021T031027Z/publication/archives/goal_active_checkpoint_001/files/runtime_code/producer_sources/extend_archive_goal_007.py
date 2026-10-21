"""Append exact public C157 Goal-amendment evidence to the existing archive.
No remote mutation, hidden transcript export or other-Goal objective export.
"""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,ast
A=Path(__file__).resolve().parents[2];P=A/'publication';p=P/'archive_nonmodel_002.py'
raw=p.read_bytes();backup=P/'archive_nonmodel_002.before_goal_extension003.py'
assert not backup.exists();backup.write_bytes(raw)
s=raw.decode('utf8')
needle="    # Additional exact C157 carrying checks and complete-box result."
assert needle in s
s=s.replace(needle,"""    if re.fullmatch(r'AUTHOR_SERIAL_PIPELINE_RUN_[0-9]+\\.jsonl',name):
        return True
    if re.fullmatch(r'AUTHOR_(PIPELINE|PACKAGE)_FAILURE_[0-9]+\\.txt',name):
        return True
""" + needle,1)
s=s.replace("for name in ('native_controller_001.py','native_controller_002.py'):",
 "for name in ('native_controller_001.py','native_controller_002.py','native_controller_003.py','goal_resource_guard_003.py'):",1)
needle="    add('archiver/archive_nonmodel_002.py',Path(__file__))"
assert needle in s
s=s.replace(needle,"""    # This Goal belongs only to C157. Its objective is the user's scoped task,
    # not an old/private Goal or hidden model instruction.
    for p in sorted((RUN/'runtime/goal_amendment').glob('*')):
        if p.is_file() and p.suffix in ('.json','.py','.md','.sha256'):
            add('goal_amendment/'+p.name,p)
    for p in sorted((RUN/'runtime/controller003').glob('C157_GOAL_*.json')):
        add('controller003/'+p.name,p)
    for p in sorted((RUN/'runtime/controller003').glob('GOAL_*.json')):
        add('controller003/'+p.name,p)
    for name in ('READY.json','HEARTBEAT.json','RESOURCE_STOP_RESULT.json','CLOSED.json'):
        p=RUN/'runtime/resource_guard003'/name
        if p.exists():add('resource_guard003/'+name,p)
    for name in ('WATCHDOG_CLOSE.json','RESOURCE_GUARD_CLOSE.json'):
        p=RUN/'runtime'/name
        if p.exists():add('runtime/'+name,p)
""" + needle,1)
s=s.replace("research: archive Rethlas C157 scoped source-defect checkpoint ",
            "research: archive Rethlas C157 actual-trace and execution evidence ")
ast.parse(s);p.write_bytes(s.encode('utf8'))
rec={'at':datetime.now(timezone.utc).isoformat(),'previous_sha256':hashlib.sha256(raw).hexdigest(),
 'current_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
 'preserved_source':backup.name,
 'scope':'Add C157-only Goal requests/returns/readbacks, no-deadline resource guard, controller003 and ordinary serial-pipeline evidence. No unrelated Goal objectives or transcripts.',
 'remote_mutations':0}
(P/'ARCHIVER_C157_EXTENSION_003.json').write_text(json.dumps(rec,indent=2)+'\n',encoding='utf8')
print(json.dumps(rec))

