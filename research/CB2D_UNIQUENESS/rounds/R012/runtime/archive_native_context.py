"""Archive actual visible R012 instructions and role packets, not memory payloads."""
from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];G=ROOT/'native/generation';D=ROOT/'input/NATIVE_CONTEXT'
assert not D.exists();D.mkdir();entries=[]
def copy(src,rel):
 b=src.read_bytes();dst=D/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(b)
 entries.append({'source':src.relative_to(ROOT).as_posix(),'archived':dst.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)})
copy(G/'AGENTS.md','AGENTS.md')
for p in sorted((G/'.agents').rglob('*')):
 if p.is_file() and '__pycache__' not in p.parts:copy(p,Path('.agents')/p.relative_to(G/'.agents'))
for name in ['FAILURE_AND_PERSISTENCE_LIMITS.md','PROJECT_BINDING.json','EXACT_INPUTS.json']:copy(G/'input'/name,name)
copy(G/'data/cb2d/CB2D-R001-20261016.md','ORIGINAL_PROBLEM.md')
roles=[]
for role in ['generation','A','B','C']:
 p=ROOT/'native'/role/'AGENTS.md';b=p.read_bytes();roles.append({'role':role,'AGENTS_sha256':hashlib.sha256(b).hexdigest(),'same_as_generation':b==(D/'AGENTS.md').read_bytes()})
 copy(ROOT/'native'/role/'input/EXACT_INPUTS.json',Path('role_inputs')/role/'EXACT_INPUTS.json')
meta={'archived_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Actual first-wave instruction scaffolding at this archive time; not backdated. Per-stage visible prompts and native transmission receipts separate. Available skill files are not a claim every skill was invoked.','memory_content_read_or_exported':False,'old_memory_payload_copied':False,'historical_missing_text_reconstructed':False,'files':entries,'roles':roles}
(D/'ARCHIVE_MANIFEST.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'files':len(entries),'all_AGENTS_equal':all(r['same_as_generation'] for r in roles),'memory_content_exported':False}))
