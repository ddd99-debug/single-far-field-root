from pathlib import Path
import shutil,json,hashlib
from datetime import datetime,timezone
R=Path.cwd()/'results/c018_topology/T035'; P=R/'review_packet002'
assert not P.exists()
shutil.copytree(R/'review_packet001',P)
old='Every square-root interval is checked by integer squaring; division asserts zero is excluded.'
new='Square-root enclosures are constructed from exact integer isqrt bounds; the angular helper additionally checks the squared inequalities. Division asserts zero is excluded.'
src=R/'lead/M003_COMPLETE_CERTIFICATE_PROOF.md'; s=src.read_text(encoding='utf-8');assert s.count(old)==1
s=s.replace(old,new)
newsrc=R/'lead/M004_COMPLETE_CERTIFICATE_PROOF_CLARIFIED.md';newsrc.write_text(s,encoding='utf-8')
(P/'PROOF.md').write_text(s,encoding='utf-8')
bindings=json.loads((P/'SOURCE_BINDING.json').read_text())
for v in bindings:
 if v['packet']=='PROOF.md':
  v.update(source=newsrc.relative_to(Path.cwd()).as_posix(),bytes=(P/'PROOF.md').stat().st_size,sha256=hashlib.sha256((P/'PROOF.md').read_bytes()).hexdigest())
(P/'SOURCE_BINDING.json').write_text(json.dumps(bindings,indent=2)+'\n',encoding='utf-8')
(P/'DIFF_FROM_PACKET001.json').write_text(json.dumps({'mathematical_statement_changed':False,'code_or_computation_changed':False,'old_text':old,'new_text':new,'reason':'Literal provenance correction: integration uses isqrt construction, angular helper also squares/asserts. Original packet001 preserved; no review yet on either.'},indent=2)+'\n',encoding='utf-8')
entries=[]
for p in sorted(P.rglob('*')):
 if p.is_file() and p.name!='FROZEN_BINDING.json':entries.append({'path':p.relative_to(P).as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
(P/'FROZEN_BINDING.json').write_text(json.dumps({'created_utc':datetime.now(timezone.utc).isoformat(),'object':'T035 fixed actual phase/growth certificate002; provenance wording only','files':entries},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'packet':str(P),'files_bound':len(entries),'binding_sha256':hashlib.sha256((P/'FROZEN_BINDING.json').read_bytes()).hexdigest()}))
