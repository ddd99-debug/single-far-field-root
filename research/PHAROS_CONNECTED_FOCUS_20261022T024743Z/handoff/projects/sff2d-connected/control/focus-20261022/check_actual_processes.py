"""Read-only, own-project process observation. No runtime state mutations."""
import datetime
import json
from pathlib import Path
import subprocess

root='/home/ddd/src/Pharos/runtime/projects/sff2d-connected'
rows=[]
for line in subprocess.check_output(['ps','-eo','pid=,ppid=,args='], text=True).splitlines():
    parts=line.strip().split(None,2)
    if len(parts)!=3:
        continue
    pid,ppid,args=parts
    worker=('-m pharos.execution '+root+'/workers/') in args
    helper=('pharos sub sff2d-connected/' in args and '/bin/bash -c' not in args)
    model=('codex exec' in args and any(root+'/'+d+'/' in args for d in ['workers','subagents','verifier']))
    if (worker or helper or model) and not ('check_actual_processes.py' in args or 'apply_patch' in args):
        rows.append({'pid':int(pid),'ppid':int(ppid),'command':args,
                     'kind':'worker_wrapper' if worker else 'helper_wrapper' if helper else 'model_process'})
result={'observed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'active_processes':rows, 'research_and_audit_clear':not rows,
        'excludes':'main and idle project services; ops owns their shutdown after final readiness'}
p=Path(root)/'control/focus-20261022/PROCESS_OBSERVATION.json'
p.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False,indent=2))
