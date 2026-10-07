"""Read-only UTF-8, size, and unchanged private-field guard for exact index shards."""
from pathlib import Path
import sys,json,hashlib
A=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(A/'runtime/publication'))
from c107_contract import privacy_guard
class Guard:
    @staticmethod
    def need(condition,message):
        if not condition:raise ValueError(message)
checked=[];errors=[]
for file in sorted((A/'corpus_archive').rglob('*')):
    if not file.is_file():continue
    raw=file.read_bytes()
    try:
        raw.decode('utf-8')
        assert len(raw)<=1000000 and b'\0'not in raw
        privacy_guard(Guard,file,raw)
        checked.append({'path':file.relative_to(A).as_posix(),'bytes':len(raw),
            'sha256':hashlib.sha256(raw).hexdigest()})
    except (ValueError,AssertionError,UnicodeDecodeError)as error:
        errors.append({'path':file.relative_to(A).as_posix(),'error':str(error)})
out={'schema':'c107-corpus-archive-preflight-v1','files':len(checked),'errors':errors,
    'all_metadata_shards_private_field_guard_passed':not errors,
    'all_rows':checked,'source_bodies_or_private_transcripts_archived':False}
dest=A/'runtime/CORPUS_ARCHIVE_PREFLIGHT.json'
assert not dest.exists()
dest.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({key:value for key,value in out.items()if key!='all_rows'}))
assert not errors
