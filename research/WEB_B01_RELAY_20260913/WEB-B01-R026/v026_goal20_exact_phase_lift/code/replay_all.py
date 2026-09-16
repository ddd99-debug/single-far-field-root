#!/usr/bin/env python3
"""Run new round-13 verifiers in a fresh directory; never invokes old solver mains."""
from pathlib import Path
import argparse,subprocess,sys

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);a=ap.parse_args()
    a.out.mkdir(exist_ok=False,parents=True);code=Path(__file__).resolve().parent
    jobs=[('lift',[str(code/'certify_phase_lift.py'),'--out',str(a.out/'lift')]),
          ('structured',[str(code/'certify_structured_transfer.py'),'--lift',str(a.out/'lift'),'--out',str(a.out/'structured')]),
          ('algebra',[str(code/'verify_identities.py'),'--out',str(a.out/'algebra')])]
    for label,args in jobs:
        with (a.out/(label+'.stdout')).open('w') as f:
            subprocess.run([sys.executable,*args],stdout=f,stderr=subprocess.STDOUT,check=True)
        print(label+': complete')
    print('New coordinate certificates complete; no physical F=0 claimed.')
if __name__=='__main__':main()
