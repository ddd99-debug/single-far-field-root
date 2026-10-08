from pathlib import Path
import json,hashlib,datetime
root=Path(__file__).resolve().parents[1]
def rec(p):
 b=p.read_bytes()
 return {"path":p.relative_to(root).as_posix(),"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()}
items=[rec(p) for p in sorted((root/"prompt_lineage").rglob("*")) if p.is_file()]
o={"at":datetime.datetime.now(datetime.timezone.utc).isoformat(),"scope":"actual visible current-stage requests/returns and ROOT steering; not hidden transcript","files":items}
dest=root/"REQUEST_INVENTORY_001.json"
if dest.exists(): raise RuntimeError("append-only output exists")
dest.write_text(json.dumps(o,ensure_ascii=False,indent=2),encoding="utf-8")
local=[]
for rel in ["authors/B/sources/WEB_SEARCH_001.json","authors/B/sources/WEB_PDF_RETURN_002.json"]:
 p=root/rel
 if p.exists(): local.append({**rec(p),"reason":"public retrieval return/corpus; LOCAL_ONLY, not mathematical report"})
dst=root/"LOCAL_ONLY_INVENTORY_001.json"
if dst.exists(): raise RuntimeError("append-only output exists")
dst.write_text(json.dumps({"at":o["at"],"files":local,"scope":"no public full PDF was successfully downloaded; exact public-return files kept locally; sources intact"},ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps({"request_files":len(items),"local_only_files":len(local),"outputs":[rec(dest),rec(dst)]},ensure_ascii=False))

