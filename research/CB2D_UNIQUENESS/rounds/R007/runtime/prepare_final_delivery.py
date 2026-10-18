"""Select only completed public R007 artifacts for fixed-commit delivery."""
from publication import *
import re
tag='FINAL_DELIVERY';files=[];index=[];known={}
terminal=json.loads((D/'TERMINAL_STATUS.json').read_text(encoding='utf-8'))
assert terminal['goal_status']=='paused' and terminal['automatic_next_round'] is False
post=json.loads((R/'POST_CLOSE_PROCESS_OBSERVATION_002.json').read_text(encoding='utf-8'))
assert post['no_remaining_R007_command_matches'] and post['no_live_registered_owned_identity']
for name in git('ls-files','--',PREFIX+'results/frozen',PREFIX+'reviews').decode().splitlines():
 p=REPO/name
 if p.is_file():known.setdefault((p.name,hashlib.sha256(p.read_bytes()).hexdigest()),name)
for stage in ['C_SOURCE_CLASS_005','MAIN_005']:
 base=ROOT/'results/frozen'/stage
 assert (R/'dispatches'/stage/'COMPLETION.json').is_file() and (base/'FROZEN_MANIFEST.json').is_file()
 for p in sorted(base.rglob('*')):
  if not p.is_file():continue
  sha=hashlib.sha256(p.read_bytes()).hexdigest();key=(p.name,sha);own=p.relative_to(REPO).as_posix();canonical=known.get(key,own)
  index.append({'snapshot_path':own,'archive_path':canonical,'sha256':sha,'bytes':p.stat().st_size,'same_bytes_reused':canonical!=own})
  if canonical==own:files.append(p);known[key]=own
put(D/'FINAL_DELIVERY_OBJECT_INDEX.json',{'at_utc':now(),'objects':index,'rule':'Exact frozen manifests preserved; unchanged entries resolve to same filename and SHA256 canonical objects.'})
for base in (R/'dispatches').iterdir():
 if not base.is_dir() or not (base/'DISPATCH.json').exists():continue
 for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','COMPLETION.json','FINAL.md','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json','PUBLIC_EVENTS.jsonl','PUBLIC_EXPORT_SCOPE.json','stderr.log']:
  p=base/name;assert p.is_file(),p;files.append(p)
for folder in [D,ROOT/'results/native_memory_delta',ROOT/'input/prompts',R/'owned',R/'sessions']:
 files += [p for p in folder.rglob('*') if p.is_file() and '__pycache__' not in p.parts]
files+=list(R.glob('*.py'))
files += [ROOT/n for n in ['REPORT.md','RESULT.md','RESUME.md','DEPENDENCIES.md','REVIEW_SCOPE.md','PROOF_INVENTORY.md','PROOF_INVENTORY.json']]
files += list(R.glob('*_INPUT_BINDING.json'))+list(R.glob('MAIN_INPUT_DELIVERY_*.json'))
for name in ['RUN_CLOCK.json','ACTIVATION_BINDING.json','DISPATCH_GATE.json','EARLY_CLOSE_REQUEST.json',
 'DEADLINE_GATE_READBACK.json','DEADLINE_OWNED_STOP.json','DEADLINE_GOAL_PAUSE_READBACK.json','FINAL_GOAL_TOOL_RETURN.json',
 'WATCHDOG_ARMED.json','WATCHDOG_FINISHED.json','POST_CLOSE_PROCESS_OBSERVATION.json','POST_CLOSE_PROCESS_OBSERVATION_002.json','watchdog_stdout.log','watchdog_stderr.log']:
 p=R/name;assert p.is_file(),p;files.append(p)
for base in [R/'production_goal_rpc',*R.glob('pause_retry_*')]:
 if base.is_dir():files += [p for p in base.iterdir() if p.is_file()]
for pattern in ['PAUSE_PENDING*.json','PAUSE_FAILED_*.json']:
 files+=list(R.glob(pattern))
files=sorted(set(p for p in files if p.is_file()))
secret=re.compile(rb'(?:ghp_|github_pat_|sk-proj-)[A-Za-z0-9_-]{20,}')
assert not [str(p) for p in files if secret.search(p.read_bytes())]
assert all(not (p.name=='events.jsonl' and (R/'dispatches') in p.parents) and p.suffix not in {'.sqlite','.db'} for p in files)
put(R/f'{tag}_SELECTION.json',{'paths':[p.relative_to(REPO).as_posix() for p in files]})
print(json.dumps({'files_selected':len(files),'bytes':sum(p.stat().st_size for p in files),'reused_math_objects':sum(x['same_bytes_reused'] for x in index)}))
