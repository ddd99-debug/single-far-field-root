from pathlib import Path
import json,datetime,hashlib
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3]
stages=['MAIN_003','A_003','B_003','C_003'];files=[]
for stage in stages:
 c=json.loads((R/'dispatches'/stage/'COMPLETION.json').read_text(encoding='utf-8'));assert c['exit_code']==0 and c['final_exists']
 files.extend((ROOT/'results/frozen'/stage).rglob('*'))
 files.extend(p for p in (R/'dispatches'/stage).iterdir() if p.name not in {'events.jsonl','stderr.log','LAST_PROGRESS.json'})
for folder in ['results/coordinator','input/prompts','delivery']:
 files.extend((ROOT/folder).rglob('*'))
for stage in ['MAIN_004','R1_COVARIANCE_REVIEW_004','R2_TRANSPORT_REVIEW_004']:
 for name in ['ACTUAL_VISIBLE_PROMPT.md','DISPATCH.json','PROCESS.json','PROMPT_MANIFEST.json','VISIBLE_DISPATCH_AUDIT.json']:
  p=R/'dispatches'/stage/name;assert p.is_file();files.append(p)
for name in ['prepare_covariance_review_004.py','prepare_transport_review_004.py','prepare_confluence_004.py','prepare_third_checkpoint.py','record_coordinator_reads_005.py','record_coordinator_reads_006.py','record_coordinator_reads_007.py','R1_REVIEW_PREPARATION.json','R2_REVIEW_PREPARATION.json','R1_COVARIANCE_REVIEW_004_LAUNCH.json','R2_REVIEW_LAUNCH.json','MAIN_CONFLUENCE_004_PREPARATION.json','MAIN_CONFLUENCE_004_LAUNCH.json']:
 p=R/name;assert p.is_file();files.append(p)
for role in ['R1','R2']:
 files.append(ROOT/'native'/role/'input/FROZEN_REVIEW_BINDING.json')
files.append(ROOT/'native/generation/input/confluence4/INPUT_BINDING.json')
files.extend((R/'owned').glob('*.json'));files.extend((R/'sessions').glob('*.json'))
files.extend(R.glob('SECOND_CHECKPOINT_*.json'))
raw=[]
for stage in stages:
 for name in ['events.jsonl','stderr.log']:
  p=R/'dispatches'/stage/name;b=p.read_bytes();raw.append({'path':p.relative_to(ROOT).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'disposition':'preserved locally; public event export separately archived, no private session reasoning exported'})
rp=ROOT/'delivery/THIRD_CHECKPOINT_LOCAL_RAW_INDEX.json'
rp.write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':raw},indent=2)+'\n',encoding='utf-8');files.append(rp)
paths=sorted(set(p.relative_to(REPO).as_posix() for p in files if p.is_file()))
(R/'THIRD_CHECKPOINT_SELECTION.json').write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'paths':paths},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'files':len(paths)}))
