"""Preserve real worker output when the HTTP reply failed. This is not an HTTP receipt."""
from serve_review import O,V,dump,digest
import json,shutil
def retain(tag):
 q=O/tag
 assert (q/'error.json').exists() and not (q/'binding.json').exists()
 a=json.loads((q/'scope.json').read_bytes())
 run=json.loads((q/'started.json').read_bytes())['started'][:19].replace('-','').replace(':','')
 req=json.loads((q/'request.json').read_bytes())
 paths=[p for p in V.glob('*_'+a["statement_sha256"][:12]+'*') if p.name.startswith(run[:13]) and (p/'verification.json').exists() and all(v in (p/'prompt.md').read_text('utf8') for v in req.values())]
 assert len(paths)==1,paths
 p=paths[0]
 for n in ['prompt.md','verification.json']:shutil.copyfile(p/n,q/n)
 dump(q/'transport.json',dict(run_id=p.name,local_log_sha256=digest((p/'log.md').read_bytes()),prompt_sha256=digest((q/'prompt.md').read_bytes()),no_verdict=False,diagnostic='HTTP 500, worker file preserved separately, no service receipt',worker_sha256=digest((q/'verification.json').read_bytes())))
 print(tag,p.name,json.loads((q/'verification.json').read_bytes())['verdict'])
