from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,difflib,sys

sys.stdout.reconfigure(encoding='utf-8')
out=Path(__file__).resolve().parent
assert out.name=='ideal_cubic_sector_review'
src=out.parent/'ideal_cubic_sector'
snap=out/'author_snapshots'
assert not (out/'FREEZE_MANIFEST.json').exists(), 'Write-once freeze'
assert not (out/'CHECKSUMS.sha256').exists(), 'Write-once freeze'
sha=lambda b:hashlib.sha256(b).hexdigest()
author_raw=(snap/'FREEZE_MANIFEST.json').read_bytes()
assert sha(author_raw)=='d6509424641e6ebff43f7235c45e332591e9560b86f049b34fe4d5ee4756ee2d'
assert (src/'FREEZE_MANIFEST.json').read_bytes()==author_raw
author_manifest=json.loads(author_raw.decode('utf-8'))
for entry in author_manifest['files']:
    data=(src/entry['path']).read_bytes()
    assert sha(data)==entry['sha256'] and len(data)==entry['bytes']
    assert data==(snap/entry['path']).read_bytes()

old=(snap/'history/IDEAL_CUBIC_SECTOR_WATSON_draft.md').read_text(encoding='utf-8')
new=(snap/'IDEAL_CUBIC_SECTOR_WATSON.md').read_text(encoding='utf-8')
diff=''.join(difflib.unified_diff(old.splitlines(keepends=True),new.splitlines(keepends=True),fromfile='draft',tofile='frozen'))
assert diff==(snap/'history/DRAFT_TO_FROZEN.diff').read_text(encoding='utf-8')
(out/'INDEPENDENT_DRAFT_TO_FINAL.diff.txt').write_text(diff,encoding='utf-8',newline='\n')
comparison=json.loads((out/'REPLAY_COMPARISON.json').read_text(encoding='utf-8'))
assert comparison['byte_equal'] and comparison['all_277_records_equal'] and comparison['replay_exit_code']==0
now=datetime.now(timezone.utc).isoformat()
ap=out/'AUDIT.md'
a=ap.read_text(encoding='utf-8')
assert a.count('FREEZE_UTC_PENDING')==1
ap.write_text(a.replace('FREEZE_UTC_PENDING',now),encoding='utf-8',newline='\n')
records=[]
for p in sorted(out.rglob('*')):
    if p.is_file():
        b=p.read_bytes(); records.append(dict(path=p.relative_to(out).as_posix(),bytes=len(b),sha256=sha(b)))
m=dict(frozen_at=now,reviewer='/root/azimuthal_audit',finding='No material mathematical gap found in the complete final ideal/localized-symbol theorem',author_manifest_sha256=sha(author_raw),source_entries_verified=len(author_manifest['files']),complete_draft_to_final_diff_equal=True,replay=comparison,native_verification_by_reviewer=False,original_goal='UNRESOLVED',files=records)
(out/'FREEZE_MANIFEST.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
paths=sorted(p for p in out.rglob('*') if p.is_file() and p.name!='CHECKSUMS.sha256')
checks=''.join(sha(p.read_bytes())+'  '+p.relative_to(out).as_posix()+'\n' for p in paths)
(out/'CHECKSUMS.sha256').write_text(checks,encoding='utf-8',newline='\n')
for line in checks.splitlines():
    h,p=line.split('  ',1);assert sha((out/p).read_bytes())==h
print(json.dumps(dict(frozen_at=now,files=len(paths)+1,hashes={n:sha((out/n).read_bytes()) for n in ['AUDIT.md','INDEPENDENT_DERIVATION.md','FREEZE_MANIFEST.json','CHECKSUMS.sha256']}),ensure_ascii=False,indent=2))
