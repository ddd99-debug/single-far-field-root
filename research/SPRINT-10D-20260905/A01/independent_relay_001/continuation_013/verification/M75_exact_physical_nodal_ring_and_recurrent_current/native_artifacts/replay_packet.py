"""Extract only supplied accompanying attachments; execute unchanged source copies.

Never splits the mathematical proof into deductions. The verifier reads those
in prose order. All paths are under this audit run, no historical files read.
"""
from pathlib import Path
import hashlib,json,re,subprocess,sys,time
ROOT=Path(__file__).resolve().parent
raw=(ROOT/'prompt.md').read_bytes()
with (ROOT/'INPUT_PROMPT.md').open('xb') as f:f.write(raw)
text=raw.decode('utf-8-sig')
sup=ROOT/'supplied';sup.mkdir()
work=ROOT/'replay';work.mkdir()
base=work/'results'/'relay001'/'continuation_013';base.mkdir(parents=True)
phase=base/'phase_countertest';phase.mkdir()
attachments={}
for match in re.finditer(r'^# Complete accompanying file: ([^\r\n]+)\r?\n\r?\n```[^\r\n]*\r?\n(.*?)\r?\n```',text,re.M|re.S):
    name=match[1].strip(); content=match[2]+'\n'
    assert Path(name).name==name
    with (sup/name).open('x',encoding='utf-8',newline='\n') as f:f.write(content)
    attachments[name]={'sha256':hashlib.sha256(content.encode()).hexdigest(),'bytes':len(content.encode())}
expected={'PUBLIC_SOURCES.md','interval_core_v1.py','certify_vortex_v1.py','complete_certificate_v2.py','multipoles_v1.json','vortex_certificate_v1.json','complete_certificate_v2.json','SPHERE_EXTENSION_BOUNDS.md','sphere_extension_bounds.py','sphere_extension_bounds.json'}
assert set(attachments)==expected,(set(attachments),expected)
for name in ('interval_core_v1.py','certify_vortex_v1.py','complete_certificate_v2.py','multipoles_v1.json'):
    (base/name).write_bytes((sup/name).read_bytes())
(phase/'sphere_extension_bounds.py').write_bytes((sup/'sphere_extension_bounds.py').read_bytes())
(ROOT/'ATTACHMENT_BINDINGS.json').write_text(json.dumps(attachments,indent=2)+'\n')
records=[]
for script in (phase/'sphere_extension_bounds.py',base/'certify_vortex_v1.py',base/'complete_certificate_v2.py'):
    start=time.time()
    with (ROOT/(script.name+'.stdout.log')).open('xb') as out, (ROOT/(script.name+'.stderr.log')).open('xb') as err:
        p=subprocess.run([sys.executable,str(script)],cwd=work,stdout=out,stderr=err)
    rec={'script':str(script.relative_to(ROOT)),'returncode':p.returncode,'seconds':time.time()-start}
    records.append(rec); print(json.dumps(rec),flush=True)
    if p.returncode:break
(ROOT/'REPLAY_EXECUTION.json').write_text(json.dumps({'interpreter':sys.executable,'version':sys.version,'steps':records},indent=2)+'\n')
comparisons=[]
for name,place in [('sphere_extension_bounds.json',phase),('vortex_certificate_v1.json',base),('complete_certificate_v2.json',base)]:
    same=json.loads((sup/name).read_text())==json.loads((place/name).read_text()) if (place/name).exists() else False
    comparisons.append({'file':name,'exact_json_equal_to_supplied':same})
(ROOT/'REPLAY_COMPARISONS.json').write_text(json.dumps(comparisons,indent=2)+'\n')
print(json.dumps(comparisons),flush=True)
