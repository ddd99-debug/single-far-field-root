"""Freeze completed author evidence; no numerical rerun or independent review."""
from pathlib import Path
from fractions import Fraction as F
from datetime import datetime, timezone
import hashlib
import json

O = Path(__file__).resolve().parent
R = O.parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(name):
    return json.loads((O / name).read_text(encoding='utf8'))


def write(name, value):
    (O / name).write_text(value, encoding='utf8')


def main():
    marker = O / 'AUTHOR_FREEZE_READY_005.json'
    assert not marker.exists(), 'Preserve existing freeze; no automatic overwrite.'
    outcome = read('SERIAL_COMPUTATION_EXIT_005.json')
    assert outcome['tool_return']['exit_code'] == 0
    assert outcome['pid'] == 49588 and outcome['exec_session_id'] == 54324
    pipeline = [json.loads(s) for s in (O / 'AUTHOR_SERIAL_PIPELINE_RUN_002.jsonl').read_text().splitlines()]
    assert [s['event'] for s in pipeline] == ['START', 'FULL_BOX_STRICT_MARGIN', 'COMPUTATION_FINISHED']
    assert all(s['pid'] == 49588 for s in pipeline)
    full = read('FULL_BOX_CERTIFICATE_001.json')
    assert full['rho_interval'] == [[19, 25], [77, 100]]
    assert full['k_interval'] == [[16, 1], [65, 4]]
    assert full['observation_family'] == ['x0=r_*e2']
    assert full['advertised_strict_margin'] == [701, 1000]
    assert F(*full['strict_margin']) == F(4, 5) - F(35, 2)*F(*full['G_upper']) - F(5, 4)*F(*full['T_upper'])
    assert F(*full['strict_margin']) > F(701, 1000)
    assert full['combiner_sha256'] == sha(O / 'combine_full_box_001.py')
    for name, digest in full['artifact_sha256'].items():
        assert sha(O / name) == digest, name
    surface = read('FREQUENCY_SURFACE_ENCLOSURE_001.json')
    rows = [json.loads(s) for s in (O / 'FREQUENCY_SURFACE_RUN_001.jsonl').read_text().splitlines()]
    expected = [(a, sign, j) for a in range(3) for sign in (-1, 1) for j in range(32)]
    assert len(rows) == 193 and rows[0]['event'] == 'START'
    assert [(s['axis'], s['sign'], s['stripe']) for s in rows[1:]] == expected
    assert surface['complete_stripes'] == 192 and surface['total_nodes'] == 3538944
    assert surface['log_sha256'] == sha(O / 'FREQUENCY_SURFACE_RUN_001.jsonl')
    assert read('ANCHOR_SUBBOX_CERTIFICATE_003.json')['advertised_strict_margin'] == [469, 1000]
    proof = (O / 'PROOF.md').read_text(encoding='utf8')
    bodies = ['C152_PHYSICAL_FOUNDATION_CARRYING.md', 'PHYSICAL_PREPARATION.md',
              'SURFACE_CERTIFICATE_PROOF.md', 'WEIGHTED_SURFACE_AND_KERNEL_PROOF_003.md',
              'FREQUENCY_CERTIFICATE_PROOF_001.md']
    for name in bodies:
        assert (O / name).read_text(encoding='utf8') in proof
        assert f'{name}; sha256 {sha(O / name)}' in proof
    assert '> 701/1000 >0' in proof
    assert (R / 'data/c157.md').read_text(encoding='utf8') in (O / 'blueprint.md').read_text(encoding='utf8')

    prior = O / 'EXECUTION_HANDOFF_PRE_FREEZE_001.md'
    assert not prior.exists()
    prior.write_bytes((O / 'EXECUTION_HANDOFF.md').read_bytes())
    now = datetime.now(timezone.utc).isoformat()
    write('EXECUTION_HANDOFF.md', f'''# Completed C157 author handoff

CHECKPOINT

Updated {now}. Author thread01a15c73-b2bc-7573-8dbe-d658bcae0b6c,
activation C157_20261021T031027Z. This is the same author and frozen family.

The sole serial J5 computation, PID49588/session54324, naturally returned
exit0. Its final COMPUTATION_FINISHED record is dated
{pipeline[-1]['at']}. All192 unique surface stripes and3538944 nodes
completed; the full-box exact combiner and package assembler succeeded.
SERIAL_COMPUTATION_EXIT_005.json preserves the actual terminal tool return.
No restart, new fit, field family, evaluator change or helper was used.

The complete author candidate on the ORIGINAL closed box is

    Re U_(rho K)(r_*e2;k,e1) > 701/1000 >0,
    rho in[19/25,77/100], k in[16,65/4], d=e1,
    K={{sum_j(x_j^4+x_j^2)<1}}, incident coefficient one.

FULL_BOX_CERTIFICATE_001.json contains the exact rational G,T, tails,
arithmetic allowances and positive margin, with complete source/log/code
bindings. STATEMENT.md, PROOF.md, DEPENDENCIES.md, DEPENDENCY_GRAPH.mmd,
SCOPE.md, RESULT.md, STATE_DELTA.json, FIRST_UNPROVED.md and blueprint.md
form the full author package. The complete384-stripe anchor and its separate
469/1000 subbox margin remain preserved. All failed fits and actual permission
refusals remain evidence; none has been relabelled as a physical obstruction.

AUTHOR_FREEZE_READY_005.json is written after these intended author files
and BEFORE the final checksum refresh. refresh_completed_manifest_001.py
must then run successfully, preserving the prior manifest and producing
POST_COMPLETION_MANIFEST_REFRESH_001.json plus CHECKSUMS.sha256. That
refresh includes the settled pipeline log and coordinator runtime/source
identity metadata. Those identities are not independent acceptance.

After successful refresh this author waits at a read/wait boundary for the
coordinator to unload the writer. Do not launch another surface computation.
The coordinator alone dispatches a separate nonauthor native verifier and
owns review, any subsequent scoped repair, private mathematics/receipt
publication, exact raw-byte readback, final process/native settlement, and
Goal completion. No independent review has occurred and no
blueprint_verified.md is created by this author. The first open arrow is:
full fixed-chain author candidate -> actual nonauthor review/root acceptance.

The Goal remains active and unchanged. GOAL_DRIVEN_20261021 supersedes all
old elapsed deadlines and hour-based switches; T0 remains provenance only.
The old handoff is preserved as EXECUTION_HANDOFF_PRE_FREEZE_001.md.
Intermediate private checkpoint1b51471d8e5feba4b8e41fae1c55ce705d4f46ba
is historical operational context, not final A157 acceptance.
''')
    result = (O / 'RESULT.md').read_text(encoding='utf8')
    result += ('\nThe single serial pipeline actually exited0 after COMPLETION; '
               'its precise final event is COMPUTATION_FINISHED. '
               'AUTHOR_FREEZE_READY_005.json binds the completed author package, '
               'followed by the checked final manifest refresh. '
               'See EXECUTION_HANDOFF.md for coordinator takeover.\n')
    write('RESULT.md', result)
    state = read('STATE_DELTA.json')
    assert state['verdict'] == 'CHECKPOINT' and state['independent_review'] == 'NONE'
    state.update(author_freeze_at=now, computation_exit_code=0,
                 complete_surface_stripes=192, complete_surface_nodes=3538944,
                 computation_exit_evidence='SERIAL_COMPUTATION_EXIT_005.json',
                 freeze_marker='AUTHOR_FREEZE_READY_005.json',
                 next_author_action='After final manifest refresh, read/wait boundary for coordinator unload.',
                 goal_mutated=False, fixed_research_deadline=None)
    write('STATE_DELTA.json', json.dumps(state, indent=2) + '\n')
    required = ['FULL_BOX_CERTIFICATE_001.json', 'STATEMENT.md', 'PROOF.md', 'DEPENDENCIES.md',
                'DEPENDENCY_GRAPH.mmd', 'SCOPE.md', 'RESULT.md', 'STATE_DELTA.json',
                'FIRST_UNPROVED.md', 'blueprint.md', 'EXECUTION_HANDOFF.md',
                'GEOMETRY_PARAMETER_ERROR_LEDGER.md', 'SOURCE_USE_LEDGER_002.json',
                'SERIAL_COMPUTATION_EXIT_005.json', 'AUTHOR_SERIAL_PIPELINE_RUN_002.jsonl',
                'FREQUENCY_ARITHMETIC_RUNTIME_014.json', 'FREQUENCY_BLAS_SOURCE_REFERENCE_015.json',
                'AUTHOR_PIPELINE_FAILURE_001.txt', 'PERMISSION_REFUSAL_003.json']
    record = dict(status='AUTHOR_CANDIDATE_PENDING_INDEPENDENT_REVIEW',
                  verdict='CHECKPOINT', at=now, activation_id='C157_20261021T031027Z',
                  author_thread='01a15c73-b2bc-7573-8dbe-d658bcae0b6c',
                  computation=dict(pid=49588, exec_session_id=54324, exit_code=0,
                      final_event='COMPUTATION_FINISHED', final_event_at=pipeline[-1]['at'],
                      complete_stripes=192, total_nodes=3538944, restarted=False),
                  full_box_certificate_sha256=sha(O / 'FULL_BOX_CERTIFICATE_001.json'),
                  statement_sha256=sha(O / 'STATEMENT.md'), proof_sha256=sha(O / 'PROOF.md'),
                  dependencies_sha256=sha(O / 'DEPENDENCIES.md'),
                  advertised_strict_margin=full['advertised_strict_margin'],
                  rho_interval=full['rho_interval'], k_interval=full['k_interval'],
                  observation_family=full['observation_family'],
                  artifact_sha256={name: sha(O / name) for name in required},
                  script_sha256=sha(Path(__file__)), independent_review='NONE',
                  runtime_metadata_scope='Identity evidence only; not mathematical acceptance.',
                  next_at_marker_creation='Run final checksum refresh, then author read/wait boundary for coordinator unload.',
                  marker_precedes_final_checksum_refresh=True, goal_mutated=False,
                  author_dispatches_verifier=False, global_CB='OPEN')
    write(marker.name, json.dumps(record, indent=2) + '\n')
    print(json.dumps(dict(status=record['status'], advertised_margin=record['advertised_strict_margin'],
                          freeze_marker_sha256=sha(marker),
                          full_box_certificate_sha256=record['full_box_certificate_sha256'],
                          statement_sha256=record['statement_sha256'],
                          proof_sha256=record['proof_sha256'],
                          dependencies_sha256=record['dependencies_sha256'])))


if __name__ == '__main__':
    main()
