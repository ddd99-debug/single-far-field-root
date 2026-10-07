"""Read-only reconstruction of earlier manifests; write only a NEW audit file."""
from pathlib import Path
import argparse,hashlib,json,datetime
root=Path.cwd().resolve()
out=root/'results'/'relay001'/'continuation_013_second_order'
parser=argparse.ArgumentParser(); parser.add_argument('--check-only',action='store_true'); args=parser.parse_args()
def inside(p):
    q=p.resolve()
    if not q.is_relative_to(root): raise ValueError('Path outside workspace')
    return q
specs=[
 ('continuation_013',root/'results/relay001/continuation_013/CHECKSUMS.sha256',root),
 ('continuation_013_postcomparison',root/'results/relay001/continuation_013_postcomparison/CHECKSUMS.sha256',root),
 ('new_bounded_helper',out/'resonance/CHECKSUMS.sha256',out/'resonance')]
reports=[]
for label,manifest,base in specs:
    entries=[]
    for line in manifest.read_text(encoding='utf-8-sig').splitlines():
        if not line.strip() or line.startswith('#'): continue
        digest,rel=line.split(None,1); rel=rel.lstrip('* ')
        p=inside(base/rel)
        actual=hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None
        entries.append({'path':str(p.relative_to(root)).replace('\\','/'),'expected':digest,'actual':actual,'matched':actual==digest})
    reports.append({'label':label,'manifest':str(manifest.relative_to(root)).replace('\\','/'),
                    'manifest_sha256':hashlib.sha256(manifest.read_bytes()).hexdigest(),
                    'count':len(entries),'all_matched':all(e['matched'] for e in entries),'entries':entries})
result={'checked_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'read_only_targets':True,'all_matched':all(r['all_matched'] for r in reports),'reports':reports}
if not args.check_only:
    dest=out/'PRESERVATION.json'
    if dest.exists(): raise FileExistsError(dest)
    dest.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'all_matched':result['all_matched'],'reports':[{k:r[k] for k in ['label','count','all_matched','manifest_sha256']} for r in reports]},indent=2))
if not result['all_matched']: raise SystemExit(1)
