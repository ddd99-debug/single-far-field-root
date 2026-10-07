from pathlib import Path
import json,hashlib
B=Path(__file__).resolve().parent; P=B.parent
v=(P/'PROGRESS.json').read_bytes()
(B/'parent_PROGRESS_pointer_v1_DATE_COERCION.json').write_bytes(v)
o=json.loads(v); update=o.pop('continuation_002'); inv=json.loads((P/'FILE_INVENTORY.json').read_bytes())
# PowerShell ConvertFrom-Json auto-parsed and reserialized this ISO string in local time.
# Restore the exact historical string from the historical inventory's actual final UTC.
o['utc']=inv['utc']
old=(json.dumps(o,ensure_ascii=False,indent=2)+'\n').encode('utf-8')
entry=next(f for f in inv['files'] if f['path']=='PROGRESS.json')
assert len(old)==entry['bytes'] and hashlib.sha256(old).hexdigest()==entry['sha256']
(B/'parent_PROGRESS_before_pointer_RECONSTRUCTED_exact.json').write_bytes(old)
o['continuation_002']=update
(P/'PROGRESS.json').write_bytes((json.dumps(o,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
print('Historical PROGRESS JSON reconstructed with exact hash; only continuation pointer appended; no original value changed.')
