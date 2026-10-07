"""Read/hash frozen author packets; write byte-exact review snapshots only."""
from pathlib import Path
import hashlib, json, difflib
from datetime import datetime, timezone

HERE=Path(__file__).resolve().parent
C8=HERE.parent
RELAY=C8.parent
packets={
    'third_order_attack': {
        'PROOF.md':'c0d6043285cafe9310278588a39539326a84e924e116fb82f3273104a773847e',
        'FINITE_ORDER_REALIZATION.md':'d970b94fd797fc595a023d5809c8b273c5ab77813f99938eb6d24081237d00b0',
        'STATEMENT.md':'fd2c44ae46e2ab1e112eb191d5c2ec7f9e9f1d2f084ff4c46e891a9091f93f50',
        'FREEZE_MANIFEST.json':'1d7f2918dbdf0f9179327ba4f70a018bc5caf050c6cc345ab05f3f7994ce2a6f',
        'SOURCE_BINDING.json':None,
    },
    'entire_continuation_attack': {
        'PROOF.md':'f805692049984d3d3d4635e533c81d138aad5be5c4a0b205256d45ca397a2733',
        'STATEMENT.md':'d876bd1504c6e99707e200bf49a73588fb1bf2c1143fdcfbc6512588b915cf1d',
        'LINEAR_SCALE_DIAGNOSTIC.md':'00511cea839e0ac03d6e4741a1580cf2fb4afb77b106d022ff043ad7e1e03530',
        'SOURCE_BINDING.json':'aed0ad08fe6dfdcd02f4b77f3d4092c8a8fe21c36fe64c5dafedee391fc48f8c',
        'SOURCE_AND_SCOPE.md':'e296b282e454cfb4b2d90041be1c48f1c6c3f1850dacec02bb20ecf6841913ea',
        'FREEZE_MANIFEST.json':None,
    },
}
def digest(b): return hashlib.sha256(b).hexdigest()
def save_once(p,b):
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists():
        assert p.read_bytes()==b, f'Existing review bytes differ: {p}'
    else: p.write_bytes(b)
rows=[]; dep_rows=[]
for packet, names in packets.items():
    for name, expected in names.items():
        src=C8/packet/name; b=src.read_bytes(); b.decode('utf-8-sig')
        sha=digest(b)
        if expected: assert sha==expected,(src,sha,expected)
        dst=HERE/'final_snapshots'/packet/name
        save_once(dst,b)
        rows.append({'source':str(src.relative_to(RELAY)).replace('\\','/'),
                     'snapshot':str(dst.relative_to(HERE)).replace('\\','/'),
                     'bytes':len(b),'sha256':sha})
    sb=json.loads((C8/packet/'SOURCE_BINDING.json').read_text(encoding='utf-8-sig'))
    for row in sb.get('sources',[]):
        src=RELAY/row['path']; b=src.read_bytes()
        assert digest(b)==row['sha256'],(src,digest(b),row['sha256'])
        if 'bytes' in row: assert len(b)==row['bytes']
        dep_rows.append({'packet':packet,'path':row['path'],'sha256':digest(b),'bytes':len(b)})
old=HERE/'snapshots/04_third_order_attack_PROOF.md'
new=HERE/'final_snapshots/third_order_attack/PROOF.md'
diff=''.join(difflib.unified_diff(old.read_text(encoding='utf-8-sig').splitlines(True),
                               new.read_text(encoding='utf-8-sig').splitlines(True),
                               fromfile='initial_third_order_PROOF.md',tofile='frozen_third_order_PROOF.md'))
save_once(HERE/'THIRD_ORDER_FINAL_DIFF.txt',diff.encode('utf-8'))
result={'observed_utc':datetime.now(timezone.utc).isoformat(),
        'operation':'read/hash and byte-exact review snapshots; no author edits',
        'inputs':rows,'author_source_rows_checked':dep_rows,
        'native_called':False,'git_called':False}
(HERE/'FINAL_BINDING.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({'snapshot_files':len(rows),'dependency_rows_checked':len(dep_rows),
                  'diff_bytes':len(diff.encode('utf-8')),'all_hashes_match':True}))
