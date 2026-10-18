"""Read the installed native environment without changing shared checkouts."""
import concurrent.futures,json,subprocess
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent
def run(args,cwd=None):
    try:
        p=subprocess.run(args,cwd=cwd,capture_output=True,timeout=60)
        return {'argv':args,'cwd':str(cwd) if cwd else None,'returncode':p.returncode,'stdout':p.stdout.decode('utf-8',errors='replace'),'stderr':p.stderr.decode('utf-8',errors='replace')}
    except subprocess.TimeoutExpired as e:
        return {'argv':args,'cwd':str(cwd) if cwd else None,'timeout_seconds':60,'stdout':(e.stdout or b'').decode('utf-8',errors='replace'),'stderr':(e.stderr or b'').decode('utf-8',errors='replace')}
def component(root):
    result={}
    for key,args in [('remote',['remote','-v']),('branch',['branch','--show-current']),('head',['rev-parse','HEAD']),('status',['status','--porcelain=v1']),('upstream_HEAD',['ls-remote','origin','HEAD'])]:
        result[key]=run(['git','-C',root,*args])
    return result
components={}
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
    work={pool.submit(component,root):name for name,root in [('Rethlas',r'C:\Users\dell\src\Rethlas'),('Horizon',r'C:\Users\dell\src\Archon-Horizon')]}
    for f in concurrent.futures.as_completed(work):components[work[f]]=f.result()
extra={
 'mathlib':run(['git','-C',r'G:\AI4Math\horizon-conjecture-lab\.lake\packages\mathlib','rev-parse','HEAD']),
 'Lean':run([r'C:\Users\dell\.elan\bin\lean.exe','--version'],r'G:\AI4Math\horizon-conjecture-lab'),
 'Lake':run([r'C:\Users\dell\.elan\bin\lake.exe','--version'],r'G:\AI4Math\horizon-conjecture-lab')}
receipt={'observed_at_utc':datetime.now(timezone.utc).isoformat(),'components':components,'toolchain':extra,'mutations':[],'doctor_and_owned_verifier':'Pending actual same-main activation; no shared service is started by these read-only observations.'}
(R/'ENVIRONMENT_RECEIPTS.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
summary={name:{'local_HEAD':c['head']['stdout'].strip(),'branch':c['branch']['stdout'].strip(),'dirty_entries':len(c['status']['stdout'].splitlines()),'upstream_HEAD':c['upstream_HEAD']['stdout'].strip(),'upstream_read_returncode':c['upstream_HEAD'].get('returncode')} for name,c in components.items()}
print(json.dumps({'components':summary,'toolchain':extra},ensure_ascii=False))
