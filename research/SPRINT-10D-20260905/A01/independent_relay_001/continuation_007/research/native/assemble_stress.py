from pathlib import Path
import hashlib, json
root=Path.cwd().resolve()
lane=root/'results/relay001/main/continuation_007'
dest=lane/'stress_identity_v1'
out=dest/'blueprint.md'
if out.exists(): raise RuntimeError('Refusing overwrite')
sources=[lane/'scale_identity_v1/blueprint.md',lane/'stress_helper/PHYSICAL_STRESS_IDENTITIES_v1.md']
header=b'# Complete carrying proofs for the full plane-moment theorem\n\nThe following two complete derivations are included as mathematical text, not by reference to their verdicts. The separately scoped final theorem is at the end. The auxiliary incidence diagnostic is deliberately not a proof premise.\n\n'
data=header
records=[]
for p in sources:
    block=p.read_bytes()
    data+=b'\n\n<!-- BEGIN COMPLETE SOURCE: '+p.relative_to(root).as_posix().encode()+b' -->\n\n'+block+b'\n\n<!-- END COMPLETE SOURCE -->\n\n'
    records.append({'path':p.relative_to(root).as_posix(),'bytes':len(block),'sha256':hashlib.sha256(block).hexdigest()})
statement=(dest/'statement.md').read_text(encoding='utf-8')
supplement=(dest/'SUPPLEMENT.md').read_text(encoding='utf-8').replace('STATEMENT_INSERT',statement)
data+=supplement.encode('utf-8')
out.write_bytes(data)
checks=[{**r,'byte_embedding_found':(root/r['path']).read_bytes() in data} for r in records]
assert all(r['byte_embedding_found'] for r in checks)
audit={'sources':checks,'proof_bytes':len(data),'proof_sha256':hashlib.sha256(data).hexdigest(),'auxiliary_countertest_is_premise':False}
(dest/'ASSEMBLY_AUDIT.json').write_text(json.dumps(audit,indent=2)+'\n',encoding='utf-8')
print(json.dumps(audit))
