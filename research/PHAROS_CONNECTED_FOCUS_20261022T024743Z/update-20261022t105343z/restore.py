from pathlib import Path
import argparse,gzip,hashlib,json
p=argparse.ArgumentParser();p.add_argument('repository_root');p.add_argument('manifest');p.add_argument('destination');a=p.parse_args()
r=Path(a.repository_root).resolve();dest=Path(a.destination).resolve()
assert not dest.exists(), 'Use a new destination directory.'
entries=json.loads(Path(a.manifest).read_text())['entries']
for e in entries:
 q=(r/e['repository_path']).resolve();f=(dest/e['logical_path']).resolve()
 assert q.is_relative_to(r) and f.is_relative_to(dest)
 b=q.read_bytes();assert hashlib.sha256(b).hexdigest()==e['stored_sha256']
 b=gzip.decompress(b) if e['encoding']=='gzip' else b
 assert len(b)==e['bytes'] and hashlib.sha256(b).hexdigest()==e['sha256']
 f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b)
print('Restored',len(entries),'public research files to',dest)
