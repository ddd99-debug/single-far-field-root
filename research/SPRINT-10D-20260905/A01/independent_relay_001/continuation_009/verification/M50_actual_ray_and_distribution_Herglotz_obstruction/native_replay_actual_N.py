"""Replay the supplied actual N certificate from its located author path."""
from pathlib import Path
import hashlib, json, subprocess, sys, datetime
run=Path(__file__).resolve().parent
source=run.parents[3]/'continuation_007/actual_defect_attack/actual_N_interval_evaluation_v3.py'
folder=run/'replays'/'actual_N'
folder.mkdir(parents=True,exist_ok=False)
copy=folder/source.name
copy.write_bytes(source.read_bytes())
command=[sys.executable,'-X','utf8',str(copy)]
start=datetime.datetime.now(datetime.timezone.utc)
with (folder/'stdout.log').open('wb') as stdout,(folder/'stderr.log').open('wb') as stderr:
    result=subprocess.run(command,cwd=folder,stdout=stdout,stderr=stderr,check=False)
record={'label':'actual_N','source':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'command':command,'exit_code':result.returncode,'elapsed_seconds':(datetime.datetime.now(datetime.timezone.utc)-start).total_seconds(),'path_correction':'Initial replay lookup used actual_defect_countertest; the supplied author script is in actual_defect_attack. Earlier lookup record preserved.'}
(run/'replay_actual_N_manifest.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record),flush=True)
