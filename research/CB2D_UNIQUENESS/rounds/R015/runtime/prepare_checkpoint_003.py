from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3];tag='SECOND_MATH_003'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
selected=[];excluded=[]
for stage in ['MAIN_002','C_002_INTERRUPTED','C_003','R_002','R_003']:
 folder=ROOT/'results/frozen'/stage
 assert (folder/'FROZEN_MANIFEST.json').is_file()
 for p in folder.rglob('*'):
  if not p.is_file():continue
  if 'sources' in p.relative_to(folder).parts:
   excluded.append({'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size,'reason':'Third-party source locally retained; not republished.'})
  else:selected.append(p)
for name in ['results/COORDINATOR_RADIAL_LOBE_BARRIER_004.md','results/SECOND_CONFLUENCE_002.md','input/EXTERNAL_SCOPE_CHECK_002.json','runtime/COORDINATOR_READ_ADDENDUM_005.json','runtime/GOAL_TOOL_CONTINUATION_READBACK_002.json','runtime/C_003_INPUT_DELIVERY.json','runtime/R_003_INPUT_DELIVERY.json','runtime/record_confluence_reads_005.py','runtime/interrupt_c002.py','runtime/prepare_checkpoint_003.py']:
 p=ROOT/name;assert p.is_file(),str(p);selected.append(p)
selected.extend((ROOT/'input/prompts').glob('*.md'))
for stage in ['MAIN_002','C_002','C_003','R_002','R_003','MAIN_003']:
 d=ROOT/'runtime/dispatches'/stage
 for name in ['DISPATCH.json','PROMPT_MANIFEST.json','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json']:
  p=d/name;assert p.is_file(),str(p);selected.append(p)
 for name in ['COMPLETION.json','FINAL.md','INTERRUPTION_REQUEST.json','INTERRUPTION.json']:
  p=d/name
  if p.is_file():selected.append(p)
 for name in ['events.jsonl','PUBLIC_TOOL_CALLS_AUDIT.json']:
  p=d/name
  if p.is_file():excluded.append({'path':p.relative_to(ROOT).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p),'reason':'Full local runtime/audit retained; private stream and third-party text not republished. MAIN003 ongoing stream hash only covers current prefix.'})
for p in (ROOT/'runtime').glob('MAIN_INPUT_DELIVERY_*.json'):selected.append(p)
for glob in ['FIRST_MATH_002_PUBLICATION.json','FIRST_MATH_002_REMOTE_READBACK.json','FIRST_MATH_002_ISOLATION.json','FIRST_MATH_002_FROZEN_AND_PROMPT_AUDIT.json','SECOND_MATH_003_FROZEN_AND_PROMPT_AUDIT.json']:
 p=ROOT/'delivery'/glob;assert p.is_file();selected.append(p)
p=ROOT/'delivery'/f'{tag}_EVIDENCE_BOUNDARY.json';assert not p.exists()
p.write_text(json.dumps({'at_utc':now(),'status':'Active research checkpoint, not round closure','public_paths':[x.relative_to(ROOT).as_posix() for x in selected],'local_retention':excluded,'review_scope':'R002 C001 finite endpoint; R003 coordinator radial-band proof only. C003 and MAIN002 additions author-only.','snapshot_note':'Frozen stage snapshots include unchanged earlier files for integrity; identical Git blobs are reused. C002_INTERRUPTED is never a completed author report.'},ensure_ascii=False,indent=2)+'\n',encoding='utf-8');selected.append(p)
p=ROOT/'runtime'/f'{tag}_SELECTION.json';assert not p.exists();p.write_text(json.dumps({'at_utc':now(),'paths':sorted({x.relative_to(REPO).as_posix() for x in selected})},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'tag':tag,'selected':len(set(selected)),'local_only':len(excluded)}))
