"""Assemble this incomplete research packet and audit immutable inputs.

Run from the isolated generation root using the already installed interpreter.
This script performs document/integrity checks, not mathematical verification.
It never rewrites the captured baseline or any earlier-pass file.
"""
from pathlib import Path
import argparse
import hashlib
import json

ROOT = Path.cwd().resolve()
PID = 'relay001/continuation_009_third_pass'
OUT = ROOT / 'results' / PID
INPUT = ROOT / 'data' / (PID + '.md')
PACKETS = ['BOREL_FLAT_FAMILY.md', 'FLAT_CORRECTION_ATTACK.md',
           'SPECTRAL_REPAIR_ATTACK.md', 'CAUCHY_REALIZATION_BOUNDARY.md']


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write_json(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2) + '\n', encoding='utf-8')


def checked_path(relative):
    path = (ROOT / relative).resolve()
    path.relative_to(ROOT)
    return path


def audit_frozen():
    baseline_path = OUT / 'FROZEN_INPUT_BASELINE.json'
    baseline = json.loads(baseline_path.read_text(encoding='utf-8'))
    differences = []
    for item in baseline:
        path = checked_path(item['path'])
        if not path.is_file():
            differences.append({'path': item['path'], 'reason': 'missing'})
            continue
        data = path.read_bytes()
        if len(data) != item['size'] or sha(data) != item['sha256']:
            differences.append({'path': item['path'], 'reason': 'bytes changed',
                                'actual_size': len(data), 'actual_sha256': sha(data)})
    known = {item['path'] for item in baseline}
    added_old_files = []
    for old in ('continuation_009', 'continuation_009_second_pass'):
        old_roots = [ROOT / prefix / 'relay001' / old
                     for prefix in ('results', 'memory', 'logs')]
        old_roots.append(ROOT / 'data/relay001' / (old + '.refs'))
        for directory in old_roots:
            for path in directory.rglob('*'):
                if path.is_file() and path.relative_to(ROOT).as_posix() not in known:
                    added_old_files.append(path.relative_to(ROOT).as_posix())
    report = {'baseline_count': len(baseline),
              'baseline_sha256': sha(baseline_path.read_bytes()),
              'unchanged_count': len(baseline) - len(differences),
              'differences': differences, 'added_files_in_frozen_roots': added_old_files,
              'all_frozen_bytes_preserved': not differences and not added_old_files,
              'scope': 'Both prior passes and initially supplied third-pass inputs; no baseline rewrite'}
    write_json('FROZEN_CHECK.json', report)
    assert report['all_frozen_bytes_preserved'], report
    return report


