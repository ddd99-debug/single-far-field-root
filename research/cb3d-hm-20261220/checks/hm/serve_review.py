"""Invoke from the native Rethlas generation directory. No automatic submission."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json
import os
import shutil
from mcp.server import memory_init, memory_append, verify_proof_service
PARENT="cb3d/hm-20261220"
O=Path("results")/PARENT
V=Path("C:/Users/dell/src/Rethlas/agents/verification/results")
ENDPOINT="http://127.0.0.1:8092/verify"
def now():
 return datetime.now(timezone.utc).isoformat()
def digest(b):
 return sha256(b).hexdigest()
def dump(p,d):
 b=(json.dumps(d,ensure_ascii=False,indent=2)+"\n").encode("utf8")
 if p.exists():assert p.read_bytes()==b,p
 else:p.write_bytes(b)
def stage(tag,scope,statement,proof):
 rid="cb3d/hm-20261220-"+tag
 target=Path("results")/rid
 q=O/tag
 assert not q.exists() and not target.exists()
 assert proof.endswith("\n") and statement.strip() and "## statement\n"+statement.rstrip()+"\n" in proof
 state=Path("data")/(rid+".md")
 assert not state.exists()
 state.write_bytes(statement.encode("utf8"))
 memory_init(rid,dict(title=scope,parent=PARENT,scope="Complete standalone theorem in this review. No decision on general CB."))
 target.mkdir(exist_ok=True,parents=True)
 q.mkdir()
 (target/"blueprint.md").write_bytes(proof.encode("utf8"))
 (q/"manuscript.md").write_bytes(proof.encode("utf8"))
 (q/"statement.md").write_bytes(statement.encode("utf8"))
 dump(q/"scope.json",dict(problem_id=rid,scope=scope,prepared_utc=now(),statement_sha256=digest(statement.encode()),proof_sha256=digest(proof.encode())))
 dump(q/"request.json",dict(statement=statement,proof=proof))
 memory_append(rid,"proof_steps",dict(id="complete",title=scope,proof_sha256=digest(proof.encode())))
 print(tag,scope,digest(proof.encode()),len(proof.encode()))
def prepare_rooms():
 orig=Path("results/cb3d/hm-rooms-20261220/rooms-integration.md")
 assert digest(orig.read_bytes())=="8a3fdb1051d8c01ac3e32944f4c88781ff75b233ecf33e883cfbf9d19e5be9a6"
 a,b=orig.read_text(encoding="utf8").split("## Proof\n",1)
 statement=a.split("## Statement\n",1)[1].strip()+"\n"
 proof="# theorem thm:mirror-aperture\n\n## statement\n"+statement+"\n## proof\n"+b.lstrip().rstrip()+"\n"
 stage("review-rooms","Two real returns, a unique mixed illumination line forced by full pressure on any positive-area subset, and rigidity of the positive cap in the constructed family.",statement,proof)
def submit(tag):
 q=O/tag
 a=json.loads((q/"scope.json").read_bytes())
 rid=a["problem_id"]
 req=json.loads((q/"request.json").read_bytes())
 assert (q/"manuscript.md").read_bytes()==req["proof"].encode()==(Path("results")/rid/"blueprint.md").read_bytes()
 assert (q/"statement.md").read_bytes()==req["statement"].encode()==(Path("data")/(rid+".md")).read_bytes()
 assert not (q/"started.json").exists()
 old=set(V.glob("*_"+a["statement_sha256"][:12]+"*"))
 dump(q/"started.json",dict(started=now(),endpoint=ENDPOINT,timeout=3600))
 print("Submitting",tag,now(),flush=True)
 memory_append(PARENT,"events",dict(id=tag,title="Native review of the whole selected standalone theorem",**a))
 try:
  ret=verify_proof_service(**req,endpoint=ENDPOINT,timeout_seconds=3600)
 except Exception as exc:
  dump(q/"error.json",dict(time=now(),error=str(exc)))
  raise
 dump(q/"return.json",ret)
 memory_append(rid,"verification_reports",ret)
 memory_append(PARENT,"verification_reports",ret)
 body={k:ret[k] for k in ("verification_report","verdict","repair_hints")}
 dump(q/"response-body.json",body)
 paths=set(V.glob("*_"+a["statement_sha256"][:12]+"*"))-old
 assert len(paths)==1,paths
 loc=paths.pop()
 for n in ["verification.json","prompt.md"]:
  f=loc/n
  if not f.exists() and n=="verification.json":f=loc/"verificationt.json"
  shutil.copyfile(f,q/n)
 prompt=(q/"prompt.md").read_text("utf8")
 assert all(v in prompt for v in req.values()) and loc.name in prompt
 raw=json.loads((q/"verification.json").read_bytes())
 assert body=={k:raw[k] for k in body}
 doc=dict(scope=a["scope"],run_id=loc.name,finished=now(),verdict=body["verdict"],input_strings_in_prompt=True,response_matches_native=True,local_log_sha256=digest((loc/"log.md").read_bytes()),file_sha256={f.name:digest(f.read_bytes()) for f in q.iterdir() if f.is_file() and f.name!="binding.json"})
 dump(q/"binding.json",doc)
 if ret["verdict"]=="correct":
  (Path("results")/rid/"blueprint.md").rename(Path("results")/rid/"blueprint_verified.md")
 print(loc.name,now(),ret["verdict"],str(ret.get("repair_hints"))[:490],flush=True)
