"""C119 literal stage adaptation of existing supported entries; no reset or model test."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1];OLD=A.parent/'continuation_118'
sha=lambda b:hashlib.sha256(b).hexdigest()
def new(p,b):
    assert not p.exists(),str(p)
    p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
task=Path('C:/Users/dell/Downloads/C119_FIELD_TRANSPORT_AND_STRONG_RESPONSE_TASK.md').read_bytes()
sources=[]
for name in ('initialize_stage.py','launch_native.py','snapshot_remote.py'):
    p=OLD/'runtime'/name;s=p.read_text(encoding='utf-8')
    sources.append({'path':str(p),'sha256':sha(p.read_bytes())})
    s=s.replace('C118','C119').replace('c118','c119').replace('continuation_117','continuation_118').replace('C117','C118').replace('T023','T024').replace('T022','T023')
    s=s.replace('dd1c01d1ab9afba4d86927998f8b404a08c9c816','52d0461bb7dff49fc4d004d37ed95f0467fb75ca').replace('2026-10-06T08:09:10+00:00','2026-10-06T09:49:19+00:00')
    s=s.replace('C119_FULL_GEOMETRY_CONTROL_RESPONSE_AND_PROTECTED_STEP_TASK.md','C119_FIELD_TRANSPORT_AND_STRONG_RESPONSE_TASK.md')
    s=s.replace('3d78650db477e573e20d6be93bd16947097e6a83553a94d05e8a98f0305c72c7',sha(task))
    s=s.replace('"automatic_C119":False','"automatic_C120":False').replace("'automatic_C119':False","'automatic_C120':False")
    if name=='initialize_stage.py':
        s=s.replace('"VERIFICATION_DISPOSITION.md"]','"VERIFICATION_DISPOSITION.md"]')
        s=s.replace('complete -W+v / both-source actual vector response with all tails and nonlinear budgets. No C119.','same actual field, two-wall transport, full-tail correlation and strong wall budget. No C120.')
        # The post-archive resume is a real local observation, not in its own frozen commit.
        mark='manifest={"schema"'
        k=s.index(mark)
        add="""for rel in ('RESUME_POST_ARCHIVE004.md','FINAL_STAGE_READBACK.json'):
    f=OLD/rel;b=f.read_bytes();dst='inputs/c119/C118/'+rel;new(G/dst,b)
    entries.append({'source_commit':None,'source_local_path':str(f),'staged_path':dst,'bytes':len(b),'sha256':sha(b),'reuse_status':'LOCAL genuine post-archive recovery observation, no acceptance inheritance'})
"""
        s=s[:k]+add+s[k:]
    new(A/'runtime'/name,s.encode('utf-8'))
new(A/'runtime/C119_ENTRY_ADAPTATION.json',(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'sources':sources,'task_bytes':len(task),'task_sha256':sha(task),'changes':'Stage T024/C119, baseline, T0, exact task and C118 inputs only. Same UUID, supported APIs, permissions,60s RPC and highest requests; no configuration edits. Local postarchive observation accurately distinguished.'},ensure_ascii=False,indent=2)+'\n').encode())
print(json.dumps({'task_bytes':len(task),'task_sha256':sha(task),'T0':'2026-10-06T09:49:19+00:00'}))