def assemble():
    assert not (OUT / 'blueprint_verified.md').exists()
    source = INPUT.read_bytes()
    marker = b'## Independent research protocol'
    assert source.count(marker) == 1
    original_statement = source.split(marker, 1)[0]
    head = (
        '# Third-pass working research blueprint\n\n'
        'Terminal verdict: **CHECKPOINT**. This is an incomplete original-target '
        'research packet, not a verified proof. Neither alternative A nor B is '
        'established. The four complete scoped arguments below retain their '
        'hypotheses and limitations. Author-side reviews do not replace a fresh '
        'service check. No whole-original verifier was called.\n\n'
        'RH_MODE=RETHLAS_ONLY; problem_id=relay001/continuation_009_third_pass.\n\n'
        'Read RESULT.md and RETAINED_COMPARISON.md for the retained-proof comparison. '
        'The original target is reproduced verbatim in the last theorem section.\n\n'
    ).encode('utf-8')
    blocks = [head]
    packet_hashes = {}
    for name in PACKETS:
        data = (OUT / name).read_bytes()
        packet_hashes[name] = sha(data)
        blocks.extend([b'\n\n---\n\n', ('<!-- Complete source packet: ' + name + ' -->\n\n').encode(), data])
    statement_prefix = b'\n\n---\n\n# theorem thm:original_target_unresolved\n\n## statement\n'
    proof_suffix = (
        '## proof\n\n'
        'No complete proof of either original alternative has been obtained. '
        'On the selected constructive route, the first open arrow is that the '
        'outer normal derivative q(t) of the exactly repaired shell eigenfield '
        'lies in the range of C_b(t)v = partial_nu v - T_ext,b(t)(v|Gamma_b(t)), '
        'with the required global incidence class and smooth parameter control. '
        'The preceding Cauchy criterion establishes the precise equivalence; '
        'it does not establish range membership for that field.\n\n'
        'Even this membership would leave the exact coefficient-one plane '
        'endpoint q=C_b p_d to construct. The work provides neither such a '
        'distinct admissible pair nor uniqueness for all original obstacles. '
        'Flatness has not been equated with exact equality.\n'
    ).encode('utf-8')
    blocks.extend([statement_prefix, original_statement, proof_suffix])
    blueprint = b''.join(blocks)
    (OUT / 'blueprint.md').write_bytes(blueprint)
    extracted = blueprint.split(statement_prefix, 1)[1].split(b'## proof\n', 1)[0]
    assert extracted == original_statement
    for name in PACKETS:
        assert (OUT / name).read_bytes() in blueprint
    expected = json.loads((OUT / 'VERIFICATION_STATUS.json').read_text(encoding='utf-8'))
    assert packet_hashes['SPECTRAL_REPAIR_ATTACK.md'] == expected['spectral_reviewed_sha256']
    computations = json.loads((ROOT / 'logs' / PID / 'flat_correction/exact_checks.json').read_text())
    assert len(computations['moment_checks']) == 100
    write_json('ASSEMBLY_CHECK.json', {
        'original_statement_verbatim': True,
        'original_statement_sha256': sha(original_statement),
        'original_statement_bytes': len(original_statement),
        'source_input_sha256': sha(source), 'blueprint_sha256': sha(blueprint),
        'complete_packet_sha256': packet_hashes,
        'reviewed_spectral_hash_matches': True,
        'finite_computation_log_moment_count': 100,
        'additional_assertions_in_source': 2,
        'whole_original_proof_complete': False,
        'verified_blueprint_exists': False,
        'scope': 'Byte assembly and provenance only; no mathematical service verification'})
    frozen = audit_frozen()
    print(json.dumps({'assembled_bytes': len(blueprint), 'original_statement_verbatim': True,
                      'frozen_files_unchanged': frozen['unchanged_count']}))


def checksums():
    assert json.loads((OUT / 'FROZEN_CHECK.json').read_text())['all_frozen_bytes_preserved']
    roots = [ROOT / prefix / PID for prefix in ('results', 'memory', 'logs')]
    roots.append(ROOT / 'data' / (PID + '.refs'))
    manifest = OUT / 'CHECKSUMS.sha256'
    exclusions = {manifest.resolve(), (ROOT / 'logs' / PID / 'native.log').resolve(),
                  (ROOT / 'logs' / PID / 'run_status.json').resolve()}
    (OUT / 'CHECKSUM_SCOPE.md').write_text(
        '# Static checksum scope\n\n'
        'CHECKSUMS.sha256 uses workspace-relative paths and includes all static '
        'files in the four current-pass result/memory/log/reference roots after '
        'the last native memory append. It includes prior draft versions, raw '
        'available research logs, downloaded primary sources and the frozen-input '
        'comparison. It excludes itself and the controller-owned live files '
        '`logs/' + PID + '/native.log` and `logs/' + PID + '/run_status.json`. '
        'Those two files may change after this worker exits.\n\n'
        'Run this script with `check-manifest` to verify the static bytes. '
        'Run with `assemble` only before a new current-pass freeze; it rewrites '
        'current assembly/check files but never the baseline or preceding passes.\n', encoding='utf-8')
    paths = sorted({p for directory in roots for p in directory.rglob('*')
                    if p.is_file() and p.resolve() not in exclusions}, key=lambda p: p.as_posix())
    lines = [sha(p.read_bytes()) + '  ' + p.relative_to(ROOT).as_posix() for p in paths]
    manifest.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    check_manifest()


def check_manifest():
    lines = (OUT / 'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines()
    for line in lines:
        digest, relative = line.split('  ', 1)
        assert sha(checked_path(relative).read_bytes()) == digest, relative
    print(json.dumps({'static_files_hash_checked': len(lines), 'all_match': True,
                      'mathematical_verification': False}))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['assemble', 'checksums', 'check-manifest'])
    args = parser.parse_args()
    {'assemble': assemble, 'checksums': checksums, 'check-manifest': check_manifest}[args.mode]()
