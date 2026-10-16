"""Read-only old-round and current-input byte audit; writes R003 only."""
import hashlib,json,subprocess
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent;ROUND=R.parent;REPO=R.parents[4]
baseline=json.loads((R/'OLD_ROUNDS_IMMUTABILITY_BASELINE.json').read_text(encoding='utf-8'))
rows=[]
for x in baseline['files']:
    p=REPO/x['path'];actual=hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None
    rows.append({'path':x['path'],'expected_sha256':x['sha256'],'actual_sha256':actual,'unchanged':actual==x['sha256']})
pub=json.loads((R/'INPUT_PUBLICATION.json').read_text(encoding='utf-8'))
paths=(R/'INPUT_PUBLICATION_PATHS.txt').read_text(encoding='utf-8').splitlines()
input_rows=[]
for path in paths:
    fixed=subprocess.check_output(['git','show',pub['input_commit']+':'+path],cwd=REPO)
    actual=(REPO/path).read_bytes()
    input_rows.append({'path':path,'byte_equal':fixed==actual,'fixed_sha256':hashlib.sha256(fixed).hexdigest(),'actual_sha256':hashlib.sha256(actual).hexdigest()})
outside=[p for p in subprocess.check_output(['git','diff','--name-only','HEAD'],cwd=REPO).decode().splitlines() if not p.startswith('research/CB2D_UNIQUENESS/rounds/R003/')]
out={'observed_at_utc':datetime.now(timezone.utc).isoformat(),'round':'CB2D-R003-20261016','old_files_count':len(rows),'old_rounds_all_unchanged':all(x['unchanged'] for x in rows),'old_files':rows,'input_archive_commit':pub['input_commit'],'input_files':input_rows,'all_frozen_input_bytes_unchanged':all(x['byte_equal'] for x in input_rows),'tracked_changes_outside_R003':outside,'limit':'Only old rounds and actual file mutations are audited; unrelated services are not continuously monitored.'}
(R/'ISOLATION_AUDIT.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:out[k] for k in ['observed_at_utc','old_files_count','old_rounds_all_unchanged','all_frozen_input_bytes_unchanged','tracked_changes_outside_R003']}))
raise SystemExit(0 if out['old_rounds_all_unchanged'] and out['all_frozen_input_bytes_unchanged'] and not outside else 1)
