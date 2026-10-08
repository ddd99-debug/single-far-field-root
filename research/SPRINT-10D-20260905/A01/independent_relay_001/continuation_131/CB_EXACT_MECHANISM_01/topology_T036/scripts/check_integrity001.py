from pathlib import Path
import json,hashlib,datetime
root=Path(r"G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation").resolve()
out=root/"results/c018_topology/T036"
rows=[]
for role in "ABC":
 f=out/f"authors/{role}/CHECKSUMS.sha256"
 for line in f.read_text(encoding="utf-8-sig").splitlines():
  if not line.strip(): continue
  parts=line.split(maxsplit=1)
  if len(parts)!=2: rows.append(dict(role=role,line=line,status="UNPARSED")); continue
  h,rel=parts; rel=rel.lstrip("* ")
  p=Path(rel)
  if not p.is_absolute():
   choices=[f.parent/p,root/p,out/p]
   p=next((c for c in choices if c.is_file()),choices[0])
  p=p.resolve()
  try:p.relative_to(root)
  except ValueError:rows.append(dict(role=role,path=rel,status="OUTSIDE_WORKSPACE_NOT_READ"));continue
  actual=hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None
  rows.append(dict(role=role,path=p.relative_to(root).as_posix(),expected=h,actual=actual,status="MATCH" if actual==h else "MISSING_OR_MISMATCH"))
bind=json.loads((out/"review_packet002/FROZEN_BINDING.json").read_text(encoding="utf-8-sig"))
for item in bind["files"]:
 p=out/"review_packet002"/item["packet_path"]
 actual=hashlib.sha256(p.read_bytes()).hexdigest()
 rows.append(dict(role="packet002",path=p.relative_to(root).as_posix(),expected=item["sha256"],actual=actual,status="MATCH" if actual==item["sha256"] else "MISMATCH"))
result=dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),scope="byte integrity only; not semantic acceptance",rows=rows)
dest=out/"runtime/INTEGRITY_CHECK_001.json"
if dest.exists():raise RuntimeError("append-only conflict")
dest.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(dict(total=len(rows),issues=[r for r in rows if r["status"]!="MATCH"]),ensure_ascii=False))

