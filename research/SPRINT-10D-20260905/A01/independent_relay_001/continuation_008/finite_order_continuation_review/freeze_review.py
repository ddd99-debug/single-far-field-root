"""Freeze only this independent review, checking actual bound bytes first."""
from pathlib import Path
import hashlib, json
from datetime import datetime, timezone

HERE=Path(__file__).resolve().parent
RELAY=HERE.parent.parent
def sha(b): return hashlib.sha256(b).hexdigest()
binding=json.loads((HERE/'FINAL_BINDING.json').read_text(encoding='utf-8'))
for row in binding['inputs']:
    a=(RELAY/row['source']).read_bytes()
    b=(HERE/row['snapshot']).read_bytes()
    assert a==b and len(a)==row['bytes'] and sha(a)==row['sha256']
for row in binding['author_source_rows_checked']:
    b=(RELAY/row['path']).read_bytes()
    assert sha(b)==row['sha256'] and len(b)==row['bytes']
checks=json.loads((HERE/'exact_counterchecks.json').read_text(encoding='utf-8'))
assert checks['result']=='PASS' and checks['check_count']==3366
assert len(checks['checks'])==3366 and all(r['passed'] for r in checks['checks'])
assert sha((HERE/'exact_counterchecks.py').read_bytes())==checks['source_sha256']
assert not (HERE/'FREEZE_MANIFEST.json').exists(), 'Review already frozen'
rows=[]
for p in sorted(HERE.rglob('*')):
    if not p.is_file() or p.name in {'FREEZE_MANIFEST.json','CHECKSUMS.sha256'}: continue
    b=p.read_bytes(); b.decode('utf-8-sig')
    rows.append({'path':p.relative_to(HERE).as_posix(),'bytes':len(b),'sha256':sha(b)})
manifest={
    'frozen_utc':datetime.now(timezone.utc).isoformat(),
    'reviewer':'/root/final_scope_audit',
    'contract':'A_INDEPENDENT_RELAY_V1_20260908',
    'configured_model':'GPT-6 Astra / ultra',
    'scope_verdict':'NO_LOAD_BEARING_GAP_FOUND_IN_THE_EXACT_BOUND_CLAIMS',
    'original_goal':'UNRESOLVED',
    'native_run_by_reviewer':False,
    'finite_exact_checks':3366,
    'source_rows_checked':len(binding['author_source_rows_checked']),
    'final_input_snapshots':len(binding['inputs']),
    'self_exclusions':['FREEZE_MANIFEST.json','CHECKSUMS.sha256'],
    'files':rows,
}
(HERE/'FREEZE_MANIFEST.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
lines=[r['sha256']+'  '+r['path'] for r in rows]
lines.append(sha((HERE/'FREEZE_MANIFEST.json').read_bytes())+'  FREEZE_MANIFEST.json')
(HERE/'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n',encoding='utf-8')
for row in rows:
    b=(HERE/row['path']).read_bytes()
    assert len(b)==row['bytes'] and sha(b)==row['sha256']
print(json.dumps({'files':len(rows),'all_bound_bytes_checked':True,
      'hashes':{n:sha((HERE/n).read_bytes()) for n in
      ['AUDIT.md','ENTIRE_SPACE_AND_LINEAR_SCALE_AUDIT.md','FINAL_BINDING.json',
       'exact_counterchecks.py','exact_counterchecks.json','FREEZE_MANIFEST.json']}}))
