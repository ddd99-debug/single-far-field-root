"""Assemble full scoped proof with exact original statement last in blueprint.
Run once before freeze. Refuses to overwrite any assembled artifact.
"""
from pathlib import Path
from hashlib import sha256
import json
root=Path.cwd().resolve(); out=Path(__file__).resolve().parent
refs=root/'data/relay001/continuation_013_central_range.refs'
targets=[out/n for n in ['PROOF.md','blueprint.md','ASSEMBLY.json']]
for p in targets:
    if p.exists(): raise FileExistsError(p)
records=[]
def read(p):
    p=p.resolve()
    if not p.is_relative_to(root): raise ValueError('Read outside workspace')
    b=p.read_bytes()
    records.append({'path':p.relative_to(root).as_posix(),'bytes':len(b),'sha256':sha256(b).hexdigest()})
    return b.decode('utf-8-sig').replace('\r\n','\n')
parts=['''# Complete physical tangent-space and second-order range proof

problem_id=relay001/continuation_013_central_range; RH_MODE=RETHLAS_ONLY.
Requested gpt-6-astra / ultra; effective backend UNVERIFIED.
Read the entire current STATEMENT.md together with this complete proof.
No native verifier was invoked and no pending M78 verdict is a premise.
Original alternatives A/B remain open. This is a scoped author candidate.

All used retained mathematical support is reproduced in full with normalized
line endings. Historical support-stage open-arrow descriptions are superseded
by the final current combined theorem and original-goal boundary. A reference
to an older run is not an acceptance claim. The new all-p inverse certificate
below contains a strict bound for EVERY one of its 8253 finite inverse rows;
the full Arb balls are also retained separately and hash-bound.
''']
for title,p in [
    ('Support A: complete retained normalized M78 statement',refs/'m78/STATEMENT.md'),
    ('Support B: complete retained M78 proof, source and computation',refs/'m78/PROOF.md'),
    ('Support C: complete bounded-helper smooth-kernel and quadratic proof',out/'kernel_helper/PROOF.md')]:
    parts.append('\n\n---\n\n# '+title+'\n\n'+read(p))
artifacts=[
    ('certify_homogeneous_family.py','python'),
    ('COMPACT_INVERSE_CERTIFICATE.json','json'),
    ('replay_and_summarize.py','python'),
    ('REPLAY_REPORT.json','json'),
    ('FIRST_ORDER_REPLAY.json','json'),
    ('check_algebra_and_audit.py','python'),
    ('ALGEBRA_AND_AUDIT_REPLAY.json','json'),
    ('kernel_helper/check_algebra.py','python'),
    ('kernel_helper/EXACT_ALGEBRA_V2.json','json'),
    ('check_global_family.py','python'),
    ('GLOBAL_FAMILY.json','json')]
for name,lang in artifacts:
    parts.append('\n\n---\n\n# New computational support: '+name+'\n\n```'+lang+'\n'+read(out/name).rstrip()+'\n```\n')
parts.append('\n\n---\n\n# New lead derivation and final combined scoped theorem\n\n'+read(out/'CORE_PROOF.md'))
proof='\n'.join(parts).rstrip()+'\n'
current=read(root/'data/relay001/continuation_013_central_range.md')
original=current.split('# A fixed-incidence inverse obstacle problem\n',1)[1].split('\n## Independent research protocol',1)[0]
original='# A fixed-incidence inverse obstacle problem\n'+original.rstrip()+'\n'
blueprint=proof+'''\n\n---

# theorem target: exact original problem, unresolved

## statement

'''+original+'''
## proof

CHECKPOINT. No proof of alternative A and no construction for alternative B
has been obtained. The complete scoped argument above classifies all smooth
physical first-order freedom at one complex-dipole two-sphere base and proves
that its full second-order range is invariant under that freedom. The exact
global family keeps the Herglotz incident U0. Its incident is not the required
plane wave. The actual Delta_l/chi_l infinite-tail classification remains
open. Even a future second-order obstruction at this base would not prove
unrestricted uniqueness; a smooth jet would still need nonlinear persistence
and continuation to the coefficient-one plane endpoint. No verified original
blueprint or native verification success is claimed.
'''
(out/'PROOF.md').write_text(proof,encoding='utf-8',newline='\n')
(out/'blueprint.md').write_text(blueprint,encoding='utf-8',newline='\n')
# Re-read and check the entire original statement, not a prefix or summary.
bp=(out/'blueprint.md').read_text(encoding='utf-8')
got=bp.rsplit('## statement\n\n',1)[1].split('\n## proof\n',1)[0].rstrip()+'\n'
assert got==original
report={'inputs':records,'all_selected_inputs_included_complete':True,
    'line_endings_normalized_only_for_embedding':True,
    'exact_original_statement_check':True,'native_verifier_invoked':False,
    'outputs':[{'path':p.relative_to(root).as_posix(),'bytes':p.stat().st_size,
        'sha256':sha256(p.read_bytes()).hexdigest()} for p in targets[:2]]}
(out/'ASSEMBLY.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
