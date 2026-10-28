from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1]
F=A/"math/frozen/packet001";W=A/"native/review_001/input/frozen"
sha=lambda b:hashlib.sha256(b).hexdigest()
m=json.loads((F/"FREEZE_MANIFEST.json").read_bytes())
rows=[]
for r in m["files"]:
    b=(F/r["path"]).read_bytes();c=(W/r["path"]).read_bytes()
    assert len(b)==r["bytes"] and sha(b)==r["sha256"] and c==b,r["path"]
    rows.append({"path":r["path"],"sha256":r["sha256"],"root_frozen_and_review_input_equal":True})
sources=[]
for p in sorted((A/"sources").rglob("*")):
    if p.is_file():
        rel=p.relative_to(A/"sources");q=A/"native/review_001/input/sources"/rel
        b=p.read_bytes();assert q.read_bytes()==b,str(rel)
        sources.append({"path":rel.as_posix(),"sha256":sha(b),"equal":True})
out={"at":datetime.now(timezone.utc).isoformat(),"all_frozen_bytes_equal":True,
     "review_input_equals_frozen":True,"source_bytes_equal":True,"files":rows,"sources":sources}
(A/"runtime/FROZEN_BYTES_READBACK.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
print(json.dumps({"all_frozen_bytes_equal":True,"files":len(rows),"sources":len(sources)}))

