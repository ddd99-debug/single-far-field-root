"""Reproduce staged arithmetic inside C015; never access historical paths.
Original embedded code/evidence is preserved separately from path-adapted copies.
This is not a native proof-verifier request.
"""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys

sys.set_int_max_str_digits(0)
root=Path.cwd().resolve()
source=root/'data/relay001/continuation_015.refs/M75_physical_recurrence_proof.md'
dest=root/'results/relay001/continuation_015/staged_m75_reproduction'
logs=root/'logs/relay001/continuation_015/m75_reproduction'
for folder in [dest/'original_sources',dest/'expected',dest/'phase_countertest',logs]:
    folder.mkdir(parents=True,exist_ok=True)
content=source.read_text(encoding='utf-8-sig')
blocks=re.findall(r'^# Complete accompanying file: ([^\n]+)\n\s*```[^\n]*\n(.*?)\n```',content,re.M|re.S)
inventory=[]
for name,body in blocks:
    name=name.strip()
    if Path(name).name!=name:
        raise ValueError(name)
    raw=body+'\n'
    if name.endswith('.py'):
        (dest/'original_sources'/name).write_text(raw,encoding='utf-8')
        changed=raw.replace("BASE='results/relay001/continuation_013/'","BASE='results/relay001/continuation_015/staged_m75_reproduction/'")
        target=(dest/'phase_countertest'/name) if name=='sphere_extension_bounds.py' else (dest/name)
        target.write_text(changed,encoding='utf-8')
    elif name.endswith('.json'):
        obj=json.loads(raw)
        (dest/'expected'/name).write_text(raw,encoding='utf-8')
        if name=='multipoles_v1.json':
            (dest/name).write_text(raw,encoding='utf-8')
            assert len(obj['coefficients'])==102 and obj['n']==50
    else:
        (dest/'original_sources'/name).write_text(raw,encoding='utf-8')
    inventory.append({'name':name,'bytes_utf8':len(raw.encode()),'sha256':hashlib.sha256(raw.encode()).hexdigest()})
report={'staged_source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'extracted':inventory,'runs':[],'comparison':{}}
for relative in ['phase_countertest/sphere_extension_bounds.py','certify_vortex_v1.py','complete_certificate_v2.py']:
    run=subprocess.run([sys.executable,str(dest/relative)],cwd=root,capture_output=True,text=True,encoding='utf-8')
    (logs/(Path(relative).stem+'.stdout.log')).write_text(run.stdout,encoding='utf-8')
    (logs/(Path(relative).stem+'.stderr.log')).write_text(run.stderr,encoding='utf-8')
    report['runs'].append({'script':relative,'exit_code':run.returncode})
    print(relative, 'exit',run.returncode,flush=True)
    if run.returncode:
        print(run.stderr,flush=True)
        break
for name in ['sphere_extension_bounds.json','vortex_certificate_v1.json','complete_certificate_v2.json']:
    path=(dest/'phase_countertest'/name) if name.startswith('sphere_extension') else dest/name
    if path.exists():
        expected=json.loads((dest/'expected'/name).read_text(encoding='utf-8'))
        actual=json.loads(path.read_text(encoding='utf-8'))
        report['comparison'][name]={'parsed_exact_match':expected==actual,'status':actual.get('status','exact-rational-bounds')}
(logs/'REPRODUCTION.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report['comparison']),flush=True)
