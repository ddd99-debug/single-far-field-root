"""Finite foreground replay of exact arrays and the represented physical component.
No network, publication, old research main, service or local RH operation.
"""
from pathlib import Path
import argparse,subprocess,json,sys,hashlib

def main():
 p=argparse.ArgumentParser();p.add_argument('--web-root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--phase',choices=['all','prepare','inverse','response','finish'],default='all');a=p.parse_args()
 v=Path(__file__).resolve().parents[1];a.out.mkdir(parents=True,exist_ok=True);logpath=a.out/'foreground_execution.json'
 logs=json.loads(logpath.read_text())if logpath.exists()else []
 def run(name,script,args):
  dest=a.out/name
  command=[sys.executable,str(v/'code'/script),*args,'--out',str(dest)]
  r=subprocess.run(command,capture_output=True)
  (a.out/f'{name}.stdout.txt').write_bytes(r.stdout);(a.out/f'{name}.stderr.txt').write_bytes(r.stderr)
  logs.append({'stage':name,'command':command,'exit_code':r.returncode,'stdout_sha256':hashlib.sha256(r.stdout).hexdigest(),'stderr_sha256':hashlib.sha256(r.stderr).hexdigest()})
  logpath.write_text(json.dumps(logs,indent=2)+'\n');print(r.stdout.decode(),end='',flush=True)
  if r.returncode:print(r.stderr.decode(),file=sys.stderr);raise SystemExit(r.returncode)
 if a.phase in ('all','prepare'):
  run('blocks','build_saved_blocks.py',['--web-root',str(a.web_root)])
  run('phase_rows','verify_array_stage.py',['--blocks',str(a.out/'blocks'),'--kind','phase_rows'])
 if a.phase in ('all','inverse'):
  for i in range(0,512,64):run(f'inverse_{i:03d}_{i+63:03d}','verify_array_stage.py',['--blocks',str(a.out/'blocks'),'--kind','inverse','--start',str(i),'--count','64'])
 if a.phase in ('all','response'):
  for i in range(0,259,64):
   n=min(64,259-i);run(f'response_{i:03d}_{i+n-1:03d}','verify_array_stage.py',['--blocks',str(a.out/'blocks'),'--kind','response','--start',str(i),'--count',str(n)])
 if a.phase in ('all','finish'):
  run('acceptance','certify_phase_lift.py',['--run',str(a.out)])
  run('full_remainder','check_remainder_majorant.py',['--run',str(a.out)])
  run('identities','verify_identities.py',[])
if __name__=='__main__':main()
