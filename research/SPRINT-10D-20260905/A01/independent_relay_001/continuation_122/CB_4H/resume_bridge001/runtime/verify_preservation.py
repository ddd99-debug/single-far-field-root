"""Read-only end-of-bridge preservation audit. No restore/reset operation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,os,subprocess

B=Path(__file__).resolve().parents[1]
R=B.parents[2]
REPO=R.parents[3]
bound=json.loads((B/'BOUNDARY.json').read_bytes())
base=json.loads((B/'PRESERVATION_BASELINE.json').read_bytes())
G=Path(bound['native_workspace'])
F=G/'results/c018_topology/T027/frozen_user_stop001'
AF=R/'continuation_122/CB_4H/topology_T027/frozen_user_stop001'
OUT=B/'runtime/PRESERVATION_FINAL.json'
assert not OUT.exists()
sha=lambda x:hashlib.sha256(x).hexdigest()
env=dict(os.environ,GIT_OPTIONAL_LOCKS='0')
def git(*args):
    r=subprocess.run(['git','-c','core.longpaths=true','-c','core.fsmonitor=false',*args],cwd=REPO,env=env,capture_output=True)
    assert r.returncode==0,r.stderr.decode(errors='replace')
    return r.stdout

start=datetime.now(timezone.utc).isoformat()
assert git('rev-parse','HEAD').decode().strip()==base['head']
assert git('branch','--show-current').decode().strip()==base['branch']
assert sha(Path(base['index_path']).read_bytes())==base['index_sha256']
remote=git('ls-remote','origin','refs/heads/'+base['branch']).decode().split()[0]
assert remote==base['remote_head']
changes=[]
for row in base['old_native_files']:
    file=G/row['path']
    if not file.is_file():
        changes.append({'path':row['path'],'kind':'missing'})
        continue
    raw=file.read_bytes()
    if len(raw)!=row['bytes'] or sha(raw)!=row['sha256']:
        changes.append({'path':row['path'],'kind':'bytes_changed','actual_bytes':len(raw),'actual_sha256':sha(raw)})
pins=[]
for row in base['frozen_pins']:
    raw=(F/row['path']).read_bytes()
    archived=(AF/row['path']).read_bytes()
    repo_path=(AF/row['path']).relative_to(REPO).as_posix()
    committed=git('show',remote+':'+repo_path)
    assert raw==archived==committed
    assert len(raw)==row['bytes'] and sha(raw)==row['sha256']
    pins.append({'path':row['path'],'bytes':len(raw),'sha256':sha(raw),'native_local_archive_frozen_commit_equal':True})
record={'observed_start_utc':start,'observed_end_utc':datetime.now(timezone.utc).isoformat(),'old_native_files_checked':len(base['old_native_files']),'old_native_changes':changes,'frozen_pins':pins,'local_HEAD':base['head'],'local_branch':base['branch'],'original_index_sha256':base['index_sha256'],'author_remote_head':remote,'no_reset_or_restore':True,'frozen_source_bytes_preserved':not changes,'baseline_full_private_ledger_sha256':sha((B/'PRESERVATION_BASELINE.json').read_bytes()),'hash_check_is_not_mathematical_reading':True}
OUT.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({k:v for k,v in record.items() if k not in {'frozen_pins','old_native_changes'}},indent=2))
if changes:raise RuntimeError('Old native bytes changed; inspect actual preservation receipt. No automatic restoration.')
