"""Read-only native health observations in the configured Horizon cwd."""
import hashlib,json,subprocess
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent
cwd='/mnt/g/AI4Math/horizon-conjecture-lab'
path='/home/ddd/.local/bin:/home/ddd/.npm-global/bin:/home/ddd/.elan/bin:/home/ddd/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin'
commands=[
 ('horizon_version',['/home/ddd/.local/bin/horizon','--version']),
 ('horizon_permissions',['/home/ddd/.local/bin/horizon','permissions','--json']),
 ('native_child_resolver',['/home/ddd/src/Archon-Horizon/.venv/bin/python','-I','scripts/validate_horizon_child_codex.py']),
 ('codex_version',['/home/ddd/.npm-global/bin/codex','--version']),
 ('lean_version',['/home/ddd/.elan/bin/lean','--version']),
 ('lake_version',['/home/ddd/.elan/bin/lake','--version']),
 ('native_config',['/home/ddd/src/Archon-Horizon/.venv/bin/python','scripts/validate_horizon_config.py','--require-codex-config']),
 ('native_handoff',['python3','scripts/validate_handoff.py']),
 ('horizon_wsl_HEAD',['git','-C','/home/ddd/src/Archon-Horizon','rev-parse','HEAD'])]
def now():return datetime.now(timezone.utc).isoformat()
request={'saved_before_calls_at_utc':now(),'cwd':cwd,'environment_override':{'PATH':path},'commands':commands,'reason':'Scoped native doctor returned exit 0 but captured only first three wrapper checks. Record remaining native read-only checks explicitly; do not infer their outputs.','shared_service_or_project_mutations':[],'model_or_formalization_launches':[]}
(R/'HORIZON_EXPLICIT_CHECK_REQUEST.json').write_text(json.dumps(request,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
rows=[]
for name,args in commands:
    argv=['wsl','-d','Ubuntu-24.04','--cd',cwd,'--','env','PATH='+path,*args]
    p=subprocess.run(argv,capture_output=True,timeout=60)
    rows.append({'name':name,'argv':argv,'observed_at_utc':now(),'returncode':p.returncode,'stdout':p.stdout.decode('utf-8',errors='replace'),'stderr':p.stderr.decode('utf-8',errors='replace')})
(R/'HORIZON_EXPLICIT_CHECK_RECEIPTS.json').write_text(json.dumps({'results':rows,'all_exit_zero':all(x['returncode']==0 for x in rows)},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'results':[{'name':x['name'],'exit_code':x['returncode'],'stdout':x['stdout'] if x['name'] in {'lean_version','lake_version','codex_version','horizon_wsl_HEAD'} else 'preserved'} for x in rows],'all_exit_zero':all(x['returncode']==0 for x in rows)}))
