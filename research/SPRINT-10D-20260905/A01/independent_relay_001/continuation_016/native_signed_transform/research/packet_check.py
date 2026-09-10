"""Packet integrity and scope checks only; not mathematical verification."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import hashlib,json
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
PID='relay001/continuation_016_signed_transform';LOG=ROOT/'logs'/PID
count=0
for line in (HERE/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    digest,name=line.split('  ',1);path=(ROOT/name).resolve()
    assert path.is_relative_to(ROOT.resolve())
    assert hashlib.sha256(path.read_bytes()).hexdigest()==digest,name
    count+=1
task=(ROOT/'data'/f'{PID}.md').read_text(encoding='utf-8')
original=task.split('## Native A signed-transform continuation',1)[0].strip()
blueprint=(HERE/'blueprint.md').read_text(encoding='utf-8')
marker='# Target theorem: the original complete problem (unproved)\n\n## statement\n\n'
assert blueprint.split(marker,1)[1].split('\n\n## proof\n',1)[0]==original
assert not (HERE/'blueprint_verified.md').exists()
state=json.loads((HERE/'STATE_DELTA.json').read_text(encoding='utf-8'))
assert state['verdict']=='CHECKPOINT' and state['verifier_calls']==0
assert state['original_alternative_A']==state['original_alternative_B']=='UNRESOLVED'
adapt=json.loads((LOG/'source_adaptations.json').read_text(encoding='utf-8'))
for row in adapt:
    assert hashlib.sha256((HERE/'archive'/row['name']).read_bytes()).hexdigest()==row['original_sha256']
    assert hashlib.sha256((HERE/row['name']).read_bytes()).hexdigest()==row['adapted_sha256']
cert=json.loads((LOG/'block_02_certificate.json').read_text(encoding='utf-8'))
assert int(cert['computed_inverse_bound_numerator'])<13*int(cert['arithmetic_scale'])
assert cert['block']=='02'
head=json.loads((LOG/'radial_head_check.json').read_text(encoding='utf-8'))
assert len(head['rows'])==128
for row in head['rows']:
    lo,hi=map(int,row['y_a']);assert hi<0 or lo>0
tc=json.loads((LOG/'transform_checks.json').read_text(encoding='utf-8'))
rc=json.loads((LOG/'reduction_checks.json').read_text(encoding='utf-8'))
assert tc['odd_product_identity'] and len(tc['newton_cases'])==57
assert len(rc['rows'])==9 and rc['angular_coefficient_cases']==83
for name in ('transform_N180_P400.json','transform_N300_P500.json','transform_N500_P600.json'):
    data=json.loads((LOG/name).read_text(encoding='utf-8'))
    assert data['kind']=='ROUNDED_ACTUAL_SOURCE_FULL_TRANSFORM'
    assert data['all_lower_shells_of_finite_input']
out={'kind':'PACKET_INTEGRITY_CHECK_NOT_PROOF_VERIFICATION','all_checks_passed':True,'hashed_files':count,
     'original_statement_preserved':True,'exact_reports_present':True,'verified_blueprint_absent':True,
     'terminal_lane_verdict':'CHECKPOINT','scope':'File hashes, statement, arithmetic report fields and scope flags only.'}
(LOG/'packet_check.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
