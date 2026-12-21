"""File evidence after the desktop restart around 16:15:50 UTC. No service receipt is inferred."""
from serve_review import O,V,dump,digest
import json,shutil
TAGS=['review-'+k for k in 'return-03 third angular-energy energy gain fourth'.split()]
def collect():
 for tag in TAGS:
  q=O/tag
  if (q/'binding.json').exists() or (q/'transport.json').exists():continue
  a=json.loads((q/'scope.json').read_bytes())
  rid=json.loads((q/'started.json').read_bytes())['started'][:19].replace('-','').replace(':','')
  req=json.loads((q/'request.json').read_bytes())
  paths=[p for p in V.glob('*_'+a["statement_sha256"][:12]+'*') if p.name.startswith(rid[:13]) and (p/'verification.json').exists() and all(v in (p/'prompt.md').read_text('utf8') for v in req.values())]
  if len(paths)!=1:print(tag,"pending",paths);continue
  p=paths[0]
  for n in ['prompt.md','verification.json']:shutil.copyfile(p/n,q/n)
  dump(q/'error.json',dict(error="Desktop application restarted during the HTTP request. Original response session lost. Worker file checked directly.",time="2026-12-21T16:16:20+00:00"))
  dump(q/'transport.json',dict(run_id=p.name,local_log_sha256=digest((p/'log.md').read_bytes()),prompt_sha256=digest((q/'prompt.md').read_bytes()),no_verdict=False,diagnostic='Desktop restart; worker file preserved separately; no service receipt',worker_sha256=digest((q/'verification.json').read_bytes())))
  print(tag,p.name,json.loads((q/'verification.json').read_bytes())['verdict'])
