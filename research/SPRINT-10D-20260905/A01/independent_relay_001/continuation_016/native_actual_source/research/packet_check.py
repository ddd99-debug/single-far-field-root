"""Artifact integrity and exact evidence checks only; not a proof verifier."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import json,hashlib

lane=Path(__file__).resolve().parent
root=lane.parents[2]
pid='relay001/continuation_016_actual_source'
required=['PROOF.md','blueprint.md','METHOD.md','RESULT.md','RESUME.md',
          'SOURCE_SCOPE.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','CHECKSUMS.sha256']
for name in required: assert (lane/name).is_file(),name
assert not (lane/'blueprint_verified.md').exists()
target=(root/'data'/f'{pid}.md').read_text(encoding='utf-8').split('\n## Native A actual nonlinear-source attack',1)[0]
target=target[target.index('Fix the already specified real number k > 0'):].strip()
bp=(lane/'blueprint.md').read_text(encoding='utf-8')
assert bp.rsplit('\n## statement\n\n',1)[1].split('\n\n## proof\n\n',1)[0]==target
manifest=[]
for line in (lane/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    digest,name=line.split('  ',1); p=(root/name).resolve()
    assert p.is_relative_to(root)
    assert not name.startswith(('logs/','memory/'))
    assert hashlib.sha256(p.read_bytes()).hexdigest()==digest,name
    manifest.append(name)
cert=json.loads((lane/'evidence/block_02_certificate.json').read_text(encoding='utf-8'))
assert int(cert['computed_inverse_bound_numerator'])<13*int(cert['arithmetic_scale'])
num,den=map(int,cert['tail_exact_rational']); assert num*10**100<den
assert cert['source_sha256']==hashlib.sha256((lane/'certify_blocks.py').read_bytes()).hexdigest()
sourcehashes={hashlib.sha256((lane/p).read_bytes()).hexdigest() for p in ('matched_source.py','archive/matched_source_v1.py')}
for name in ('matched_N100_P400_full.json','matched_N450_P500_top.json','matched_N452_P500_top.json'):
    v=json.loads((lane/'evidence'/name).read_text(encoding='utf-8'))
    assert v['actual']['code_sha256'] in sourcehashes
    assert v['angular']['exact_rational_identity_cases']==880
    assert v['actual']['base_sha256']==hashlib.sha256((lane/'quadratic_base.py').read_bytes()).hexdigest()
algebra=json.loads((lane/'evidence/algebra_checks.json').read_text(encoding='utf-8'))
assert len(algebra['checks'])==9
assert all(v['direct_exact']==v['all_shell_reindexed_exact'] for v in algebra['checks'])
assert algebra['source_sha256']==hashlib.sha256((lane/'algebra_checks.py').read_bytes()).hexdigest()
state=json.loads((lane/'STATE_DELTA.json').read_text(encoding='utf-8'))
assert state['terminal_verdict']=='CHECKPOINT' and state['verifier_calls']==0
out={'kind':'PACKET_INTEGRITY_CHECK_NOT_MATHEMATICAL_VERIFICATION',
     'all_required_artifacts_present':True,'original_statement_exact':True,
     'stable_hashes_checked':len(manifest),'exact_M02_stored_inequalities_rechecked':True,
     'algebra_cases_checked':9,'source_versions_accounted_for':True,
     'no_verified_blueprint':True,'terminal_verdict':'CHECKPOINT'}
dest=root/'logs'/pid/'packet_check.json'
dest.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
