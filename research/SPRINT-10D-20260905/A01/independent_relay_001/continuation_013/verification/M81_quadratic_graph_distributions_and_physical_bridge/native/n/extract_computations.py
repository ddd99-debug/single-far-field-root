"""Extract supplied accompanying code/certificates; does not split proof reasoning."""
from pathlib import Path
import hashlib,json,re
root=Path(__file__).resolve().parent
raw=(root/'prompt.md').read_text(encoding='utf-8')
out=root/'computations'
out.mkdir(exist_ok=True)
names=['check_graph_mechanisms.py','check_graph_mechanisms_v1.py',
       'check_paraboloid_integrals.py','GRAPH_CHECKS.json','PARABOLOID_INTEGRALS.json',
       'graph_checks.stderr.txt','graph_checks.stdout.txt','graph_checks_v2.stderr.txt',
       'graph_checks_v2.stdout.txt','paraboloid_integrals.stdout.txt','paraboloid_integrals.stderr.txt',
       'capture_check.py','OBSERVATION.json']
records=[]
for name in names:
    pat=r'^# Complete accompanying file: '+re.escape(name)+r'\s*\n+```[^\n]*\n(.*?)^```\s*$'
    matches=list(re.finditer(pat,raw,re.M|re.S))
    if len(matches)!=1: raise ValueError((name,len(matches)))
    text=matches[0].group(1)
    target=out/name
    if name.endswith('.json'): target=out/('SUPPLIED_'+name)
    with target.open('x',encoding='utf-8',newline='\n') as f:f.write(text)
    records.append({'supplied_name':name,'saved_name':target.name,'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'bytes':target.stat().st_size})
with (out/'EXTRACTION.json').open('x',encoding='utf-8') as f:json.dump(records,f,indent=2)
print(json.dumps(records,indent=2))
