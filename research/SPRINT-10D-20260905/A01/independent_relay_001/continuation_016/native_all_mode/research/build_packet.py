"""Assemble this author checkpoint, verbatim original target and immutable hashes.

Does not verify a mathematical proof, change canonical state, or publish anything.
"""
from pathlib import Path
import hashlib
import json

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
task=(ROOT/'data/relay001/continuation_016_all_mode.md').read_text(encoding='utf-8')
original=task.split('\n## Native all-mode continuation',1)[0]
statement=original.split('\n\n',1)[1].strip()
linear=(HERE/'PROOF.md').read_text(encoding='utf-8')
nonlinear=(HERE/'NONLINEAR.md').read_text(encoding='utf-8')
ending=('\n\n# Original target, unresolved\n\n## statement\n\n'+statement+
        '\n\n## proof\n\nNeither alternative has a proof here. The all-degree linear theorem and the\n'
        'scoped quadratic results above do not imply the original endpoint. For the\n'
        'selected auxiliary affine continuation, the one first open arrow is that\n'
        'its exact quadratic sources satisfy (QTAIL). The original target retains\n'
        'all its stated hypotheses, quantifiers, fixed k,d, coefficient-one\n'
        'illumination, and full complex far-field requirement.\n\n'
        'Terminal verdict: CHECKPOINT\n')
blueprint=('# Working proof blueprint: author checkpoint\n\n'
           'Independent verification is reserved to the separate controller stage.\n'
           'This is not a verified proof of the original target.\n\n'+linear+'\n\n'+nonlinear+ending)
(HERE/'blueprint.md').write_text(blueprint,encoding='utf-8')
assert blueprint.split('# Original target, unresolved\n\n## statement\n\n',1)[1].split('\n\n## proof',1)[0]==statement
logs=ROOT/'logs/relay001/continuation_016_all_mode'
copies={
    'linear_certificate.json':'linear_certificate.json',
    'normalized_N32.json':'linear_diagnostic_N32.json',
    'second_order_diagnostics_N40_60_80.json':'quadratic_N40_60_80.json',
    'second_order_diagnostics.json':'quadratic_N100_120.json',
}
for src,dst in copies.items():
    (HERE/dst).write_bytes((logs/src).read_bytes())
names=['PROOF.md','NONLINEAR.md','SCOPED_STATEMENT.md','blueprint.md',
       'DEPENDENCY_GRAPH.mmd','certify_linear.py','normalized_diagnostics.py',
       'second_order_diagnostics.py','helper_boundary.md','build_packet.py',
       *copies.values()]
lines=[]
for name in sorted(set(names)):
    digest=hashlib.sha256((HERE/name).read_bytes()).hexdigest()
    lines.append(digest+'  '+name)
(HERE/'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n',encoding='ascii')
for line in lines:
    digest,name=line.split('  ',1)
    assert hashlib.sha256((HERE/name).read_bytes()).hexdigest()==digest
assert not (HERE/'blueprint_verified.md').exists()
delta=json.loads((HERE/'STATE_DELTA.json').read_text(encoding='utf-8'))
assert delta['terminal_verdict']=='CHECKPOINT' and not delta['original_done_when_met']
print(json.dumps({'artifact_count_hashed':len(lines),
    'original_statement_exact_text_match':True,
    'original_statement_sha256':hashlib.sha256(statement.encode('utf-8')).hexdigest(),
    'verified_blueprint_exists':False,
    'mathematical_verification_performed_by_packager':False,
    'manifest_excludes':'changing logs and final/status files',
    'result_directory':str(HERE)},indent=2))
