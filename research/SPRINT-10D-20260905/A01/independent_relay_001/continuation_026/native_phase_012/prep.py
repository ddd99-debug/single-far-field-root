from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
old=p.parent/'phase_011'
inventory={}
for n in ['P2.md','S2.md','Z.md','core.py','angle.py','core.json','angle.json','req2.json','resp2.json']:
 b=(old/n).read_bytes();inventory[n]={'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
for n in ['core.py','angle.py']: (p/n).write_bytes((old/n).read_bytes())
(p/'OLD.json').write_bytes(json.dumps(inventory,indent=2).encode())
print('carrying files located; arithmetic copied without changing old sources')
