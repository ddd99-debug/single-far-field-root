"""Finite foreground replay. No network, publisher, watcher, PDE solver, or local RH."""
from pathlib import Path
import argparse,subprocess,sys,json,time

def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);p.add_argument('--phase',choices=['all','construct','completion','reference','accept','identities'],default='all');a=p.parse_args();code=Path(__file__).resolve().parent
 if a.phase=='all' and a.out.exists() and any(a.out.iterdir()):raise FileExistsError(a.out)
 a.out.mkdir(parents=True,exist_ok=True);logdir=a.out/'logs';logdir.mkdir(exist_ok=True)
 stages=[('construct','build_completion.py',['--out',str(a.out/'construction')]),('completion','certify_completion.py',['--polynomials',str(a.out/'construction/completion_U_coefficients.dyadic.txt'),'--out',str(a.out/'completion')]),('reference','build_reference_modes.py',['--out',str(a.out/'reference_modes')]),('accept','certify_reference.py',['--completion',str(a.out/'completion'),'--reference',str(a.out/'reference_modes'),'--out',str(a.out/'acceptance')]),('identities','verify_identities.py',['--out',str(a.out/'identities')])]
 for name,script,args in stages:
  if a.phase not in ('all',name):continue
  cmd=[sys.executable,str(code/script),*args];t=time.monotonic()
  with (logdir/f'{name}.stdout').open('wb')as o,(logdir/f'{name}.stderr').open('wb')as e:r=subprocess.run(cmd,stdout=o,stderr=e)
  record={'command':cmd,'exit_code':r.returncode,'elapsed_seconds':time.monotonic()-t}
  (logdir/f'{name}.execution.json').write_text(json.dumps(record,indent=2)+'\n')
  print(name,'exit',r.returncode,flush=True)
  if r.returncode:raise SystemExit(r.returncode)
if __name__=='__main__':main()
