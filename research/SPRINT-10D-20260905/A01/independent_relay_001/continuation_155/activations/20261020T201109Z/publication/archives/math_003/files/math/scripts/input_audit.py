"""Read-only byte binding audit; writes only this activation's results."""
from pathlib import Path
import hashlib, json, datetime

root = Path(__file__).resolve().parents[3]
records = json.loads((root/'data/c155.refs/FIXED_SOURCE_MAP.json').read_text(encoding='utf-8'))
out = []
for entry in records:
    path = (root/entry['local']).resolve()
    if not path.is_relative_to(root):
        raise RuntimeError('Out-of-workspace path in source map')
    data = path.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    blob = hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    out.append(dict(id=entry['id'],local=entry['local'],commit=entry['commit'],
                    source_path=entry['path'],bytes=len(data),sha256=sha,git_blob_sha1=blob,
                    matches=(len(data)==entry['bytes'] and sha==entry['sha256'] and blob==entry['git_blob_sha1'])))
result=dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
            kind='source identity only, not mathematical reading or proof verification',
            workspace=str(root),all_match=all(e['matches'] for e in out),entries=out)
target=root/'results/c155/INPUT_BYTE_AUDIT.json'
target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(dict(objects=len(out),all_match=result['all_match'],output=str(target))))
if not result['all_match']:
    raise SystemExit(1)
