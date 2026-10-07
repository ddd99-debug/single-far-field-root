from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

root = Path.cwd().resolve()
lane = root / 'results/relay001/main/continuation_003'
assert lane.is_relative_to(root)
folders = ['layer_sign_v1', 'selfadjoint_operator', 'selfadjoint_operator_strong_v1', 'physical_atomic_v1', 'layer_sign_strong_v1']
rows = []
for name in folders:
    folder = lane / name
    request = json.loads((folder / 'verification_request.json').read_text(encoding='utf-8'))
    response = json.loads((folder / 'verification.json').read_text(encoding='utf-8'))
    raw = json.loads((folder / 'verification_raw.json').read_text(encoding='utf-8'))
    assert raw['structuredContent'] == response, name
    statement = (folder / 'statement.md').read_bytes().decode('utf-8')
    proof = (folder / 'blueprint.md').read_bytes().decode('utf-8')
    assert request == {'statement': statement, 'proof': proof}, name + ': input drift'
    assert response['statement'] == request['statement'], name + ': returned statement mismatch'
    report = response['verification_report']
    assert response['verdict'] == 'correct' and not report['critical_errors'] and not report['gaps'], name + ': repair required'
    verified = folder / 'blueprint_verified.md'
    if verified.exists():
        assert verified.read_bytes() == (folder / 'blueprint.md').read_bytes()
    else:
        verified.write_bytes((folder / 'blueprint.md').read_bytes())
    rows.append({'candidate': name, 'native_verdict': response['verdict'], 'critical_errors': len(report['critical_errors']), 'gaps': len(report['gaps']), 'statement_sha256': hashlib.sha256(statement.encode('utf-8')).hexdigest(), 'proof_sha256': hashlib.sha256(proof.encode('utf-8')).hexdigest(), 'scope': 'complete scoped theorem only; original target unresolved'})
    (folder / 'ROOT_VERIFICATION_STATUS.md').write_text('# Fresh native verification after candidate freeze\n\nThe exact statement.md and blueprint.md received native verdict `correct`, with zero critical errors and zero gaps. The unchanged structured report is verification.json; the raw tool response is verification_raw.json; verification_request.json preserves the complete submitted text. FINAL_AUDIT.json at the parent level checks byte identity with that request.\n\nThe blueprint_verified.md file is an exact copy of the frozen scoped proof, preserving the original candidate. Earlier helper or candidate records remain as pre-verification history. This is author-side verification evidence; it does not supply a final nonauthor audit or resolve the original fixed-plane-wave problem.\n', encoding='utf-8')

baseline = json.loads((lane / 'FROZEN_BASELINE.json').read_text(encoding='utf-8'))
changed = []
for item in baseline['files']:
    path = root / item['path']
    assert path.resolve().is_relative_to(root)
    if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != item['sha256']:
        changed.append(item['path'])
audit = {'time_utc': datetime.now(timezone.utc).isoformat(), 'prior_files_checked': len(baseline['files']), 'changed_or_missing_prior_files': changed, 'candidate_checks': rows, 'original_goal': 'UNRESOLVED', 'terminal_verdict': 'CHECKPOINT', 'note': 'Verified blueprint copies are exact copies of frozen scoped candidates; original candidate bytes remain preserved.'}
(lane / 'FINAL_AUDIT.json').write_text(json.dumps(audit, indent=2) + '\n', encoding='utf-8')
assert not changed, 'Frozen prior files changed'

