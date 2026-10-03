from pathlib import Path
import json, hashlib, difflib
base=Path(__file__).resolve().parent.parent
rev=base/'revisions'
current=(base/'PROOF.md').read_text(encoding='utf-8')
args=json.loads((rev/'reverse_v002.json').read_text(encoding='utf-8'))
start=current.index('The outgoing condition selects h_l.')
end=current.index('\n\nThe resulting spherical-operator conclusions')
original=current[:start]+args['oldFirst']+current[end:]
assert original.count(args['newSecond'])==1
assert original.count(args['newGap'])==1
original=original.replace(args['newSecond'],args['oldSecond']).replace(args['newGap'],args['oldGap'])
items={'PROOF_v001_reconstructed.md':original,'PROOF_v002_full_modes.md':current}
for name,value in items.items():
    target=rev/name
    if target.exists(): raise RuntimeError('Refusing to overwrite prior revision '+name)
    target.write_bytes(value.encode('utf-8'))
diff=''.join(difflib.unified_diff(original.splitlines(True),current.splitlines(True),fromfile='PROOF_v001',tofile='PROOF_v002'))
(rev/'v001_to_v002.diff').write_bytes(diff.encode('utf-8'))
receipt={'v001_preservation':'Reconstructed by exact reverse of the two recorded textual changes, after v002 edit; not a contemporaneous backup','files':{name:{'bytes':len(value.encode('utf-8')),'sha256':hashlib.sha256(value.encode('utf-8')).hexdigest()} for name,value in items.items()},'current_equals_v002':(base/'PROOF.md').read_bytes()==(rev/'PROOF_v002_full_modes.md').read_bytes(),'acceptance_inheritance':False}
(rev/'REVISION_RECEIPT.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
print(json.dumps(receipt,indent=2))
