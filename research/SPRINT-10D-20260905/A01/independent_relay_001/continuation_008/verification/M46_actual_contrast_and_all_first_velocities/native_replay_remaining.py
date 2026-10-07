"""Replay only explicitly supplied executable blocks; no proof segmentation.
All sources and outputs are preserved in fresh directories.
"""
from pathlib import Path
import hashlib, json, re, subprocess, sys, datetime

base=Path(__file__).resolve().parent
prompt=base/'prompt.md'
raw=prompt.read_bytes()
text=raw.decode('utf-8')
names=['exact_coefficient_checks_stdlib.py','exact_localized_kernel_checks.py',
       'exact_shifted_kernel_checks.py','exact_kernel_checks.py',
       'actual_N_interval_evaluation_v3.py']
records=[]
for name in names:
    pattern=r'# Complete accompanying file: '+re.escape(name)+r'\s*\n\s*```python\s*\n(.*?)\n```'
    matches=list(re.finditer(pattern,text,re.S))
    if len(matches)!=1:
        raise RuntimeError((name,len(matches)))
    match=matches[0]
    folder=base/'replay_remaining'/Path(name).stem
    folder.mkdir(parents=True,exist_ok=False)
    source=folder/name
    source.write_text(match.group(1)+'\n',encoding='utf-8')
    rec={'source':str(source.relative_to(base)),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
         'prompt_sha256':hashlib.sha256(raw).hexdigest(),'prompt_start_line':text[:match.start(1)].count('\n')+1,
         'executable':sys.executable,'command':[sys.executable,'-X','utf8',str(source)],
         'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
    with (folder/'stdout.log').open('w',encoding='utf-8') as out,(folder/'stderr.log').open('w',encoding='utf-8') as err:
        proc=subprocess.run(rec['command'],cwd=folder,stdout=out,stderr=err)
    rec['exit_code']=proc.returncode
    rec['finished_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
    records.append(rec)
    (base/'REPLAY_REMAINING.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'source':name,'exit_code':proc.returncode}),flush=True)