original = (root / 'data/relay001/original.md').read_text(encoding='utf-8')
original_statement = original.split('## Independent research protocol')[0].split('\n', 1)[1].strip()
overview = '''# Continuation 003 research blueprint

RH_MODE=RETHLAS_ONLY. Original goal unresolved. This is an incomplete global research blueprint, not a submitted complete proof of the original alternatives.

## Complete scoped results

All five complete scoped candidates have actual native `correct` reports, with no critical errors or gaps. Each subdirectory preserves statement.md, blueprint.md, verification_request.json, verification_raw.json, verification.json, and an exact blueprint_verified.md copy. These are author-side verification records, not final nonauthor audit or original-goal completion.

- layer_sign_v1: exact physical whole-interior layer cancellation and boundary eigenfunction gauge; exact indefinite nonradiating surface-source form and failed physical sphere boundary conditions.
- selfadjoint_operator: the known time-reversal incidence is the conjugate physical total field; the specified data operation closes in two dimensions, with an explicit reciprocal-unitary analytic countertest.
- selfadjoint_operator_strong_v1: entire reciprocal-unitary operators with negative real forms and exactly the mandatory two-dimensional distributional common-input space; no common nonzero L² density.
- physical_atomic_v1: actual analytic smooth obstacles with a common finite atomic standing-wave input and exactly zero scattering; a counterexample to generic input-kernel regularization, with a changed incidence.
- layer_sign_strong_v1: a swapped two-cluster construction preserves exact common data and both full complex scalar self-energy identities with positive difference energy; at least one complete physical boundary condition fails.

ACTUAL_ATTEMPTS.md preserves the tested implications and the unsuccessful infinite-mode boundary repair. PHYSICAL_DIAGNOSTIC.md records reuse of the earlier discrepancy-domain test to reject the first abstract model as physical. No source audit or staged correct report is silently promoted to a global premise.

# theorem original-fixed-incidence-target

## statement

''' + original_statement + '''

## proof

Unresolved. No complete proof of alternative A or exact pair meeting alternative B has been assembled.

The first open arrow is the exact physical source condition: for smooth admissible D_j and their physical densities ρ_j, whole-interior cancellation p_d+S_{∂D_j}ρ_j=0 in D_j and equality F_{∂D_1}ρ_1=F_{∂D_2}ρ_2 must either force D_1=D_2 or be realized by an exact distinct pair. The new operator and source countertests do not decide this condition for the single prescribed coefficient-one plane wave.
'''
(lane / 'blueprint.md').write_text(overview, encoding='utf-8')

first_arrow = 'For the prescribed p_d, smooth physical densities with p_d+S_boundary(D_j) rho_j=0 throughout D_j and equal full complex far fields force D_1=D_2, or can be exactly realized by a distinct admissible pair.'
delta = {'problem_id': 'relay001/main', 'continuation': '003', 'RH_MODE': 'RETHLAS_ONLY', 'history_visibility': 'original input, explicitly staged references, and saved native memory', 'model_policy': 'existing gpt-6-astra / ultra for every mathematical role', 'terminal_verdict': 'CHECKPOINT', 'original_goal': 'UNRESOLVED', 'original_target_changed': False, 'scoped_native_correct': rows, 'first_open_arrow': first_arrow, 'prior_files_checked_unchanged': len(baseline['files']), 'new_results_scope': 'results/relay001/main/continuation_003/', 'native_memory': 'memory/relay001/main via MCP append/search/branch tools', 'installs_or_upgrades': False, 'B_or_external_workspace_work': False, 'control_or_branch_edits': False, 'publication_or_goal_status_changes': False, 'final_nonauthor_audit': False, 'global_verified_blueprint_created': False}
(lane / 'STATE_DELTA.json').write_text(json.dumps(delta, indent=2) + '\n', encoding='utf-8')

result = '''# Continuation 003 result

CHECKPOINT

The original full fixed-plane-wave uniqueness or exact physical counterexample goal remains unresolved. This continuation completed sustained source-form, operator and physical-realization tests. Five complete scoped candidates received fresh native `correct` verdicts, each with zero critical errors and zero gaps. These are author-side reports, not final nonauthor certification of the original problem.

## New mathematical results

1. **The full complex scalar source condition does not supply the desired sign.** The physical density is identified by whole-interior cancellation, with the interior-eigenfunction gauge stated exactly. Actual outgoing layers on smooth sphere systems give an indefinite nonradiating source form. A stronger swapped two-cluster construction also enforces both complete complex identities Q_j=-4π overline(A(d)), with the original coefficient-one plane wave and exact common nonzero data, while its compact difference energy is strictly positive. Its proof shows that at least one complete physical boundary condition fails. Complete inputs and actual reports: layer_sign_v1/ and layer_sign_strong_v1/.

2. **Reciprocity and unitarity do not create extra common incident data.** The precisely known time-reversed incidence gives the conjugate physical total field. The specified data operation closes in a two-dimensional distributional space. After the first rank-one operator model failed a physical finite-kernel diagnostic, a stronger entire-kernel Cayley construction was completed: both operators are compact, normal, injective, have dense range and strictly negative real forms, but their common-input distributional kernel is exactly the mandatory two-dimensional span and contains no nonzero L² density. These are abstract operators with no asserted obstacle realization. Complete inputs and actual reports: selfadjoint_operator/ and selfadjoint_operator_strong_v1/.

3. **Generic regularization of physical common-input kernels is false.** A finite cosine sum with rational directions has an exact analytic nodal sphere and a distant periodic translated copy. Both are actual admissible obstacles with identically zero scattering for that finite standing-wave input. Its angular density is finite atomic, not L². This tests the complete physical boundary condition, but the incidence is explicitly different from the original single plane wave. Complete inputs, independent hostile review and actual report: physical_atomic_v1/.

## Actual failures and limitations

ACTUAL_ATTEMPTS.md preserves each proposed implication and its countertest, including the unsuccessful finite or H¹-convergent modal repair of the first sphere construction. PHYSICAL_DIAGNOSTIC.md reuses the earlier bounded-discrepancy mechanism to test the first operator model; that old phase/spectral mechanism is not presented as a new result. The positive-operator seed was replaced by negative operators and the weaker scalar layer test was strengthened to complete complex self-energy matching. No rejected mathematical route is erased, and every submitted candidate remains frozen.

The five native reports are scoped. No complete original proof or exact original-incidence physical pair has been produced. There is no global blueprint_verified.md in this continuation. The per-candidate verified copies are byte-identical scoped proofs only. The incomplete global blueprint reproduces the entire original mathematical target at its final theorem section.

## First open arrow

''' + first_arrow + '''

The scalar and operator constraints established here do not replace that whole-interior/pointwise physical condition.

## Reproducibility and preservation

Each candidate preserves statement.md, blueprint.md, the exact verification_request.json, raw verification_raw.json, unchanged verification.json, and an exact blueprint_verified.md copy. The first operator construction also has source code and its actual exact Gaussian-rational audit log: all ten finite-matrix checks passed. Other mathematical constructions are symbolic, with explicit convergence or strict-inequality proofs, and assert no numerical certificates.

FINAL_AUDIT.json checks all five frozen proof requests, the raw/structured report identity, and all ''' + str(len(baseline['files'])) + ''' prior input/result/source hashes. No prior file changed. CHECKSUMS.sha256 covers this entire new result tree; subdirectories have their own manifests. Native memory contains the proof records, real verification responses, counterexamples, failed paths and branch updates. Existing Astra/ultra roles and installed tools were used; no installation, upgrade, B-side work, external-workspace inspection, control/branch modification, publication or Goal status manipulation occurred. No formalization was claimed or needed for a complete original proof, since none emerged.
'''
(lane / 'RESULT.md').write_text(result, encoding='utf-8')

