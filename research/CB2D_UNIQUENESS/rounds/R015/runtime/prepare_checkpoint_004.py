from pathlib import Path
import json,hashlib,datetime
root=Path(__file__).resolve().parents[1];repo=root.parents[3];tag='THIRD_MATH_004'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
selected=[];local=[]
for stage in ['P_002','MAIN_003','R_004']:
 folder=root/'results/frozen'/stage
 assert (folder/'FROZEN_MANIFEST.json').is_file()
 for p in folder.rglob('*'):
  if not p.is_file():continue
  if 'sources' in p.relative_to(folder).parts or p.suffix.lower()=='.pdf':
   local.append({'path':p.relative_to(root).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size,'reason':'Third-party sources retained locally, not republished.'})
  else:selected.append(p)
names=['results/COORDINATOR_KERNEL_JUMP_005.md','runtime/COORDINATOR_READ_ADDENDUM_006.json','runtime/COORDINATOR_READ_ADDENDUM_007.json','runtime/GOAL_TOOL_CONTINUATION_READBACK_003.json','runtime/NATIVE_SESSION_READBACK_002.json','runtime/NATIVE_SESSION_READBACK_003.json','runtime/R_004_REFERENCE_SUPPLY.json','runtime/R_005_INPUT_DELIVERY.json','runtime/MAIN_004_INPUT_DELIVERY.json','runtime/record_confluence_reads_007.py','runtime/deliver_missing_r004_sources.py','runtime/prepare_review_005.py','runtime/prepare_main004.py','runtime/prepare_checkpoint_004.py','delivery/SECOND_MATH_003_PUBLICATION.json','delivery/SECOND_MATH_003_REMOTE_READBACK.json','delivery/SECOND_MATH_003_ISOLATION.json']
for name in names:
 p=root/name;assert p.is_file(),name;selected.append(p)
selected.extend((root/'input/prompts').glob('*.md'))
selected.extend((root/'runtime').glob('MAIN_INPUT_DELIVERY_*.json'))
for stage in ['P_002','MAIN_003','R_004','MAIN_004','R_005']:
 d=root/'runtime/dispatches'/stage
 for name in ['DISPATCH.json','PROMPT_MANIFEST.json','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json']:
  p=d/name;assert p.is_file(),str(p);selected.append(p)
 for name in ['COMPLETION.json','FINAL.md']:
  p=d/name
  if p.is_file():selected.append(p)
 if (d/'COMPLETION.json').is_file():
  for name in ['events.jsonl','PUBLIC_TOOL_CALLS_AUDIT.json']:
   p=d/name
   if p.is_file():local.append({'path':p.relative_to(root).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p),'reason':'Complete local native evidence retained; private stream and full tool outputs not republished.'})
boundary=root/'delivery'/f'{tag}_EVIDENCE_BOUNDARY.json';assert not boundary.exists()
boundary.write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'Active mathematical checkpoint, not round closure','scope':'P002 criterion and MAIN003 author connection plus R004 targeted participating reconstruction; MAIN004/R005 still in flight at selection. No general branch or near-root.','review_limit':'R004 late supplied geometry proof reads resolve its initial coverage input gap prospectively, with first report unchanged. Reviewer probe countertest remains author-only. Failed optional replay remains failed, cause UNKNOWN.','local_retention':local,'public_paths':[p.relative_to(root).as_posix() for p in selected]},ensure_ascii=False,indent=2)+'\n',encoding='utf-8');selected.append(boundary)
target=root/'runtime'/f'{tag}_SELECTION.json';assert not target.exists()
target.write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'paths':sorted({p.relative_to(repo).as_posix() for p in selected})},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'tag':tag,'files_selected':len(set(selected)),'local_only':len(local)}))
