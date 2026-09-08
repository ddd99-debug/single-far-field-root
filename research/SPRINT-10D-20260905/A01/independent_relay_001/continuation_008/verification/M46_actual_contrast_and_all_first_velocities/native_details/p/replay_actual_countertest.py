from pathlib import Path
import hashlib, json, subprocess, sys
out=Path(__file__).resolve().parent
prompt=out.parent/'prompt.md'
source=prompt.read_text(encoding='utf-8')
name='actual_N_interval_evaluation_v3.py'
start=source.index('# Complete accompanying file: '+name)
start=source.index('```python',start)+len('```python')
start=source.index('\n',start)+1
end=source.index('\n```',start)
path=out/name
assert not path.exists()
path.write_text(source[start:end]+'\n',encoding='utf-8',newline='\n')
command=[sys.executable,'-X','utf8',str(path)]
with (out/(name+'.stdout.log')).open('wb') as stdout, (out/(name+'.stderr.log')).open('wb') as stderr:
    result=subprocess.run(command,cwd=out,stdout=stdout,stderr=stderr,check=False)
payload={'prompt_sha256':hashlib.sha256(prompt.read_bytes()).hexdigest(),'source_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'command':command,'exit_code':result.returncode,'scope':'Replay of actual finite coefficient enclosures with supplied full analytic tail, not evidence for N asymptotics.'}
(out/'replay_countertest_manifest.json').write_text(json.dumps(payload,indent=2)+'\n',encoding='utf-8')
print(json.dumps(payload,indent=2))
