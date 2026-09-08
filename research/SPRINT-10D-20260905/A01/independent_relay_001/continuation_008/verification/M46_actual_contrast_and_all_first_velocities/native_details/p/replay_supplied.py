"""Extract two supplied fenced executable artifacts verbatim and replay them.

This script does not split or analyze the proof text. The verifier reads the
mathematical text in its authored section order; these are named code artifacts.
"""
from pathlib import Path
import hashlib, json, subprocess, sys

out=Path(__file__).resolve().parent
prompt=out.parent/'prompt.md'
source=prompt.read_text(encoding='utf-8')
records=[]
for name in ('certify_complex_dipole.py','exact_angular_checks.py'):
    marker='# Complete accompanying file: '+name
    start=source.index(marker)
    start=source.index('```python', start)+len('```python')
    start=source.index('\n',start)+1
    end=source.index('\n```',start)
    code=source[start:end]+'\n'
    dest=out/name
    if dest.exists():
        raise RuntimeError('Preserve existing source: '+str(dest))
    dest.write_text(code,encoding='utf-8',newline='\n')
    command=[sys.executable,'-X','utf8',str(dest)]
    with (out/(name+'.stdout.log')).open('wb') as stdout, (out/(name+'.stderr.log')).open('wb') as stderr:
        result=subprocess.run(command,cwd=out,stdout=stdout,stderr=stderr,check=False)
    records.append({'artifact':name,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'command':command,'exit_code':result.returncode})
(out/'replay_manifest.json').write_text(json.dumps({'prompt_sha256':hashlib.sha256(prompt.read_bytes()).hexdigest(),'replays':records},indent=2)+'\n',encoding='utf-8')
print(json.dumps(records,indent=2))
