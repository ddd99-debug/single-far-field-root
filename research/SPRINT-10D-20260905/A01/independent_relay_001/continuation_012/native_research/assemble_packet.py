"""Assemble/freeze this permitted local packet; never changes control or Git."""
from pathlib import Path
import hashlib
import json
import sys
from datetime import datetime, timezone

BASE = Path.cwd().resolve()
R = BASE / 'results/relay001/continuation_012'
L = BASE / 'logs/relay001/continuation_012'
M = BASE / 'memory/relay001/continuation_012'
REF = BASE / 'data/relay001/continuation_012.refs'
INPUT = BASE / 'data/relay001/continuation_012.md'

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def rel(p):
    return p.relative_to(BASE).as_posix()

def original_statement():
    text = INPUT.read_text(encoding='utf-8-sig')
    return text.split('# A fixed-incidence inverse obstacle problem\n\n', 1)[1].split(
        '\n## Independent research protocol', 1)[0].strip()

def assemble():
    proof = (R / 'PROOF.md').read_text(encoding='utf-8')
    opening = (
        '# Working blueprint: original target remains unresolved\n\n'
        'Terminal verdict: CHECKPOINT\n\n'
        'This file contains complete scoped author arguments followed by the exact '
        'original target. Its final proof is incomplete. It is not a verified '
        'blueprint, and no native verifier has been invoked on the original target. '
        'The current controller owns fresh scoped submissions.\n\n'
    )
    ending = (
        '\n\n# Original target theorem — unresolved\n\n## statement\n\n'
        + original_statement()
        + '\n\n## proof\n\n'
        'No complete proof of alternative A or construction for alternative B '
        'has been obtained. Define the physical operator F_D as above; '
        'F_D delta_d is exactly the full original coefficient-one fixed-plane '
        'data. Therefore equality for a distinct pair is exactly '
        'delta_d in K(D1,D2). The full-class reduction above proves only that '
        'K is finite-dimensional. The exact actual-obstacle example refutes '
        'the attempted regularity strengthening, and the independent abstract '
        'countermodel refutes the proposed conservation-law strengthening.\n\n'
        '**First unproved implication:** for every distinct original admissible '
        'D1,D2, delta_d is absent from K(D1,D2). Neither that implication nor '
        'an actual obstacle realization of its failure is established. '
        'The extra-incidence standing-wave example is not substituted for the '
        'original target, and no simplicity or geometry assumption is imposed '
        'to close this gap. See NARROWED_ATTEMPT.md for the actual attempted '
        'repairs and PHYSICAL_RESPONSE.md for the exact original-physical '
        'resonance calculation.\n'
    )
    (R / 'blueprint.md').write_text(opening + proof + ending, encoding='utf-8')
    provenance = {
        'record_type': 'execution_provenance',
        'timestamp_utc': datetime.now(timezone.utc).isoformat(),
        'cwd': str(BASE),
        'problem_id': 'relay001/continuation_012',
        'RH_MODE': 'RETHLAS_ONLY',
        'model_required': 'gpt-6-astra',
        'reasoning_effort_required': 'ultra',
        'effective_backend': 'UNVERIFIED',
        'interpreter_used': sys.executable,
        'interpreter_version_observed': sys.version,
        'pdf_extractor_used': 'existing pdftotext found through Get-Command',
        'installs_or_upgrades': [],
        'external_paid_apis': [],
        'goal_or_git_or_control_mutations': [],
        'publication_or_merge': False,
        'additional_helpers': ['operator_countertest'],
        'native_verifier_invoked': False,
        'verification_status_file': rel(L / 'verification_status.json'),
        'input_sha256_at_freeze_assembly': sha(INPUT),
        'preliminary_judgment_recorded_before_retained_proof_access': True,
        'preliminary_judgment_timestamp_utc': '2026-09-09T05:03:39.026082+00:00',
        'exposure_order_file': rel(R / 'PUBLIC_SOURCES.md'),
        'allowed_write_roots': [rel(p) for p in [R, M, L, REF]],
        'source_and_script_checks_not_mathematical_verification': True,
    }
    (L / 'execution_provenance.json').write_text(
        json.dumps(provenance, indent=2), encoding='utf-8')
    print(json.dumps({'assembled': rel(R / 'blueprint.md'),
                      'original_statement_characters': len(original_statement())}))

