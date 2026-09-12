from pathlib import Path
import subprocess,sys,json,hashlib,datetime
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
out=[]
for name in ['check.py','jet.py','jet2.py']:
 r=subprocess.run([sys.executable,str(p/name)],capture_output=True)
 log={'script':name,'exit_code':r.returncode,'stdout':r.stdout.decode('utf-8',errors='replace'),'stderr':r.stderr.decode('utf-8',errors='replace'),'script_sha256':hashlib.sha256((p/name).read_bytes()).hexdigest()}
 (p/(name[:-3]+'.log')).write_bytes(json.dumps(log,indent=2).encode())
 out.append({'script':name,'exit_code':r.returncode,'log':name[:-3]+'.log'})
 assert r.returncode==0
(p/'runs.json').write_bytes(json.dumps({'executed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'runs':out},indent=2).encode())
print(json.dumps(out))
