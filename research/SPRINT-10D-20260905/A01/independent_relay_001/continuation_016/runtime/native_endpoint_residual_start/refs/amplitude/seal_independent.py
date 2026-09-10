from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

ROOT = Path(__file__).resolve().parent
assert ROOT.name == 'c016_actual_endpoint_attack_001'
sha = lambda b: hashlib.sha256(b).hexdigest()
binding = json.loads((ROOT/'SOURCE_BINDING.json').read_bytes())
rows=[]
for p in sorted(ROOT.rglob('*')):
    if not p.is_file() or 'comparison' in p.relative_to(ROOT).parts:
        continue
    if p.name in ('INDEPENDENT_MANIFEST.json','INDEPENDENT_CHECKSUMS.sha256','INDEPENDENT_SEAL_RECEIPT.json'):
        continue
    data=p.read_bytes()
    rows.append({'path':p.relative_to(ROOT).as_posix(),'bytes':len(data),'sha256':sha(data)})
manifest={'format':'independent-phase-byte-manifest-v1','scope':'Only listed independent-phase files; later comparison is separate.','status':'AUTHOR_NOT_FRESH_VERIFIED','files':rows}
mb=(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n').encode()
with (ROOT/'INDEPENDENT_MANIFEST.json').open('xb') as f: f.write(mb)
cb=''.join(f"{r['sha256']}  {r['path']}\n" for r in rows).encode()
with (ROOT/'INDEPENDENT_CHECKSUMS.sha256').open('xb') as f: f.write(cb)
for r in rows:
    data=(ROOT/r['path']).read_bytes()
    assert len(data)==r['bytes'] and sha(data)==r['sha256'],r['path']
receipt={'observed_utc':datetime.now(timezone.utc).isoformat(),'actual_readback':'all listed files byte-count and SHA match','files':len(rows),'manifest_sha256':sha(mb),'checksums_sha256':sha(cb),'no_native_mellin_borel_file_read_before_this_seal':True,'no_solver_run':True}
rb=(json.dumps(receipt,indent=2)+'\n').encode()
with (ROOT/'INDEPENDENT_SEAL_RECEIPT.json').open('xb') as f: f.write(rb)
print(json.dumps(receipt,indent=2))
for name in ['STATEMENT.md','PROOF.md','INDEPENDENT_SCOPE.md','INDEPENDENT_SEAL_RECEIPT.json']:
    data=(ROOT/name).read_bytes()
    print(name,len(data),sha(data))
