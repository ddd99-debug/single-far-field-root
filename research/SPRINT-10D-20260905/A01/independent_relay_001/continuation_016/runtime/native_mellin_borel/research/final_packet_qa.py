"""Read-only mathematical evidence checks; emit a new integrity report once."""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, difflib

ROOT=Path.cwd().resolve()
PID='relay001/continuation_016_mellin_borel'
OUT=ROOT/'results'/PID
LOG=ROOT/'logs'/PID
REF=ROOT/'data'/(PID+'.refs')
MEM=ROOT/'memory'/PID

def read(p):
    p=p.resolve()
    assert p.is_relative_to(ROOT)
    return p.read_bytes()

def sha(p):return hashlib.sha256(read(p)).hexdigest()
def js(p):return json.loads(read(p).decode('utf-8-sig'))

# Finish the diagram's matching scope clarification, preserving its prior bytes.
graph=OUT/'DEPENDENCY_GRAPH.mmd'
original=read(graph)
revised=original.replace(b'Nonzero actual total amplitude W',b'Nonzero W from forced data and leading comparisons')
assert original!=revised
archive=OUT/'archive'/'scope_clarification_v1'
assert not (archive/graph.name).exists()
(archive/graph.name).write_bytes(original)
(archive/(graph.name+'.diff')).write_text(''.join(difflib.unified_diff(original.decode().splitlines(True),revised.decode().splitlines(True),fromfile='before/'+graph.name,tofile='after/'+graph.name)),encoding='utf-8',newline='')
graph.write_bytes(revised)

binding=js(OUT/'DEPENDENCY_BINDINGS.json')
complete=read(OUT/'COMPLETE_DEPENDENCIES.md')
assert hashlib.sha256(complete).hexdigest()==binding['complete_dependencies_sha256']
for row in binding['complete_text_documents']:
    part=complete[row['start_byte_in_complete_dependencies']:row['end_byte_exclusive']]
    assert part==read(ROOT/row['source'])
    assert len(part)==row['bytes'] and hashlib.sha256(part).hexdigest()==row['sha256']
for row in binding['all_original_checksum_bound_sources']:
    assert len(read(ROOT/row['path']))==row['bytes']
    assert sha(ROOT/row['path'])==row['sha256']
blueprint=read(OUT/'blueprint.md')
assert hashlib.sha256(blueprint).hexdigest()==binding['blueprint_sha256']
assert blueprint.startswith(read(OUT/'PROOF_NEW.md'))
target=binding['original_target']
task=read(ROOT/target['task_path'])
prefix=task.split(target['prefix_delimiter'].encode(),1)[0]
assert blueprint[target['start_byte_in_blueprint']:target['end_byte_exclusive']]==prefix
assert hashlib.sha256(task).hexdigest()==target['complete_task_sha256']
assert blueprint.count(b'# theorem original:fixed-incidence-obstacle-alternatives')==1
assert blueprint.endswith(b'Terminal verdict: CHECKPOINT.\n')
assert not (OUT/'blueprint_verified.md').exists()

gate=js(OUT/'GATE_RECORD.json')
assert sha(OUT/'INITIAL_ASSESSMENT.md')==gate['assessment_sha256'].lower()
assert sha(MEM/'immediate_conclusions.jsonl')==gate['native_memory_sha256_at_gate'].lower()
for key in ['assessment_creation_time','assessment_last_write_time','native_memory_last_write_time','gate_recorded_at']:
    assert datetime.fromisoformat(gate[key])<datetime.fromisoformat('2026-09-11T01:21:09.6030364+08:00')

executions=js(LOG/'execution.json')
for run in executions:
    assert run['returncode']==0
    source=Path(run['command'][3]).resolve()
    assert source.is_relative_to(OUT)
    assert sha(source)==run['source_sha256']
    assert sha(LOG/(run['name']+'.stdout.txt'))==run['stdout_sha256']
    assert sha(LOG/(run['name']+'.stderr.txt'))==run['stderr_sha256']
    assert run['command'][1:3]==['-Xutf8','-B']
endpoint=js(LOG/'endpoint_exact_checks.json')
assert sha(OUT/'endpoint_exact_checks.py')==endpoint['source_sha256']
assert sha(OUT/'certify_blocks.py')==endpoint['interval_arithmetic_source_sha256']
assert js(LOG/'endpoint_execution.json')['returncode']==0
for row in endpoint['rational_identity_checks']:
    assert row['outer_residual']==row['closed_rational_expression']
for interval in endpoint['constants'].values():
    lo,hi=map(int,interval)
    assert lo<=hi
for name in ['A_b','Lambda','Lambda_over_b_one_minus_c','radial_Borel_log_coefficient']:
    assert int(endpoint['constants'][name][0])>0
for name in ['A_a','radial_relative_1_over_n_coefficient']:
    assert int(endpoint['constants'][name][1])<0
mellin=js(OUT/'local_mellin_exact_output.json')
assert sum(mellin['checks'].values())==655
assert sha(OUT/'local_mellin_exact.py')==mellin['source_sha256']
fresh=js(LOG/'block_02_certificate.json')
staged=js(REF/'mixed_evidence'/'block_02_certificate.json')
for key in ['arithmetic_scale','computed_inverse_bound_numerator','root_intervals','tail_exact_rational','blocks']:
    assert fresh[key]==staged[key]
assert sum(len(block['degrees']) for block in fresh['blocks'])==128

required=['INITIAL_ASSESSMENT.md','GATE_RECORD.json','AUDIT.md','PROOF_NEW.md','blueprint.md',
          'COMPLETE_DEPENDENCIES.md','DEPENDENCY_BINDINGS.json','METHOD.md','RESULT.md','RESUME.md',
          'STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','seal_packet.py']
assert all((OUT/name).is_file() for name in required)
state=js(OUT/'STATE_DELTA.json')
assert state['terminal_verdict']=='CHECKPOINT' and state['verifier_calls']==state['helper_calls']==0
assert state['canonical_claim_updates']==[]
report={'timestamp_utc':datetime.now(timezone.utc).isoformat(),
        'terminal_verdict':'CHECKPOINT',
        'scope':'Final artifact/source integrity and exact stored-evidence comparison only. No mathematical verifier or model called.',
        'complete_source_documents_exact':len(binding['complete_text_documents']),
        'original_source_checksums_exact':len(binding['all_original_checksum_bound_sources']),
        'complete_original_target_bytes_unchanged':len(prefix),
        'gate_assessment_and_native_original_hashes_unchanged':True,
        'recorded_gate_times_precede_first_reference_open':True,
        'exact_fresh_M02_rows_matching_staged_values':128,
        'local_mellin_finite_checks':655,
        'endpoint_finite_rational_cases':len(endpoint['rational_identity_checks']),
        'radial_finite_algebra_cases':endpoint['radial_defect_algebra_cases'],
        'recorded_math_program_returncodes':[run['returncode'] for run in executions]+[0],
        'source_stdout_stderr_hashes_match':True,
        'blueprint_sha256':sha(OUT/'blueprint.md'),
        'complete_dependencies_sha256':sha(OUT/'COMPLETE_DEPENDENCIES.md'),
        'verified_blueprint_absent':True,
        'physical_target_unresolved':True,
        'first_open_arrow':state['first_open_arrow']}
destination=LOG/'final_packet_qa.json'
assert not destination.exists()
destination.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
