"""Read-only native freeze and existing archive-privacy guard preview."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, importlib.util, json

A=Path(__file__).resolve().parents[1]
P=A.parent/'continuation_097/native/generation/results/c018_topology/T016'
spec=importlib.util.spec_from_file_location('current_contract',A/'runtime/publication/c111_contract.py')
guard=importlib.util.module_from_spec(spec);spec.loader.exec_module(guard)
class Check:
    @staticmethod
    def need(value,message):
        if not value:raise AssertionError(message)
sha=lambda b:hashlib.sha256(b).hexdigest()
ready=json.loads((P/'FINAL_READY.json').read_bytes())
book=(P/ready['checksum_file']).read_bytes()
assert sha(book)==ready['checksum_sha256']
rows=[]
for line in book.decode('utf-8-sig').splitlines():
    digest,rel=line.split('  ',1)
    f=P/rel
    assert f.resolve().is_relative_to(P.resolve())
    assert sha(f.read_bytes())==digest,rel
    rows.append({'path':rel,'sha256':digest})
assert len(rows)==ready['checksum_entries']
allowed={'.md','.mmd','.json','.txt','.py','.ps1','.js','.mjs','.cjs','.tex','.sha256','.diff','.csv'}
included=[];excluded=[]
for f in sorted(P.rglob('*')):
    if not f.is_file():continue
    rel=f.relative_to(P);b=f.read_bytes()
    if f.name=='READ_EVENTS.jsonl':
        for line in b.splitlines():
            assert set(json.loads(line))<={'utc','path','start','end','total','sha256'}
        included.append({'path':rel.as_posix(),'bytes':len(b),'sha256':sha(b),'path_only_read_log':True})
        continue
    why=None
    if any(x.lower() in {'logs','downloads','__pycache__','rendered'} for x in rel.parts):why='Raw/cache/retrieved material LOCAL_ONLY'
    elif f.suffix.lower() not in allowed:why='Uncurated stream/config/binary LOCAL_ONLY'
    else:
        try:
            b.decode('utf-8');assert b'\0' not in b and len(b)<=1000000
            guard.privacy_guard(Check,f,b)
        except (AssertionError,UnicodeDecodeError) as ex:why=str(ex)
    rec={'path':rel.as_posix(),'bytes':len(b),'sha256':sha(b)}
    if why:excluded.append(dict(rec,reason=why))
    else:included.append(rec)
out=A/'runtime/FINAL_NATIVE_FREEZE_PRIVACY.json';assert not out.exists()
out.write_text(json.dumps({'schema':'c111-root-native-freeze-privacy-v1',
    'observed_utc':datetime.now(timezone.utc).isoformat(),'frozen_entries':len(rows),
    'all_native_freeze_entries_exact':True,'ready_sha256':sha((P/'FINAL_READY.json').read_bytes()),
    'existing_privacy_guard_unchanged':True,'eligible':included,'local_only':excluded,
    'raw_private_transcript_or_credential_exported':False},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'frozen_entries':len(rows),'all_exact':True,'eligible_files':len(included),'local_only_files':len(excluded)}))
