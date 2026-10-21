from pathlib import Path
import hashlib,json
from datetime import datetime,timezone
A=Path(__file__).resolve().parents[2];P=A/'publication';p=P/'archive_nonmodel_002.py'
raw=p.read_bytes();backup=P/'archive_nonmodel_002.before_goal_extension004.py'
assert not backup.exists();backup.write_bytes(raw);s=raw.decode('utf8')
mark="    # Additional exact C157 carrying checks and complete-box result."
assert mark in s
s=s.replace(mark,"""    if name in ('C157_GOAL_CONTINUATION_RELEASE.json','SERIAL_COMPUTATION_LAUNCH_003.json',
                'SERIAL_RELEASE_PREFLIGHT_003.json','MANIFEST_REFRESH_PREFLIGHT_004.json'):
        return True
""" +mark,1)
s=s.replace("'native_controller_003.py','goal_resource_guard_003.py'):",
            "'native_controller_003.py','native_controller_004.py','goal_resource_guard_003.py'):",1)
s=s.replace("    for p in sorted((RUN/'runtime/controller003').glob('C157_GOAL_*.json')):\n        add('controller003/'+p.name,p)\n    for p in sorted((RUN/'runtime/controller003').glob('GOAL_*.json')):\n        add('controller003/'+p.name,p)",
"""    for directory in sorted((RUN/'runtime').glob('controller[0-9][0-9][0-9]')):
        for pattern in ('C157_GOAL_*.json','GOAL_READ_*.json','GOAL_SET_*.json','CONTINUATION_STEER_*.json'):
            for p in sorted(directory.glob(pattern)):
                add(directory.name+'/'+p.name,p)""",1)
# Track preparation source byte changes; no remote operation and no proof alteration.
p.write_bytes(s.encode('utf8'))
r={'at':datetime.now(timezone.utc).isoformat(),'previous_sha256':hashlib.sha256(raw).hexdigest(),
 'current_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'preserved_source':backup.name,
 'scope':'Actual same-thread native Goal auto-continuation correction, controller004 and serial-job launch binding. No old/private Goal or transcript export.',
 'remote_mutations':0}
(P/'ARCHIVER_C157_EXTENSION_004.json').write_text(json.dumps(r,indent=2)+'\n',encoding='utf8')
print(json.dumps(r))

