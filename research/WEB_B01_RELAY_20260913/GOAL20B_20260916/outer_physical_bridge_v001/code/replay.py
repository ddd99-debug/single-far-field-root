"""Finite foreground replay. No publication, network, installations or RH."""
import argparse,json,subprocess,sys,hashlib
from pathlib import Path

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 if a.out.exists()and any(a.out.iterdir()):raise FileExistsError('use a new output directory')
 a.out.mkdir(parents=True,exist_ok=True);code=Path(__file__).resolve().parent;records=[]
 for label,script in [('acceptance','certify_outer_bridge.py'),('identities','verify_identities.py')]:
  cmd=[sys.executable,str(code/script),'--out',str(a.out/label)]
  r=subprocess.run(cmd,capture_output=True,text=True)
  (a.out/(label+'.stdout')).write_text(r.stdout);(a.out/(label+'.stderr')).write_text(r.stderr)
  records.append({'stage':label,'command':cmd,'exit_code':r.returncode,'code_sha256':hashlib.sha256((code/script).read_bytes()).hexdigest()})
  (a.out/'execution.json').write_text(json.dumps(records,indent=2)+'\n')
  if r.returncode:raise SystemExit(r.returncode)
  print(r.stdout,end='')
if __name__=='__main__':main()
