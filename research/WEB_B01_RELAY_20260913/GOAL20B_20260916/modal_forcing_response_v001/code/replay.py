#!/usr/bin/env python3
"""Finite foreground replay, no network, publishing, watchers, or old solvers."""
import argparse,hashlib,json,subprocess,sys
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
if a.out.exists() and any(a.out.iterdir()):raise FileExistsError(a.out)
a.out.mkdir(parents=True,exist_ok=True);here=Path(__file__).resolve().parent;records=[]
for name,sub in [('certify_modal_response.py','acceptance'),('verify_identities.py','identities')]:
    cmd=[sys.executable,str(here/name),'--out',str(a.out/sub)]
    proc=subprocess.run(cmd,capture_output=True,text=True)
    (a.out/(sub+'.stdout.txt')).write_text(proc.stdout);(a.out/(sub+'.stderr.txt')).write_text(proc.stderr)
    rec={'script':name,'script_sha256':hashlib.sha256((here/name).read_bytes()).hexdigest(),'command':cmd,'exit_code':proc.returncode}
    records.append(rec);(a.out/'execution.json').write_text(json.dumps(records,indent=2)+'\n')
    print(proc.stdout,end='');print(proc.stderr,end='',file=sys.stderr)
    if proc.returncode:raise SystemExit(proc.returncode)
