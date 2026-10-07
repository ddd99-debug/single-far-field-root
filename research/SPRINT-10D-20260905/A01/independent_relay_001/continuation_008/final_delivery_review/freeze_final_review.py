"""Freeze review evidence only; recheck source bytes, never mutate root files."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
HERE=Path(__file__).resolve().parent
RELAY=HERE.parent.parent
def sha(b): return hashlib.sha256(b).hexdigest()
binding=json.loads((HERE/'FINAL_REPORT_BINDING.json').read_text(encoding='utf-8'))
for r in binding['report_snapshots']:
    a=(RELAY/r['path']).read_bytes(); b=(HERE/r['snapshot']).read_bytes()
    assert a==b and len(a)==r['bytes'] and sha(a)==r['sha256']
for run in binding['native_requests']:
    for r in run['files']:
        b=(RELAY/r['path']).read_bytes()
        assert len(b)==r['bytes'] and sha(b)==r['sha256']
for r in binding['runtime_sources']+[binding['publisher_source']]:
    b=(RELAY/r['path']).read_bytes()
    assert len(b)==r['bytes'] and sha(b)==r['sha256']
assert not (HERE/'FREEZE_MANIFEST.json').exists()
rows=[]
for p in sorted(HERE.rglob('*')):
    if not p.is_file() or p.name in {'FREEZE_MANIFEST.json','CHECKSUMS.sha256'}: continue
    b=p.read_bytes(); b.decode('utf-8-sig')
    assert p.suffix.lower()!='.log'
    rows.append({'path':p.relative_to(HERE).as_posix(),'bytes':len(b),'sha256':sha(b)})
m={'frozen_utc':datetime.now(timezone.utc).isoformat(),
   'reviewer':'/root/final_scope_audit','contract':'A_INDEPENDENT_RELAY_V1_20260908',
   'verdict':'NO_REMAINING_REQUIRED_REPORT_SCOPE_CORRECTION_FOUND',
   'native_results_bound':10,'current_report_and_scope_snapshots':15,
   'original_goal':'UNRESOLVED_ACTIVE','git_index_commit_ci_pass_claimed':False,
   'remote_publication_observed':False,'new_native_called':False,
   'self_exclusions':['FREEZE_MANIFEST.json','CHECKSUMS.sha256'],'files':rows}
(HERE/'FREEZE_MANIFEST.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=[r['sha256']+'  '+r['path'] for r in rows]
lines.append(sha((HERE/'FREEZE_MANIFEST.json').read_bytes())+'  FREEZE_MANIFEST.json')
(HERE/'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n',encoding='utf-8')
for r in rows: assert sha((HERE/r['path']).read_bytes())==r['sha256']
print(json.dumps({'files':len(rows),'all_bytes_checked':True,
    'hashes':{n:sha((HERE/n).read_bytes()) for n in
    ['FINAL_REVIEW.md','FINAL_REPORT_BINDING.json','FREEZE_MANIFEST.json']},
    'git_ci_or_publication_pass':False}))
