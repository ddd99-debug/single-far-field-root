#!/usr/bin/env python3
"""Synchronous, complete new-stage replay. Does not run old solvers or write GitHub."""
from pathlib import Path
import argparse,subprocess,sys,os
ap=argparse.ArgumentParser();ap.add_argument('--inputs',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);a=ap.parse_args()
if a.out.exists():raise SystemExit('Use a new output directory for a complete replay.')
a.out.mkdir(parents=True);(a.out/'logs').mkdir()
e=os.environ.copy();e['GOAL20_INPUT_PATHS']=str(a.inputs.resolve());e['GOAL20_RUN_DIR']=str(a.out.resolve())
order=['refine_material.py','outer_arrays.py','rotated_energy_moments.py','endpoint_root.py','certify_endpoint.py','balanced_joint_action.py','certify_acceptance.py','verify_new_identities.py']
for name in order:
 with (a.out/'logs'/(name+'.stdout')).open('w') as f:
  subprocess.run([sys.executable,str(Path(__file__).with_name(name)),'--out',str(a.out)],env=e,stdout=f,stderr=subprocess.STDOUT,check=True)
 print('COMPLETED',name,flush=True)
