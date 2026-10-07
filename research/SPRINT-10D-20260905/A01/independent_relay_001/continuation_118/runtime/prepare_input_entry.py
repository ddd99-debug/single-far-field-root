"""Adapt exact existing input/finite-entry sources; no Goal mutation or model test."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1];OLD=A.parent/'continuation_117'
sha=lambda b:hashlib.sha256(b).hexdigest()
def new(p,b):
    assert not p.exists(),str(p)
    p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
def js(p,v):new(p,(json.dumps(v,ensure_ascii=False,indent=2)+'\n').encode())
src=OLD/'runtime/initialize_stage.py'
s=src.read_text(encoding='utf-8')
s=s.replace('c117','c118').replace('C117','C118').replace('continuation_116','continuation_117').replace('C116','C117').replace('T022','T023')
s=s.replace('2958c1110f73ee3bc1afc0edc7f8f4a035d5c5b6','dd1c01d1ab9afba4d86927998f8b404a08c9c816')
s=s.replace('2026-10-06T03:25:26+00:00','2026-10-06T08:09:10+00:00')
s=s.replace('C118_FREE_CONTROL_DRIFT_AND_NORMALIZED_FAMILY_TASK.md','C118_FULL_GEOMETRY_CONTROL_RESPONSE_AND_PROTECTED_STEP_TASK.md')
raw=Path('C:/Users/dell/Downloads/C118_FULL_GEOMETRY_CONTROL_RESPONSE_AND_PROTECTED_STEP_TASK.md').read_bytes()
s=s.replace('4b2694ac4fc03f05dea4b43cc8b100db6691eff50459556ea02c9be1b4b07652',sha(raw))
s=s.replace('"automatic_C118":False','"automatic_C119":False')
i=s.index('names=[');j=s.index('for rel in dict.fromkeys(names):',i)
names='''names=["RESULT.md","RESUME.md","ROOT_MATHEMATICAL_ADJUDICATION.md","ROOT_READ_SCOPE.md","VERIFICATION_DISPOSITION.md"]
names.extend(f.relative_to(OLD).as_posix() for f in sorted((OLD/"topology_T022").rglob("*.md")) if "prompt_lineage" not in f.parts)
'''
s=s[:i]+names+s[j:]
s=s.replace('fixed labels, free real controls, complete walls/source/geometry and terminal control map. No C118.','complete -W+v / both-source actual vector response with all tails and nonlinear budgets. No C119.')
s=s.replace('C117 bounded finding with separate qualification; all old carrying premises explicitly retained','C117 AUTHOR_RESEARCH only; independently reconstruct before carrying, no verdict inheritance')
new(A/'runtime/initialize_stage.py',s.encode())
for name in ('launch_native.py','snapshot_remote.py'):
    f=OLD/'runtime'/name;x=f.read_text(encoding='utf-8')
    x=x.replace('c117','c118').replace('C117','C118').replace('T022','T023').replace('2958c1110f73ee3bc1afc0edc7f8f4a035d5c5b6','dd1c01d1ab9afba4d86927998f8b404a08c9c816')
    if name=='launch_native.py':x=x.replace("'automatic_C118':False","'automatic_C119':False")
    new(A/'runtime'/name,x.encode())
js(A/'runtime/C118_ENTRY_ADAPTATION.json',{'at':datetime.now(timezone.utc).isoformat(),'sources':[{ 'path':str(OLD/'runtime'/n),'sha256':sha((OLD/'runtime'/n).read_bytes())} for n in ('initialize_stage.py','launch_native.py','snapshot_remote.py')],'changes':'C118 stage/T023/baseline/T0/exact task and prior C117 inputs only; same supported API, permissions, RPC timeout and native UUID; current concurrency3 authors2 reviewers cap4','Goal_resume_claim':False,'new_model_test_requests':0})
print(json.dumps({'task_bytes':len(raw),'task_sha256':sha(raw),'next':'initialize inputs then read-only actual binding before SAME finite native turn'}))
