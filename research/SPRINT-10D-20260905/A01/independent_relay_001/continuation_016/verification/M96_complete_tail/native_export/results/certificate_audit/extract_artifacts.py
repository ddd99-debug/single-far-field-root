"""Extract only supplied executable/raw JSON fences from this run's prompt."""
from pathlib import Path
import hashlib
import json

base=Path(__file__).resolve().parent
prompt=base.parent/'prompt.md'
raw=prompt.read_bytes()
out=base/'verifier_root'
srcdir=out/'results/relay001/continuation_016_tail_attack'
logdir=out/'logs/relay001/continuation_016_tail_attack'
srcdir.mkdir(parents=True,exist_ok=True)
logdir.mkdir(parents=True,exist_ok=True)
def extract(name,lang):
    section=raw.split(('# Complete accompanying file: '+name).encode(),1)[1]
    body=section.split(('```'+lang).encode(),1)[1]
    if body.startswith(b'\r\n'): body=body[2:]
    elif body.startswith(b'\n'): body=body[1:]
    return body.split(b'```',1)[0]
source=extract('certify_blocks.py','python')
cert=extract('block_02_certificate.json','text')
(base/'supplied_source_fence.bin').write_bytes(source)
(base/'supplied_certificate.json').write_bytes(cert)
expected='6b87f6a3826d6c89ca4783126378da1800156d758f099dda9c1921a654f0cf94'
variants=[]
for label,b in [('raw_fence',source),('lf',source.replace(b'\r\n',b'\n')),('crlf',source.replace(b'\r\n',b'\n').replace(b'\n',b'\r\n'))]:
    for remove in range(4):
        v=b
        for _ in range(remove):
            if v.endswith(b'\r\n'): v=v[:-2]
            elif v.endswith(b'\n'): v=v[:-1]
        digest=hashlib.sha256(v).hexdigest()
        variants.append({'newline_form':label,'removed_terminal_newlines':remove,'bytes':len(v),'sha256':digest})
        if digest==expected:
            (srcdir/'certify_blocks.py').write_bytes(v)
            selected=variants[-1]
matched='selected' in locals()
if not matched:
    (srcdir/'certify_blocks.py').write_bytes(source)
    selected=variants[0]
report={'prompt_sha256':hashlib.sha256(raw).hexdigest(),'selected_source':selected,'certificate_sha256':hashlib.sha256(cert).hexdigest(),'variants_checked':variants,'extraction_scope':'Only exact executable and raw certificate fences; no proof splitting or mathematical interpretation by code.'}
report['matches_supplied_source_hash']=matched
(base/'extraction.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
