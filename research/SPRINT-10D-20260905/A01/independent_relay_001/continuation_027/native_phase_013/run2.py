from pathlib import Path
import subprocess,sys,json
p=Path(__file__).resolve().parent
r=subprocess.run([sys.executable,str(p/'cert2.py'),'128'],capture_output=True)
(p/'c2.log').write_bytes(r.stdout+b'\nSTDERR\n'+r.stderr)
(p/'run2.json').write_bytes(json.dumps({'exit_code':r.returncode,'stdout_bytes':len(r.stdout),'stderr_bytes':len(r.stderr)}).encode())
print(r.stdout.decode(),end='');print(r.stderr.decode(),end='');print('EXIT',r.returncode)