resume = '''# Resume relay001/main after continuation 003

CHECKPOINT. Original goal unresolved. RH_MODE=RETHLAS_ONLY; history visibility remains the explicitly authorized staged context and native memory. This is the same A lead, not a new onboarding or source-order checkpoint.

Read RESULT.md and FINAL_AUDIT.json first. Five complete scoped proofs have fresh native correct reports with empty error/gap lists. Prefer the strengthened layer_sign_strong_v1 and selfadjoint_operator_strong_v1 results while preserving their earlier versions and the independent physical_atomic_v1 countertest.

The source sign test now respects boundary-only Helmholtz sources, admissible two-ball-union geometry, original coefficient-one incidence, exact common data, and both full complex scalar self-energy conditions. It still fails simultaneous full physical boundary cancellation. The operator test now has exactly two distributional common inputs and no L² common input, so its earlier infinite-dimensional equality-kernel loophole has been removed. Generic distributional regularity is separately false on actual analytic obstacles for a finite standing-wave input.

The first open arrow is:

''' + first_arrow + '''

Any substantive next attempt must address the physical pointwise cancellation for that single incident wave. The current scoped results do not establish actual finite-dimensionality of the original equal-data obstacle family, exclude a remaining pair, or realize an original pair. The controller-side physical-vortex and union/intersection researchers were not contacted; their outputs are not assumed. No new authorization, runtime replacement or publication action is requested by this checkpoint.

Preserve all current frozen candidate and actual verifier bytes. The incomplete global blueprint.md contains the original target at the end. No global verified proof exists. Consult append-only memory for the full failure synthesis and candidate provenance.
'''
(lane / 'RESUME.md').write_text(resume, encoding='utf-8')

# Preserve a helper's pre-root manifest before extending its current-lane archive.
for name in folders:
    folder = lane / name
    manifest = folder / 'CHECKSUMS.sha256'
    frozen_manifest = folder / 'CHECKSUMS.pre_root.sha256'
    if manifest.exists() and not frozen_manifest.exists():
        frozen_manifest.write_bytes(manifest.read_bytes())
    files = sorted(p for p in folder.rglob('*') if p.is_file() and p != manifest)
    manifest.write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest() + '  ' + p.relative_to(folder).as_posix() + '\n' for p in files), encoding='utf-8')

manifest = lane / 'CHECKSUMS.sha256'
files = sorted(p for p in lane.rglob('*') if p.is_file() and p != manifest)
manifest.write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest() + '  ' + p.relative_to(lane).as_posix() + '\n' for p in files), encoding='utf-8')
print(json.dumps({'terminal_verdict': 'CHECKPOINT', 'scoped_correct_candidates': len(rows), 'prior_files_unchanged': len(baseline['files']), 'manifest_files': len(files)}))
