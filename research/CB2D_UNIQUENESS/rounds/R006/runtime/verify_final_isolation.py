"""Read-only R001-R006 byte/path audit and exact R006 fixed-input audit."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,subprocess

R=Path(__file__).resolve().parent
ROUND=R.parent
REPO=R.parents[4]
PREFIX='research/CB2D_UNIQUENESS/rounds/R006/'
TASK='c1a8552dfc72addae57bdc91335dfcf1fbbaa20c'
def sha(b): return hashlib.sha256(b).hexdigest()
def git(*args): return subprocess.check_output(['git',*args],cwd=REPO)
baseline=json.loads((R/'OLD_ROUNDS_IMMUTABILITY_BASELINE.json').read_text(encoding='utf-8'))
expected={r['path']:r for r in baseline['files']}
rows=[]
for path,entry in expected.items():
    p=REPO/path
    actual=sha(p.read_bytes()) if p.is_file() else None
    rows.append({'path':path,'expected_sha256':entry['sha256'],'actual_sha256':actual,'unchanged':actual==entry['sha256']})
current=set()
for number in range(1,6):
    old=ROUND.parent/f'R{number:03d}'
    for p in old.rglob('*'):
        if p.is_file() and not any(x in {'.git','__pycache__'} for x in p.relative_to(old).parts):
            current.add(p.relative_to(REPO).as_posix())
inputs=[]
for name in ['TASK.md','REVIEW_AND_TARGET.md','MANIFEST.json']:
    fixed=git('show',TASK+':'+PREFIX+name)
    b=(ROUND/name).read_bytes()
    inputs.append({'path':PREFIX+name,'fixed_sha256':sha(fixed),'actual_sha256':sha(b),'byte_equal':fixed==b})
outside=[p for p in git('diff','--name-only','HEAD').decode('utf-8').splitlines() if not p.startswith(PREFIX)]
out={'observed_at_utc':datetime.now(timezone.utc).isoformat(),'round':'CB2D-R006',
     'old_files_count':len(rows),'old_files':rows,
     'new_paths_in_old_rounds':sorted(current-set(expected)),
     'missing_paths_in_old_rounds':sorted(set(expected)-current),
     'old_rounds_all_unchanged':all(x['unchanged'] for x in rows) and current==set(expected),
     'fixed_task_commit':TASK,'fixed_input_files':inputs,
     'all_frozen_input_bytes_unchanged':all(x['byte_equal'] for x in inputs),
     'tracked_changes_outside_R006':outside,
     'limit':'Exact prior-round byte/path checks with the same .git/__pycache__ exclusions as the initial baseline; no claim of continuous monitoring of unrelated services.'}
(R/'FINAL_ISOLATION_AUDIT.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:out[k] for k in ['observed_at_utc','old_files_count','old_rounds_all_unchanged','new_paths_in_old_rounds','missing_paths_in_old_rounds','all_frozen_input_bytes_unchanged','tracked_changes_outside_R006']}))
raise SystemExit(0 if out['old_rounds_all_unchanged'] and out['all_frozen_input_bytes_unchanged'] and not outside else 1)
