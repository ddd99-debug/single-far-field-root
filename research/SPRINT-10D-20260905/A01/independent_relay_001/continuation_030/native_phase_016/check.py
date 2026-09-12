from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
root=p.parents[3]
def sha(x): return hashlib.sha256(x.read_bytes()).hexdigest()
frozen=json.loads(p.joinpath('FROZEN.json').read_text(encoding='utf-8'))
changed=[x['path'] for x in frozen if sha(root.joinpath(x['path']))!=x['sha256']]
req=json.loads(p.joinpath('req1.json').read_text(encoding='utf-8'))
bind=json.loads(p.joinpath('BIND.json').read_text(encoding='utf-8'))
proof=p.joinpath('P.md').read_text(encoding='utf-8')
n=root.joinpath('results/c018_original/C018_NATIVE_LEAD_001/phase_009/N.md').read_text(encoding='utf-8')
b=n[n.index('## Lemma 1:'):n.index('## Lemma 2:')]
out={'frozen_checked':len(frozen),'frozen_changed':changed,
     'statement_exact':req['statement']==p.joinpath('S.md').read_text(encoding='utf-8'),
     'proof_exact':req['proof']==proof,
     'all_binding_hashes_unchanged':all(sha(p.joinpath(f))==h for f,h in bind.items()),
     'boundary_dependency_exact':p.joinpath('B.md').read_text(encoding='utf-8')==b,
     'boundary_dependency_fully_in_proof':b in proof,
     'role':'mechanical byte/dependency check only; not a mathematical verdict'}
p.joinpath('CHECK.json').write_bytes((json.dumps(out,indent=2)+'\n').encode('utf-8'))
print(json.dumps(out))
assert not changed and all(out[k] for k in ['statement_exact','proof_exact','all_binding_hashes_unchanged','boundary_dependency_exact','boundary_dependency_fully_in_proof'])
