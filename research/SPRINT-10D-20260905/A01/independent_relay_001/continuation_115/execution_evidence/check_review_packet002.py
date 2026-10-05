"""C115 read-only frozen packet binding check. No mathematical program/model calls."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, difflib
A=Path(__file__).resolve().parents[1]
P=A.parent/'continuation_097/native/generation/results/c018_topology/T020'
old=P/'review_packet001'; new=P/'review_packet002'
sha=lambda b:hashlib.sha256(b).hexdigest()
receipt=A/'runtime/REVIEW_PACKET002_ROOT_BYTE_CHECK.json'
assert not receipt.exists()
binding=json.loads((new/'BINDING.json').read_bytes())
rows=[]
for row in binding['files']:
    f=new/row['path']; assert f.resolve().is_relative_to(new.resolve())
    raw=f.read_bytes(); assert len(raw)==row['bytes'] and sha(raw)==row['sha256']
    same=None
    if (old/row['path']).exists(): same=raw==(old/row['path']).read_bytes()
    rows.append(dict(row, matches=True, byte_equal_to_packet001=same))
assert all(row['byte_equal_to_packet001'] is True for row in rows if row['path'].startswith('originals/') or row['path']=='DEFINITIONS.md')
checks=[]
for line in (new/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    expected,name=line.split(maxsplit=1); name=name.lstrip('*')
    f=new/name; assert f.resolve().is_relative_to(new.resolve())
    assert sha(f.read_bytes())==expected
    checks.append({'path':name,'sha256':expected,'matches':True})
diff=''.join(difflib.unified_diff((old/'PROOF.md').read_text(encoding='utf-8').splitlines(keepends=True),(new/'PROOF.md').read_text(encoding='utf-8').splitlines(keepends=True),fromfile='review_packet001/PROOF.md',tofile='review_packet002/PROOF.md'))
df=A/'runtime/REVIEW_PACKET002_ROOT_PROOF.diff'; assert not df.exists(); df.write_text(diff,encoding='utf-8',newline='\n')
value={'schema':'c115-root-frozen-packet-byte-check-v1','observed_utc':datetime.now(timezone.utc).isoformat(),'packet':'review_packet002','binding_sha256':sha((new/'BINDING.json').read_bytes()),'files':rows,'checksums':checks,'proof_diff_sha256':sha(df.read_bytes()),'proof_diff_read_scope':'Root read the complete actual no-index proof diff plus all 880 lines of packet001; unchanged ranges are byte-equivalent. Current STATEMENT, DEPENDENCIES, DIFF_AND_SCOPE and BINDING were read completely. A hash check is not a proof verdict.','old_originals_or_packet_changed':False,'new_mathematical_or_model_execution':False}
receipt.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'binding_sha256':value['binding_sha256'],'all_bound_files_match':True,'all_checksums_match':True,'old_originals_and_definitions_unchanged':True,'file_count':len(rows),'new_model_or_math_execution':False}))
