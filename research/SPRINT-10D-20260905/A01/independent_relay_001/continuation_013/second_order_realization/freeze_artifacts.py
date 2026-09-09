"""One-way noncyclic freeze; --check is entirely read-only."""
from pathlib import Path
import hashlib,json,datetime,argparse
root=Path.cwd().resolve(); pid='relay001/continuation_013_second_order'
out=root/'results'/pid; manifest=out/'CHECKSUMS.sha256'
parser=argparse.ArgumentParser(); parser.add_argument('--check',action='store_true'); args=parser.parse_args()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def safe(p):
    q=p.resolve()
    if not q.is_relative_to(root): raise ValueError('Outside workspace')
    return q
if args.check:
    failed=[]; count=0
    for line in manifest.read_text().splitlines():
        if not line.strip() or line.startswith('#'): continue
        digest,rel=line.split(None,1); p=safe(root/rel.strip()); count+=1
        if not p.is_file() or sha(p)!=digest: failed.append(rel)
    print(json.dumps({'checked':count,'all_matched':not failed,'mismatches':failed,'read_only':True},indent=2))
    if failed: raise SystemExit(1)
else:
    meta=out/'FREEZE_METADATA.json'
    if manifest.exists() or meta.exists(): raise FileExistsError('Already frozen')
    excluded=[f'logs/{pid}/native.log',f'logs/{pid}/run_status.json',f'results/{pid}/CHECKSUMS.sha256']
    data={'frozen_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
          'problem_id':pid,'terminal_verdict':'CHECKPOINT',
          'excluded_runtime_owned_live_files':excluded[:2],
          'self_exclusion':excluded[2],
          'noncyclic':'This metadata contains no digest of the enclosing manifest.',
          'write_boundary':'Only this new problem results, memory, logs and refs; earlier files read-only',
          'native_verifier_runs':0,'original_goal_complete':False}
    meta.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    bases=[out,root/'memory'/pid,root/'logs'/pid,root/'data'/f'{pid}.refs']
    files={safe(p) for base in bases for p in base.rglob('*') if p.is_file()}
    files.update([root/'AGENTS.md',root/'data'/f'{pid}.md',
                  root/'results/relay001/continuation_013/CHECKSUMS.sha256',
                  root/'results/relay001/continuation_013_postcomparison/CHECKSUMS.sha256'])
    files={p for p in files if p.relative_to(root).as_posix() not in excluded}
    entries=[sha(p)+'  '+p.relative_to(root).as_posix() for p in sorted(files,key=lambda p:p.relative_to(root).as_posix())]
    manifest.write_bytes(('\n'.join(entries)+'\n').encode('utf-8'))
    print(json.dumps({'frozen_files':len(entries),'manifest_sha256':sha(manifest),'excluded':excluded,'terminal_verdict':'CHECKPOINT'},indent=2))
