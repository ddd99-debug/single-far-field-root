"""Select only recovery artifacts; raw private CLI event streams remain local."""
from pathlib import Path
import json,hashlib,datetime,sys
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3]
tag=sys.argv[1]
def allowed(p):
 rel=p.relative_to(ROOT).as_posix();parts=p.relative_to(ROOT).parts
 if '__pycache__' in parts or p.suffix in {'.pyc','.lock','.tmp'}:return False
 if rel.startswith('runtime/schema/'):
  return p.name in {'ThreadGoalGetParams.json','ThreadGoalGetResponse.json','ThreadGoalSetParams.json','ThreadGoalSetResponse.json','InitializeParams.json','InitializeResponse.json','ThreadReadParams.json','ThreadReadResponse.json'}
 if rel in {'runtime/main/events.jsonl','runtime/checker/events.jsonl','runtime/adjudication/events.jsonl'}:return False
 if rel.startswith('native/'):
  sub='/'.join(parts[2:])
  return sub=='AGENTS.md' or sub.startswith(('input/','runtime/','results/'))
 return True
files=sorted(p for p in ROOT.rglob('*') if p.is_file() and allowed(p))
files=[p for p in files if p.name!=tag+'_CONTENT_MANIFEST.json']
entries=[{'path':p.relative_to(REPO).as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in files]
manifest={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'tag':tag,'root':str(ROOT),'fixed_original_baseline':'f2dca3b52dd6849c7c80390443edceaec896e717','selection_scope':'New recovery artifacts only. Original source copies and native memory stores are referenced by hash rather than duplicated. Public commands, returns, prompts and proofs are included. Raw CLI reasoning streams, caches, lockfiles, unrelated generated schemas remain local.','files':entries}
dest=ROOT/'delivery'/f'{tag}_CONTENT_MANIFEST.json';dest.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
paths=[e['path'] for e in entries]+[dest.relative_to(REPO).as_posix()]
(ROOT/'runtime'/f'{tag}_SELECTION.json').write_text(json.dumps(paths,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'tag':tag,'files':len(paths),'bytes':sum(e['bytes'] for e in entries),'manifest':str(dest)}))
