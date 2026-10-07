"""Assemble and hash this lane's review packet without external reads."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import shutil
import sys

WORK = Path.cwd().resolve()
OUT = WORK / 'results/relay001/continuation_016'
REFS = WORK / 'data/relay001/continuation_016.refs'
MEM = WORK / 'memory/relay001/continuation_016'
LOG = WORK / 'logs/relay001/continuation_016'
INPUT = WORK / 'data/relay001/continuation_016.md'


def read(path):
    assert path.resolve().is_relative_to(WORK)
    return path.read_text(encoding='utf-8-sig')


def write_json(path, value):
    assert path.resolve().is_relative_to(OUT)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')


def sha(path):
    assert path.resolve().is_relative_to(WORK)
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    original = read(INPUT).split('## Independent research protocol')[0].rstrip()
    assert original.startswith('# A fixed-incidence inverse obstacle problem')
    proof = read(OUT/'PROOF.md').rstrip()
    final_section = (
        '\n\n# theorem thm:original_target_unresolved\n\n## statement\n\n'
        + original
        + '\n\n## proof\n\n'
        'No proof of alternative A or exact construction for alternative B '
        'has been obtained. The selected construction first requires an '
        'all-degree solution of (M) satisfying (R); this is unproved. '
        'Nonlinear continuation to pure coefficient-one plane incidence '
        'is also not established. All preceding claims are scoped author '
        'work. No terminal verification or success is claimed.\n'
    )
    (OUT/'blueprint.md').write_text(proof+final_section, encoding='utf-8')
    statement_in_blueprint = read(OUT/'blueprint.md').split(
        '# theorem thm:original_target_unresolved\n\n## statement\n\n',1
    )[1].split('\n\n## proof\n\n',1)[0]
    assert statement_in_blueprint == original
    assert not (OUT/'blueprint_verified.md').exists()
    rows = [json.loads(line) for line in read(MEM/'immediate_conclusions.jsonl').splitlines() if line.strip()]
    preliminary = next(row for row in rows if row.get('record',{}).get('stage') == 'PRE_OLD_PROOF_PRELIMINARY_JUDGMENT')
    write_json(OUT/'PRELIMINARY_JUDGMENT.json', preliminary)
    for suffix in ('', '_v1', '_v2'):
        shutil.copyfile(LOG/f'spectral_diagnostics{suffix}.json', OUT/f'COMPUTATION_RAW{suffix}.json')
    ref_names = [
        'REFERENCE_SCOPE.md', 'local_fiber_STATEMENT.md', 'local_fiber_PROOF.md',
        'data_radius_STATEMENT.md', 'data_radius_PROOF.md',
        'spatial_boundary_STATEMENT.md', 'spatial_boundary_PROOF.md',
        'spatial_boundary_SOURCES.md', 'colton_primary.pdf', 'colton_primary.txt',
        'helper_flux_martin2019.pdf', 'helper_flux_martin2019.txt'
    ]
    write_json(OUT/'PROVENANCE.json', {
        'problem_id': 'relay001/continuation_016',
        'RH_MODE': 'RETHLAS_ONLY',
        'input_sha256': sha(INPUT),
        'input_path': str(INPUT.relative_to(WORK)).replace('\\','/'),
        'preliminary_native_timestamp_utc': preliminary['timestamp_utc'],
        'requested_model': 'gpt-6-astra',
        'requested_reasoning_effort': 'ultra',
        'effective_backend_identity': 'UNVERIFIED',
        'native_helpers': ['flux_identity: one bounded independently derived flux note; stopped after duplication disclosure'],
        'helper_read_boundary': 'Current input, local workflow skills, public primary source and fresh helper reasoning only',
        'root_read_boundary': 'Current full input, local workflow skills, selected staged proofs after preliminary judgment, public sources and this lane only',
        'python_executed': sys.executable,
        'python_version': sys.version,
        'packages_installed': [],
        'available_math_libraries_probe': {'mpmath': False, 'numpy': False, 'scipy': False, 'sympy': False},
        'literature_download': 'Invoke-WebRequest and existing installed helper downloader; PDF text extraction by existing pdftotext',
        'native_theorem_search': 'Invoked for key claims; nonmatching results recorded in native memory',
        'native_verifier_called_by_author': False,
        'native_verifier_output': None,
        'verifier_submission_owner': 'Separate controller, as required in current input',
        'goal_git_control_B_operations': [],
        'references_sha256': {name: sha(REFS/name) for name in ref_names},
        'source_scope': 'SOURCES.md and helper_flux.md distinguish inspected portions, diagnostics, and actual dependencies',
        'stable_raw_json_note': 'Copied from actual completed runs; stdout and changing native memory remain outside the stable manifest'
    })
    stable_names = [
        'PROOF.md', 'SCOPED_STATEMENT.md', 'blueprint.md', 'SOURCES.md',
        'DEPENDENCY_GRAPH.mmd', 'PRELIMINARY_JUDGMENT.json', 'PROVENANCE.json',
        'COMPUTATION_RAW.json', 'COMPUTATION_RAW_v1.json', 'COMPUTATION_RAW_v2.json',
        'spectral_diagnostics.py', 'spectral_diagnostics_v1.py', 'spectral_diagnostics_v2.py',
        'freeze_packet.py', 'helper_flux.md'
    ]
    hashes = {name: sha(OUT/name) for name in stable_names}
    (OUT/'CHECKSUMS.sha256').write_text(''.join(f'{digest}  {name}\n' for name,digest in hashes.items()), encoding='utf-8')
    write_json(OUT/'FREEZE.json', {
        'frozen_at_utc': datetime.now(timezone.utc).isoformat(),
        'problem_id': 'relay001/continuation_016',
        'candidate_stage': 'Author checkpoint before separate fresh verification; selected-history exposure already recorded',
        'terminal_verdict': 'CHECKPOINT',
        'original_statement_verbatim_check': True,
        'blueprint_verified_exists': False,
        'manifest_sha256': sha(OUT/'CHECKSUMS.sha256'),
        'stable_files': stable_names,
        'excluded_from_stable_manifest': ['RESULT.md','RESUME.md','STATE_DELTA.json','VERIFICATION_STATUS.json','FREEZE.json','all changing logs, stdout, native memory and future final-message files'],
        'actual_verifier_output_present': False
    })
    for name, digest in hashes.items():
        assert sha(OUT/name) == digest
    print(json.dumps({'packet':str(OUT), 'stable_files':len(stable_names), 'hashes_verified':True,
                      'original_statement_verbatim':True, 'blueprint_verified_exists':False}, indent=2))


if __name__ == '__main__':
    main()
