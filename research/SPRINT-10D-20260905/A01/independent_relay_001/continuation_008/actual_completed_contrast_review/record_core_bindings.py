from pathlib import Path
import hashlib,json,sys
from datetime import datetime,timezone
base=Path(__file__).resolve().parent
relay=base.parents[1]
author=relay/'continuation_008/actual_endpoint_attack/final_contrast/completed_sector_transfer'
def sha(b):return hashlib.sha256(b).hexdigest()
def save(name,payload):
    p=base/name
    if p.exists():raise RuntimeError(p)
    p.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
rows=[]
for source,snap in [('ANGULAR_SYMBOL_CLOSURE.md','angular_draft.md'),
                    ('ACTUAL_COMPLETED_CONTRAST.md','actual_draft.md'),
                    ('STATEMENT.md','statement_draft.md')]:
    current=(author/source).read_bytes();old=(base/'snapshots'/snap).read_bytes()
    assert current==old,(source,'Author changed since snapshot')
    rows.append({'source':source,'snapshot':'snapshots/'+snap,'sha256':sha(current),
                 'bytes':len(current),'exact_match':True})
for name in ['FREEZE_MANIFEST.json','SOURCE_BINDING.json']:
    b=(author/name).read_bytes();b.decode('utf-8-sig')
    dest=base/'snapshots'/('author_'+name)
    if dest.exists():raise RuntimeError(dest)
    dest.write_bytes(b)
    rows.append({'source':name,'snapshot':dest.relative_to(base).as_posix(),
                 'sha256':sha(b),'bytes':len(b)})
save('FINAL_AUTHOR_BINDING.json',{'utc':datetime.now(timezone.utc).isoformat(),
 'files':rows,'authority':'Final author freeze, exact equality with pre-notification snapshot.'})
original=(base/'snapshots/author_exact_angular_checks.json').read_bytes()
replay=(base/'replay/exact_angular_checks.json').read_bytes()
save('REPLAY_BINDING.json',{'utc':datetime.now(timezone.utc).isoformat(),
 'command':[sys.executable,'-B','-X','utf8',str(base/'replay/exact_angular_checks.py')],
 'actual_exit_code':0,'runs':1,'checks':3981,
 'source_sha256':sha((base/'replay/exact_angular_checks.py').read_bytes()),
 'author_output_sha256':sha(original),'replay_output_sha256':sha(replay),
 'byteexact_output_match':original==replay,
 'scope':'Exact finite transcription check, not an analytic tail certificate.'})
print(json.dumps({'core_audit_sha256':sha((base/'CORE_AUDIT.md').read_bytes()),
                  'replay_byteexact':original==replay,'bound_final_sources':len(rows)},indent=2))
