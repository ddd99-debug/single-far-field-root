"""Assemble only this lane's static proof packet; no mathematical verification."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import hashlib

lane=Path(__file__).resolve().parent
root=lane.parents[2]
pid='relay001/continuation_016_actual_source'
refs=root/'data'/f'{pid}.refs'
logs=root/'logs'/pid
evidence=lane/'evidence'

def safe(p):
    p=p.resolve()
    if not p.is_relative_to(root): raise ValueError(p)
    return p

def preserve_copy(src,dest):
    data=safe(src).read_bytes(); dest=safe(dest)
    if dest.exists() and dest.read_bytes()!=data: raise FileExistsError(dest)
    if not dest.exists(): dest.write_bytes(data)

statement=(root/'data'/f'{pid}.md').read_text(encoding='utf-8')
original=statement.split('\n## Native A actual nonlinear-source attack',1)[0]
original=original[original.index('Fix the already specified real number k > 0'):].strip()
proof=(lane/'PROOF.md').read_text(encoding='utf-8')
blueprint=(proof+'\n\n# theorem: original fixed-incidence inverse obstacle problem\n\n## statement\n\n'
           +original+'\n\n## proof\n\n'
           +'Not established. Neither alternative A nor alternative B has been resolved. '
           +'Theorem 7 above concerns actual matched auxiliary summands only; '
           +'the full infinite signed tail and the original endpoint remain unresolved. '
           +'The first open arrow is the one stated after Theorem 7. '
           +'This is an unverified working blueprint, not a verified proof.\n')
(lane/'blueprint.md').write_text(blueprint,encoding='utf-8')
for name in ('PROOF.md','prior_PROOF.md'):
    preserve_copy(refs/name,evidence/('input_'+name))
for name in ('block_02_certificate.json','matched_N100_P400_full.json',
             'matched_N450_P500_top.json','matched_N452_P500_top.json','algebra_checks.json'):
    preserve_copy(logs/name,evidence/name)

static=[lane/n for n in ('PROOF.md','blueprint.md','METHOD.md','SOURCE_SCOPE.md',
                         'DEPENDENCY_GRAPH.mmd','quadratic_base.py','certify_blocks.py',
                         'matched_source.py','algebra_checks.py','build_packet.py','packet_check.py')]
static+=list(evidence.iterdir())+list((lane/'archive').iterdir())
static+=[root/'data'/f'{pid}.md']
static+=list(refs.glob('*.md'))+list(refs.glob('*.py'))+list((refs/'retrieved').glob('*.tex'))
static=sorted(set(safe(p) for p in static if p.is_file()),key=lambda p:p.as_posix())
lines=[hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(root).as_posix() for p in static]
(lane/'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(f'Wrote blueprint with complete original statement and {len(lines)} stable mathematical checksums.')
print('Excluded live logs, memory, RESULT.md, RESUME.md, STATE_DELTA.json, packet status and the checksum file itself.')
