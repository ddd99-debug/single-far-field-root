"""Root-run exclusive staging only. No native launch, subprocess or mathematical run."""
from pathlib import Path
import json,hashlib,sys,argparse,datetime
R=Path(__file__).resolve().parent;B=R.parent.parent;W=B/'.runtime/generation';PID='relay001/continuation_016_explicit_source'
a=argparse.ArgumentParser();a.add_argument('--stage',action='store_true');opt=a.parse_args()
plan=json.loads((R/'FROZEN_PLAN.json').read_bytes());assert plan['problem_id']==PID and plan['workspace']==str(W)
H=lambda b:hashlib.sha256(b).hexdigest();files={}
allowed=['data/'+PID+'.md','data/'+PID+'.refs/','logs/'+PID+'/preparation/']
for x in plan['files']:
 n=x['path'];assert n==allowed[0] or any(n.startswith(z) for z in allowed[1:]);p=R/'payload'/n;dest=W/n;assert dest.resolve().is_relative_to(W.resolve());b=p.read_bytes();assert len(b)==x['bytes'] and H(b)==x['sha256'];assert not dest.exists(),dest;files[n]=b
assert {p.relative_to(R/'payload').as_posix() for p in (R/'payload').rglob('*') if p.is_file()}==set(files)
for p in [W/'data'/f'{PID}.md',W/'data'/f'{PID}.refs',W/'logs'/PID,W/'results'/PID,W/'memory'/PID]:assert not p.exists(),p
refs='data/'+PID+'.refs/';binding=json.loads(files[refs+'REFS_BINDINGS.json']);assert H((W/'AGENTS.md').read_bytes())==binding['actual_generation_contract']['sha256']
for x in plan['source_checks']:
 b=Path(x['source_path']).read_bytes();assert len(b)==x['bytes'] and H(b)==x['sha256'];assert files[x['staged_workspace_path']]==b
assert files['data/'+PID+'.md'].split(b'## New matching native task: independent continuation research')[0] == Path(binding['original_problem']['source_path']).read_bytes()+b'\n\n'
if opt.stage:
 for p in [W/'data'/f'{PID}.refs',W/'logs'/PID]:p.mkdir(parents=True,exist_ok=False)
 for n,b in files.items():
  p=W/n;p.parent.mkdir(parents=True,exist_ok=True)
  with p.open('xb') as f:f.write(b)
  assert p.read_bytes()==b
 receipt={'status':'ROOT_STAGED_NOT_LAUNCHED','at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':len(files),'plan_sha256':H((R/'FROZEN_PLAN.json').read_bytes()),'native_model_started':False,'native_memory_created':False}
 with (R/'ROOT_STAGE_RECEIPT.json').open('xb') as f:f.write((json.dumps(receipt,indent=2)+'\n').encode())
 print(json.dumps(receipt,indent=2))
else:print(json.dumps({'status':'READ_ONLY_PRIVATE_PAYLOAD_CHECK_OK','files':len(files),'generation_tree_changed':False,'native_started':False},indent=2))