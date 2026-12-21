"""Recover after simultaneous different proofs of the same statement matched the run glob."""
from serve_review import *
def bind(tag):
 q=O/tag
 a=json.loads((q/'scope.json').read_bytes())
 rid=a['problem_id']
 req=json.loads((q/'request.json').read_bytes())
 ret=json.loads((q/'return.json').read_bytes())
 body=json.loads((q/'response-body.json').read_bytes())
 assert body=={k:ret[k] for k in body}
 paths=[]
 for loc in V.glob("*_"+a["statement_sha256"][:12]+"*"):
  if not (loc/'prompt.md').is_file():continue
  p=(loc/'prompt.md').read_text("utf8")
  if not (loc.name in p and all(v in p for v in req.values())):continue
  v=loc/'verification.json'
  if not v.is_file():v=loc/'verificationt.json'
  if not v.is_file():continue
  raw=json.loads(v.read_bytes())
  if body=={k:raw[k] for k in body}:paths.append((loc,v))
 assert len(paths)==1
 loc,v=paths[0]
 shutil.copyfile(v,q/"verification.json")
 shutil.copyfile(loc/'prompt.md',q/'prompt.md')
 doc=dict(scope=a["scope"],run_id=loc.name,finished=now(),verdict=body["verdict"],input_strings_in_prompt=True,response_matches_native=True,local_log_sha256=digest((loc/"log.md").read_bytes()),file_sha256={f.name:digest(f.read_bytes()) for f in q.iterdir() if f.is_file() and f.name!="binding.json"})
 dump(q/'binding.json',doc)
 if ret["verdict"]=="correct":
  (Path("results")/rid/"blueprint.md").rename(Path("results")/rid/"blueprint_verified.md")
 print(tag,loc.name,ret['verdict'])
