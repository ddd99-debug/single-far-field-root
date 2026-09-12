"""Deterministic source/request identity and script syntax checks, not proof verification."""
from pathlib import Path
import ast,hashlib,json
p=Path('\\\\?\\'+str(Path(__file__).resolve().parent))
scripts=[]
for f in sorted(p.glob('*.py')):
    ast.parse(f.read_text(encoding='utf-8'),filename=f.name)
    scripts.append(f.name)
proofs=[]
for n in (1,2,3,4):
    req=json.loads((p/f'req{n}.json').read_text(encoding='utf-8'))
    assert req['proof']==(p/f'proof{n}.md').read_text(encoding='utf-8')
    proofs.append(dict(request=f'req{n}.json',proof=f'proof{n}.md',characters=len(req['proof']),sha256=hashlib.sha256(req['proof'].encode()).hexdigest()))
for n,names in [(2,['P2.md','P3.md']),(3,['P2.md','P3.md','P4.md','FLAT.md']),(4,['P2.md','P3.md','P4.md','FLAT.md','LOG.md'])]:
    text='\n\n'.join((p/name).read_text(encoding='utf-8') for name in names)
    assert text==(p/f'proof{n}.md').read_text(encoding='utf-8')
out=dict(scope='Script syntax and exact text identity only; no mathematical proof verdict.',scripts_parsed=scripts,proof_requests=proofs,all_checks_passed=True)
(p/'AUDIT.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))
