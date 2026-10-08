"""Hash-bind the immediately previous native evidence, with no historical re-audit."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
B=Path(__file__).resolve().parents[1]
R=B.parents[1]
P=R/'continuation_097/native/generation/results/c018_topology/T036'
receipt=B/'runtime/PROTECTED_NATIVE_T036_001.json'
assert not receipt.exists()
rows=[]
for f in sorted(P.rglob('*')):
    if f.is_file():
        raw=f.read_bytes()
        rows.append({'path':f.relative_to(P).as_posix(),'bytes':len(raw),
                     'sha256':hashlib.sha256(raw).hexdigest()})
assert rows
out={'at':datetime.now(timezone.utc).isoformat(),'native_original_root':str(P),
     'all_files_byte_bindings':rows,'previous_evidence_written':False,
     'hash_inventory_not_semantic_reauditing_or_accepted_scope':True}
receipt.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'native_previous_files_bound':len(rows),'old_bytes_changed':False}))
