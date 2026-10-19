from pathlib import Path
import subprocess,json,datetime
R=Path(__file__).resolve().parent
commands={
 'native_horizon_doctor':['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',r'C:\Users\dell\src\dongbin-ai4math-workflow\scripts\run_horizon_conjecture_lab.ps1','-Action','doctor'],
 'horizon_version':['wsl','-d','Ubuntu-24.04','--','/home/ddd/src/Archon-Horizon/.venv/bin/horizon','--version'],
 'lean_version':['wsl','-d','Ubuntu-24.04','--cd','/mnt/g/AI4Math/horizon-conjecture-lab','--','/home/ddd/.elan/bin/lean','--version'],
 'mathlib_revision':['git','-C',r'G:\AI4Math\horizon-conjecture-lab\.lake\packages\mathlib','rev-parse','HEAD']}
out={'observed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'mode':'R012 read-only native health/version check; no inherited health result','services_changed':False,'models_launched':False,'commands':{}}
for name,args in commands.items():
    try:
        p=subprocess.run(args,capture_output=True,timeout=35)
        out['commands'][name]={'argv':args,'exit_code':p.returncode,'stdout':p.stdout.decode('utf-8',errors='replace'),'stderr':p.stderr.decode('utf-8',errors='replace')}
    except Exception as e:out['commands'][name]={'argv':args,'error':repr(e)}
p=R/'HEALTH_COMPLETION_001.json'
with p.open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps(out,ensure_ascii=True))
