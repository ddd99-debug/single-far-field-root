from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
required=['RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','RESUME.md','NET.md','ACCEPT.md','RESEARCH_MAP.md','DEPS.json','S.md','P.md','req1.json','resp1.json','S2.md','P2.md','req2.json','resp2.json','B.md','BIND.json','EX.md','check.log','jet.log','jet2.log']
for n in required: assert (p/n).is_file(),n
b=json.loads((p/'BIND.json').read_bytes())
for d in b['bindings']:
 for kind in ['request','statement','proof','response']:
  assert sha(p/d[kind])==d[kind+'_sha256']
 assert d['verdict']=='correct' and not d['errors'] and not d['gaps']
assert json.loads((p/'STATE_DELTA.json').read_bytes())['terminal_verdict']=='CHECKPOINT'
audit={'required_files_present':len(required),'exact_request_response_source_bindings':2,'both_native_verdicts':'correct, zero critical errors/gaps','phase013_entries_checked_unchanged':b['phase013_frozen_entries_checked'],'phase013_inventory_sha256':sha(p.parent/'phase_013'/'CHECKSUMS.sha256'),'terminal':'CHECKPOINT','original':'UNRESOLVED','no_original_blueprint_claimed':True}
(p/'AUDIT.json').write_bytes(json.dumps(audit,indent=2).encode())
files=sorted([f for f in p.rglob('*') if f.is_file() and f.name!='CHECKSUMS.sha256'],key=lambda f:f.relative_to(p).as_posix())
rows=[sha(f)+'  '+f.relative_to(p).as_posix() for f in files]
(p/'CHECKSUMS.sha256').write_bytes(('\n'.join(rows)+'\n').encode())
for line in (p/'CHECKSUMS.sha256').read_text().splitlines():
 expected,rel=line.split('  ',1); assert sha(p/rel)==expected
print(json.dumps({'files_hashed':len(files),'mismatches':0,'manifest_sha256':sha(p/'CHECKSUMS.sha256'),'frozen_phase013_inventory_sha256':audit['phase013_inventory_sha256'],'terminal':'CHECKPOINT','original':'UNRESOLVED'}))
