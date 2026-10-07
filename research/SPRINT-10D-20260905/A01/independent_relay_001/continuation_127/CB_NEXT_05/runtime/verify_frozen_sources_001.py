"""Read-only byte preservation check for the exact watched baseline sources."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, subprocess
B = Path(__file__).resolve().parents[1]
R = Path('G:/RH_A01_20260908_001/publication')
out = B/'runtime/PRIOR_FREEZE_END.json'
assert not out.exists(), 'Preserve first observation; do not overwrite.'
start = json.loads((B/'runtime/PRIOR_FREEZE_START.json').read_bytes())
snapshot = json.loads((B/'runtime/publication/SNAPSHOT_RECEIPT.json').read_bytes())
sha = lambda b: hashlib.sha256(b).hexdigest()
failures = []
for row in start['files']:
    f = Path(row['path'])
    if not f.is_file():
        failures.append({'path':row['path'],'status':'MISSING'})
        continue
    raw = f.read_bytes()
    if len(raw) != row['bytes'] or sha(raw) != row['sha256']:
        failures.append({'path':row['path'],'status':'BYTES_CHANGED'})
def git(*args):
    return subprocess.run(['git',*args],cwd=R,check=True,capture_output=True,text=True).stdout.strip()
head = git('rev-parse','HEAD')
branch = git('branch','--show-current')
idx = Path(git('rev-parse','--git-path','index'))
if not idx.is_absolute():
    idx = R/idx
index_sha = sha(idx.read_bytes())
result = {'schema':'cb-next-05-frozen-source-end-v1',
    'observed_utc':datetime.now(timezone.utc).isoformat(),
    'mathematical_baseline':start['mathematical_baseline'],
    'watched_files':len(start['files']),'failed_comparisons':failures,
    'all_watched_bytes_match':not failures,'semantic_acceptance':False,
    'actual_local_head':head,'head_unchanged':head==snapshot['local_head'],
    'actual_author_branch':branch,'author_branch_unchanged':branch=='author/sprint10d-a01-independent-control',
    'original_index_sha256':index_sha,'original_index_unchanged':index_sha==snapshot['original_index_sha256'],
    'scope':'Exact declared watched old archive/copied-source files, HEAD, original index and branch; not a complete untracked-workspace content census.',
    'source_writes':0,'reset_or_fetch':False}
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(result,ensure_ascii=False))
assert not failures and result['head_unchanged'] and result['original_index_unchanged'] and result['author_branch_unchanged']
