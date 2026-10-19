"""Archive current visible native instruction scaffolding; never access memory content."""
from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];G=ROOT/'native/generation';D=ROOT/'input/NATIVE_CONTEXT'
assert not D.exists(),'Do not overwrite an instruction archive'
D.mkdir()
entries=[]
def copy(src,rel):
 b=src.read_bytes();dst=D/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(b)
 entries.append({'source':src.relative_to(ROOT).as_posix(),'archived':dst.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)})
copy(G/'AGENTS.md','AGENTS.md')
for p in sorted((G/'.agents').rglob('*')):
 if p.is_file() and '__pycache__' not in p.parts:copy(p,Path('.agents')/p.relative_to(G/'.agents'))
for name in ['FAILURE_AND_PERSISTENCE_LIMITS.md','PROJECT_BINDING.json','EXACT_INPUTS.json']:
 copy(G/'input'/name,name)
copy(G/'data/cb2d/CB2D-R001-20261016.md','ORIGINAL_PROBLEM.md')
roles=[]
for role in ['generation','A','B','C','R1']:
 p=ROOT/'native'/role/'AGENTS.md';b=p.read_bytes()
 roles.append({'role':role,'current_AGENTS_sha256':hashlib.sha256(b).hexdigest(),'same_as_archived_generation':b==(D/'AGENTS.md').read_bytes()})
meta={'archived_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Current exact visible instruction scaffolding copied for final reproducibility. Dispatch prompt snapshots and actual native-visible receipts are separately preserved. This timestamp is not backdated to initial launch.','memory_content_read_or_exported':False,'historical_missing_text_reconstructed':False,'files':entries,'roles':roles}
(D/'ARCHIVE_MANIFEST.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'files':len(entries),'all_role_AGENTS_same':all(x['same_as_archived_generation'] for x in roles),'memory_content_read_or_exported':False}))