def freeze():
    # The native runtime appends this log while tools execute. Freeze a prefix
    # snapshot and explicitly exclude the live file from immutable checksums.
    live_log = L / 'native.log'
    live_status = L / 'run_status.json'
    if live_log.exists():
        (L / 'native_snapshot_for_freeze.log').write_bytes(live_log.read_bytes())
    if live_status.exists():
        (L / 'run_status_snapshot_for_freeze.json').write_bytes(live_status.read_bytes())
    excluded = {R / 'FREEZE_MANIFEST.json', R / 'CHECKSUMS.sha256', live_log, live_status}
    files = [p for root in [R, M, L, REF] for p in root.rglob('*')
             if p.is_file() and p not in excluded]
    readonly = [INPUT, BASE / 'AGENTS.md']
    readonly += [BASE / '.agents/skills' / s / 'SKILL.md' for s in [
        'obtain-immediate-conclusions', 'search-math-results',
        'construct-counterexamples', 'propose-subgoal-decomposition-plans',
        'direct-proving', 'identify-key-failures']]
    all_paths = sorted(set(files + readonly), key=rel)
    manifest = {
        'kind': 'local_postcomparison_author_candidate_freeze',
        'timestamp_utc': datetime.now(timezone.utc).isoformat(),
        'terminal_verdict': 'CHECKPOINT',
        'original_target_resolved': False,
        'native_verifier_output_present': False,
        'not_a_blind_pre_reveal_claim': True,
        'stage': 'pre-controller-review; retained proof exposure explicitly logged',
        'live_log_policy': 'native.log and run_status.json are runtime-owned mutable files; their current bytes are frozen in named snapshot files instead',
        'files_sha256': {rel(p): sha(p) for p in all_paths},
        'excluded_mutable_or_self_referential_paths': [rel(p) for p in sorted(excluded)],
    }
    path = R / 'FREEZE_MANIFEST.json'
    path.write_text(json.dumps(manifest, indent=2), encoding='utf-8')
    checksum_paths = sorted(all_paths + [path], key=rel)
    (R / 'CHECKSUMS.sha256').write_text(
        ''.join(sha(p) + '  ' + rel(p) + '\n' for p in checksum_paths),
        encoding='utf-8')
    print(json.dumps({'frozen_files': len(checksum_paths),
                      'manifest_sha256': sha(path)}))

def check():
    bp = (R / 'blueprint.md').read_text(encoding='utf-8')
    last = bp.rsplit('# Original target theorem — unresolved\n', 1)[1]
    found = last.split('## statement\n\n', 1)[1].split('\n\n## proof', 1)[0]
    assert found == original_statement()
    assert not (R / 'blueprint_verified.md').exists()
    for name in ['RESULT.md', 'STATE_DELTA.json', 'DEPENDENCY_GRAPH.mmd',
                 'STATEMENT.md', 'PROOF.md', 'RESUME.md', 'PUBLIC_SOURCES.md',
                 'PHYSICAL_RESPONSE.md', 'NARROWED_ATTEMPT.md']:
        assert (R / name).is_file(), name
    count = 0
    for line in (R / 'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
        digest, name = line.split('  ', 1)
        p = (BASE / name).resolve()
        assert p.is_relative_to(BASE), name
        assert sha(p) == digest, name
        count += 1
    print(json.dumps({'exact_original_statement_match': True,
                      'verified_blueprint_absent': True,
                      'checksums_matched': count,
                      'mathematical_proof_verification': False}))

if __name__ == '__main__':
    {'assemble': assemble, 'freeze': freeze, 'check': check}[sys.argv[1]]()
