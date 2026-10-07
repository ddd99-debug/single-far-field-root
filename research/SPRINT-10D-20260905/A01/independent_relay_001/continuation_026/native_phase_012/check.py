from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def sha(b):return hashlib.sha256(b).hexdigest()
req=json.loads((p/'req1.json').read_bytes())
binding={k:{'matches':req[k].encode()==(p/n).read_bytes(),'bytes':len(req[k].encode()),'sha256':sha(req[k].encode())} for k,n in [('statement','S.md'),('proof','P.md')]}
assert all(x['matches'] for x in binding.values())
old=json.loads((p/'OLD.json').read_bytes());oldmatches={n:sha((p.parent/'phase_011'/n).read_bytes())==v['sha256'] for n,v in old.items()}
assert all(oldmatches.values())
replay={n:json.loads((p/n).read_bytes())==json.loads((p.parent/'phase_011'/n).read_bytes()) for n in ['core.json','angle.json']}
assert all(replay.values())
counts={};errors=[]
for d in sorted(p.parent.glob('phase_*')):
 if d==p or not d.is_dir():continue
 f=d/'CHECKSUMS.sha256'
 if not f.exists():continue
 count=0
 for line in f.read_text().splitlines():
  if not line.strip():continue
  h,n=line.split(None,1);n=n.strip().lstrip('*')
  target=(d/n).resolve()
  if not target.is_relative_to(p.parent.resolve()):
   errors.append({'manifest':d.name,'path':n,'error':'target outside allowed result root; not read'});continue
  if not target.is_file():errors.append({'manifest':d.name,'path':n,'error':'missing'});continue
  if sha(target.read_bytes())!=h:errors.append({'manifest':d.name,'path':n,'error':'hash mismatch'})
  count+=1
 counts[d.name]=count
out={'request_binding':binding,'selected_frozen_phase011_bindings':oldmatches,'canonical_replay_JSON_equality':replay,'older_manifest_entries_checked':counts,'older_manifest_errors':errors,'actual_request_sha256':sha((p/'req1.json').read_bytes())}
(p/'check.json').write_bytes(json.dumps(out,indent=2).encode())
print(json.dumps(out,indent=2))
assert not errors
