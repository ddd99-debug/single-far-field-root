#!/usr/bin/env python3
"""Finite foreground replay. No publication, network, watcher or old research main."""
import argparse,json,subprocess,sys
from pathlib import Path

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--web-root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 if a.out.exists() and any(a.out.iterdir()):raise FileExistsError('Refusing nonempty replay root')
 a.out.mkdir(parents=True,exist_ok=True);code=Path(__file__).resolve().parent;records=[]
 commands=[('acceptance',[sys.executable,str(code/'certify_high_amplitude.py'),'--web-root',str(a.web_root.resolve()),'--out',str(a.out.resolve()/'acceptance')]),
           ('identities',[sys.executable,str(code/'verify_identities.py'),'--out',str(a.out.resolve()/'identities')])]
 for name,command in commands:
  with (a.out/f'{name}.stdout').open('wb') as so,(a.out/f'{name}.stderr').open('wb') as se:
   r=subprocess.run(command,stdout=so,stderr=se,check=False)
  records.append({'stage':name,'command':command,'exit_code':r.returncode})
  (a.out/'execution.json').write_text(json.dumps(records,indent=2)+'\n')
  if r.returncode:raise SystemExit(r.returncode)
 print('Completed two finite stages; no physical zero or publication is asserted.')
if __name__=='__main__':main()
