from pathlib import Path
import hashlib,json,shutil
root=Path(__file__).resolve().parent
run_id=root.name
workspace=root.parent.parent
payload=json.loads((root/"verification.json").read_text(encoding="utf-8"))
assert payload["verdict"]=="correct"
assert payload["verification_report"]["critical_errors"]==[]
assert payload["verification_report"]["gaps"]==[]
assert payload["repair_hints"]==""
assert json.loads((root/"STATE_DELTA.json").read_text(encoding="utf-8"))["done_when"]["verification_json_written"] is True
snapshot=root/"audit_memory"
snapshot.mkdir(exist_ok=True)
memory=workspace/"memory"/run_id
for name in ("meta.json","statement_checks.jsonl","reference_checks.jsonl","verification_reports.jsonl","failed_checks.jsonl","events.jsonl"):
    item=memory/name
    if item.exists():
        shutil.copyfile(item,snapshot/name)
manifest=root/"CHECKSUMS.sha256"
items=sorted(p for p in root.rglob("*") if p.is_file() and p!=manifest and p.name!="log.md")
lines=[]
for p in items:
    digest=hashlib.sha256(p.read_bytes()).hexdigest()
    lines.append(digest+"  "+p.relative_to(root).as_posix())
manifest.write_text("\n".join(lines)+"\n",encoding="utf-8")
for line in manifest.read_text(encoding="utf-8").splitlines():
    expected,relative=line.split("  ",1)
    assert hashlib.sha256((root/relative).read_bytes()).hexdigest()==expected,relative
print(json.dumps({"verification_path":str(root/"verification.json"),"verdict":payload["verdict"],"critical_errors":0,"gaps":0,"hashed_files":len(items),"checksum_manifest_verified":True,"verification_sha256":hashlib.sha256((root/"verification.json").read_bytes()).hexdigest()},indent=2))

