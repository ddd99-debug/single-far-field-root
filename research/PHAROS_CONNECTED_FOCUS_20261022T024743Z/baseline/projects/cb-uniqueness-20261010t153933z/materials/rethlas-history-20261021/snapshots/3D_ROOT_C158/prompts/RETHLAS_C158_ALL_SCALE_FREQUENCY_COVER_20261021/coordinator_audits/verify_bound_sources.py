"""Verify restored immutable source bytes; no downloads or mathematical verdict.

Usage: python verify_bound_sources.py RESTORED_SOURCE_ROOT
Restore files at SOURCE_BINDINGS.json objects[*].restore_path.
"""
from pathlib import Path
import argparse,hashlib,json

parser=argparse.ArgumentParser()
parser.add_argument("restored_source_root",type=Path)
args=parser.parse_args()
packet=Path(__file__).resolve().parent.parent
bindings=json.loads((packet/"SOURCE_BINDINGS.json").read_text())
base=args.restored_source_root.resolve()
results=[]
for row in bindings["objects"]:
    relative=Path(row["restore_path"])
    assert not relative.is_absolute() and ".." not in relative.parts
    path=base/relative
    if not path.is_file():
        results.append({"restore_path":str(relative),"status":"MISSING"})
        continue
    raw=path.read_bytes()
    values={"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest(),
            "git_blob_sha1":hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()}
    same=all(values[k]==row[k] for k in values)
    results.append({"restore_path":str(relative),"status":"EXACT" if same else "MISMATCH",**values})
ok=all(row["status"]=="EXACT" for row in results)
print(json.dumps({"all_exact":ok,"objects":len(results),
    "scope":"Immutable source byte identity only; no proof or node computation", "results":results},
    ensure_ascii=False,indent=2))
raise SystemExit(0 if ok else 1)
