from pathlib import Path
import json, hashlib, datetime
R=Path(__file__).resolve().parents[1];G=R/'native/generation';D=R/'delivery/native_main_handoff_003'
h=json.loads((G/'runtime/HANDOFF_MANIFEST_003.json').read_text(encoding='utf-8'))
rows=[]
for name in h['source_hash_checks']+h['memory_returns']:
 rel=Path(name)
 assert rel.parts[0]=='runtime' and len(rel.parts)==2 and rel.name.endswith('.json') and '_003' in rel.name
 p=G/rel
 assert p.is_file(),name
 b=p.read_bytes();dest=D/rel.name
 if dest.exists():assert dest.read_bytes()==b
 else:dest.write_bytes(b)
 rows.append({'actual_source':name,'archived_name':rel.name,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)})
m=D/'INTERFACE_RETURN_MANIFEST.json';assert not m.exists()
m.write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Exact saved public native hash-check and memory tool returns referenced by actual original-main handoff. No reconstruction of missing history.','files':rows},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'actual_public_returns_archived':len(rows)}))
