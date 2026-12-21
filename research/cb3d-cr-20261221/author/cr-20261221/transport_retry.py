"""Keep original native transport failures. Retry the identical serialised theorem only with a fresh ID."""
from serve_review import O,V,stage,submit,dump,digest
import json,shutil,time
def preserve(tag):
 q=O/tag
 assert (q/'error.json').exists() and not (q/'binding.json').exists()
 if (q/'transport.json').exists():return
 a=json.loads((q/'scope.json').read_bytes())
 start=json.loads((q/'started.json').read_bytes())['started']
 run=start[:19].replace('-','').replace(':','')
 candidates=[p for p in V.glob('*_'+a["statement_sha256"][:12]+'*') if p.name.startswith(run[:13]) and not (p/'verification.json').exists()]
 if len(candidates)!=1:candidates=[p for p in candidates if p.name.startswith(run[:15])]
 assert len(candidates)==1,candidates
 p=candidates[0]
 prompt=(p/'prompt.md').read_text('utf8')
 for content in json.loads((q/'request.json').read_bytes()).values():assert content in prompt
 shutil.copyfile(p/'prompt.md',q/'prompt.md')
 log=(p/'log.md').read_bytes()
 dump(q/'transport.json',dict(run_id=p.name,local_log_sha256=digest(log),prompt_sha256=digest((q/'prompt.md').read_bytes()),no_verdict=True,diagnostic="workspace routing discovery timed out" if b"workspace routing discovery timed out" in log else "HTTP 500"))
def restage(tag,new):
 preserve(tag)
 q=O/tag
 a=json.loads((q/'scope.json').read_bytes())
 stage(new,a["scope"],**json.loads((q/'request.json').read_bytes()))
def retry(tag,new):
 if not (O/new).exists():restage(tag,new)
 submit(new)
