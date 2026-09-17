#!/usr/bin/env python3
"""Finite foreground replay of round12 only. No network, watcher, publisher or old solver."""
from pathlib import Path
import argparse,subprocess,json,sys,hashlib

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
 if args.out.exists() and any(args.out.iterdir()):raise ValueError('choose an empty output directory')
 args.out.mkdir(parents=True,exist_ok=True);logs=args.out/'logs';logs.mkdir();code=Path(__file__).resolve().parent;entries=[]
 def run(name,script,extra):
  cmd=[sys.executable,str(code/script),'--web-root',str(args.web_root)] if script!='verify_identities.py' else [sys.executable,str(code/script)]
  cmd+=extra
  with (logs/(name+'.stdout')).open('w') as so,(logs/(name+'.stderr')).open('w') as se:
   r=subprocess.run(cmd,stdout=so,stderr=se,check=False)
  rec={'stage':name,'command':cmd,'returncode':r.returncode,'code_sha256':hashlib.sha256((code/script).read_bytes()).hexdigest()};entries.append(rec)
  (logs/(name+'.exit.json')).write_text(json.dumps(rec,indent=2)+'\n')
  if r.returncode:raise RuntimeError('stage failed: '+name)
  print('COMPLETED',name,flush=True)
 ranges=[(0,16),(16,112)]+[(n,128) for n in range(128,1024,128)]
 for start,count in ranges:
  name=f'nodes_{start:04d}_{start+count-1:04d}'
  run(name,'certify_table_nodes.py',['--out',str(args.out/name),'--start',str(start),'--count',str(count)])
 for start,count in [(n,64) for n in range(0,512,64)]+[(512,4)]:
  name=f'fourier_{start:03d}_{start+count-1:03d}'
  run(name,'certify_table_fourier.py',['--nodes-root',str(args.out),'--out',str(args.out/name),'--start',str(start),'--count',str(count)])
 run('acceptance','assemble_table_acceptance.py',['--nodes-root',str(args.out),'--fourier-root',str(args.out),'--out',str(args.out/'acceptance')])
 run('identities','verify_identities.py',['--out',str(args.out/'identities')])
 (args.out/'EXECUTION.json').write_text(json.dumps({'scope':'round12 finite arithmetic replay only','stages':entries,'background_root_solver_run':False,'local_RH_action':'NONE','GitHub_write':'NONE'},indent=2)+'\n')
if __name__=='__main__':main()
