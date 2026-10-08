from pathlib import Path
import hashlib,json
from datetime import datetime,timezone
p=Path(__file__).resolve().parent
old=p/'curate_cb_7h_01_003.py'
new=p/'curate_cb_7h_01_004.py'
assert not new.exists()
raw=old.read_text(encoding='utf-8')
needle="    if src.suffix.lower() == '.log':"
replacement="""    if rel.as_posix() in declared_local:
        why = 'Author explicitly marked LOCAL_ONLY; exact original inventory hash/length verified.'
    elif any(x.lower() in {'sources', 'logs', 'downloads', '__pycache__', 'rendered', 'local_only', 'public_local_only'} for x in rel.parts):
        why = 'Raw stream/cache/retrieved corpus LOCAL_ONLY regardless of extension.'
    elif src.suffix.lower() == '.log':"""
assert raw.count(needle)==1
out=raw.replace(needle,replacement)
compile(out,str(new),'exec')
new.write_text(out,encoding='utf-8',newline='\n')
record={'observed_utc':datetime.now(timezone.utc).isoformat(),'source':old.name,'source_sha256':hashlib.sha256(old.read_bytes()).hexdigest(),'new':new.name,'new_sha256':hashlib.sha256(new.read_bytes()).hexdigest(),'reason':'Give explicit LOCAL_ONLY and raw-directory exclusion priority over .log normalization. At inspection no native .log files existed; this is a pre-execution privacy guard, not promotion of omitted data.','executed':'syntax compile only; curation/publish not run','old_bytes_preserved':True}
(p/'CURATOR_ADAPTATION_004.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record))

