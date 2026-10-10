from pathlib import Path
import hashlib,json,datetime
B=Path(__file__).resolve().parents[1]
G=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation')
P=G/'results/c018_topology/T038/review_packet001'
sha=lambda raw:hashlib.sha256(raw).hexdigest()
rows=[]
for line in (P/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    digest,name=line.split('  ',1)
    f=(P/name).resolve()
    assert f.is_relative_to(P.resolve())
    raw=f.read_bytes()
    assert sha(raw)==digest,name
    rows.append({'path':name,'bytes':len(raw),'sha256':digest})
binding=json.loads((P/'SOURCE_BINDING.json').read_bytes())
for row in binding['sources']:
    assert (G/row['original']).read_bytes()==(P/row['packet']).read_bytes(),row['packet']
assert sha((P/'FAMILY_FREEZE.json').read_bytes())=='500d276383560727d92a3054051081084eddebe8529a1b254d09fee9a47c4009'
old=json.loads((B/'runtime/PROTECTED_NATIVE_T037_001.json').read_bytes())
root=Path(old['native_original_root'])
actual={f.relative_to(root).as_posix() for f in root.rglob('*') if f.is_file()}
assert actual=={r['path'] for r in old['all_files_byte_bindings']}
for row in old['all_files_byte_bindings']:
    raw=(root/row['path']).read_bytes()
    assert len(raw)==row['bytes'] and sha(raw)==row['sha256'],row['path']
rec={'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'packet':'review_packet001','manifest_sha256':sha((P/'CHECKSUMS.sha256').read_bytes()),'statement_sha256':sha((P/'STATEMENT.md').read_bytes()),'proof_sha256':sha((P/'PROOF.md').read_bytes()),'all_declared_files_verified':rows,'all_original_to_packet_copies_byte_equal':True,'protected_T037_files_unchanged':len(actual),'same_frozen_family':True,'semantic_or_independent_verdict':False}
out=B/'runtime/ROOT_PACKET001_BYTE_AUDIT.json'
assert not out.exists()
out.write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({k:v for k,v in rec.items() if k!='all_declared_files_verified'}))
