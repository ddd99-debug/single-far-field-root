"""Build the private audit packet from persisted native verifier records."""
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
MEMORY = HERE.parents[1] / 'memory' / HERE.name

def write_new(name, text):
    with (HERE / name).open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(text)

def entries(channel):
    return [json.loads(line) for line in (MEMORY / (channel + '.jsonl')).read_text(encoding='utf-8').splitlines() if line.strip()]

def main():
    payload = json.loads((HERE / 'verification.json').read_text(encoding='utf-8'))
    assert payload['verdict'] == 'correct'
    assert payload['verification_report']['critical_errors'] == []
    assert payload['verification_report']['gaps'] == []
    assert payload['repair_hints'] == ''
    checks = [item['record'] for item in entries('statement_checks')]
    refs = [item['record'] for item in entries('reference_checks')]
    assert len(checks) == 13 and len(refs) == 2
    assert not entries('failed_checks')
    details = ['# Fresh sequential mathematical audit\n',
               'RH_MODE = AUDIT_RH. Visibility: current frozen task packet only; no previous candidate or verdict is a premise. All mathematical roles used the configured gpt-6-astra / ultra pair.\n',
               'The following deductions were individually checked against the supplied argument. Expansions explain the invoked steps; they do not amend the frozen proof.\n']
    for record in checks:
        details.append('\n## ' + record['location'] + '\n')
        for index, step in enumerate(record['deductions'], 1):
            details.append(f'{index}. {step}\n')
        details.append('\nCritical errors: none. Gaps: none.\n')
    details.append('\n## Reference audit\n\nNo external-paper theorem is cited by the submitted proof. The required arXiv-first citation lookup therefore has no cited target. The elementary foundations were checked in their actual domains and conventions.\n')
    details.append('\nA verifier-only primary-source check also corroborated the harmonic foundation: on the unit sphere, degree-wise derivative estimates are polynomial and smooth harmonic coefficients decay faster than every power. Their combination gives convergence in every smooth seminorm. See [R. T. Seeley, Spherical Harmonics, Theorems 4–5, pp. 119–121](https://www.karlin.mff.cuni.cz/~kaplicky/pages/pages/2011z/Se1966.pdf). This corroboration adds no premise to the frozen proof.\n')
    details.append('\n## Independent review\n\nA separate gpt-6-astra / ultra reviewer read Sections 1–9 and RESUME.md in order, independently reconstructed the dependencies, and reported no errors or gaps. In particular it supplied the same X!=0 polynomial-division and global A_YY identity check for Section 9. Root inspected the reasoning rather than treating the reviewer conclusion as evidence by itself. The reviewer did not run the computations or control the final native verdict.\n')
    write_new('AUDIT_DETAILS.md', ''.join(details))
    write_new('RESULT.md', '''# M82 fresh verification result

Terminal verdict: PROVED

Native JSON verdict: correct. This is acceptance of the exact restricted statement and the limited Section 9 identities, not a decision on the original inverse obstacle problem.

RH_MODE = AUDIT_RH. Allowed history: the current complete task packet, explicitly identified frozen author files for read-only byte verification, and verifier runtime instructions. No previous candidate, model summary or verdict is a premise. The primary verifier and its independent mathematical reviewer used gpt-6-astra / ultra.

## Theorem and hypotheses

For every real k>0, an entire Helmholtz wave in physical orthonormal X,Y,z coordinates with W_YY=0 and zero trace on any nonempty real open patch of z=2XY is uniquely c(z-2XY)Phi_k(X^2+z^2), c=W_z(0). All complex c, including zero, are covered. Its exact D'(S^2) spectrum is the stated G_{k,c}; the kernel under omega_Y^2 g=0 is precisely this complex line. Nonzero spectra have full-circle support, angular normal order one, sphere-normal order zero, and are not measures. The strict positive cap intersects this kernel only at zero.

All real zeros and their regularity are correctly classified. Independently of Helmholtz or the saddle trace, a nonzero entire W with W_YY=0 cannot vanish on the whole boundary of a nonempty bounded real open set, without smoothness or connectedness assumptions.

## Dependencies and proof evidence

The proof uses exact product differentiation, entire identity and division, rotation-invariant Taylor coefficients, Cauchy convergence, the convergent scalar recurrence, exact disk moments and boundary distribution signs, smooth distributional Fourier injectivity, a finite-order cap estimate, regular ODE uniqueness and an affine line-section contradiction. Every section was checked in order. AUDIT_DETAILS.md records every checked deduction. No numerical evidence or helper agreement is used as a substitute for these arguments.

The Section 9 quotient is globally entire by the Section 2 graph division. Polynomial degree in Y for X!=0 gives A_YY=0 there, and the entire identity extends this to X=0. The displayed general coefficient formula and all three m=1 RESUME equations are valid. The cubic-annihilator solution problem is not solved here.

## Computation and reproducibility

The original 13-row manifest matched every supplied hash and the exact file set. A byte-preserved copy is in frozen_input. The copied freeze script passed its read-only --check. Source copies in exact_replay ran once with the explicitly permitted installed Python, assertions enabled, no packages installed, and no network or model calls by the check scripts.

The replay passed 45 truncations with deliberately nonzero residuals, 270 exact polynomial assertions, 8775 angular coefficients, 273 disk moments and five next-system coefficient cases. Exit code was 0, stderr empty, and the 1895-byte output matches the author's CHECKS.json exactly. REPRODUCTION.json and raw log/run files preserve the evidence. Source and original manifest bytes were unchanged after replay.

To reproduce without overwriting this packet, make a new directory inside the authorized verification workspace, copy exact_replay/check_saddle.py and exact_replay/run_checks.py into it, then execute the latter with C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe -B. The scripts refuse existing output paths. No installation is required. audit_replay.py records the complete original verifier procedure but deliberately refuses reuse of its existing output directories.

## Scope and first open arrow

There is no unproved or false line within the accepted assertions. The first explicit open arrow beyond them is: the displayed m=1 coupled entire quotient system -> a classification of its solutions with the relevant angular spectral support. The present audit does not claim that classification or unrestricted strict-cap saddle injectivity.

The nonzero spectrum is not strict-cap, is not a measure and supplies no complete bounded zero wall. No physical total field, second obstacle, outgoing condition or equal-far-field pair has been constructed. The original inverse obstacle problem remains unresolved. No control files, Git branches, Device B state or Goal status were modified.
''')
    delta = {
        'run_id': HERE.name, 'RH_MODE': 'AUDIT_RH',
        'request_identifier': 'M82_exact_saddle_affine_classification_and_whole_wall_exclusion',
        'frozen_author_identifier': 'M82_saddle_second_transverse_annihilator_classification',
        'terminal_verdict': 'PROVED', 'native_verdict': payload['verdict'],
        'scope': 'Exact supplied four statement groups and limited Section 9 assertions only',
        'statement_sha256': '75fc142cfc8f8645a643e7fe9dde721abcb738d80e901eda0b4c6d38dbde333f',
        'proof_sha256': 'c75dedbecac06714f676b521999ea658eb32c789bf71fc25d12249fc25e2be6d',
        'canonical_state_modified': False, 'canonical_claim_promotion': False,
        'git_modified': False, 'goal_modified': False, 'device_b_modified': False,
        'original_packet_modified': False, 'original_problem_solved': False,
        'first_unproved_line_within_scope': None,
        'first_open_arrow_beyond_scope': 'm=1 coupled entire quotient system -> solution classification with angular spectral support',
        'evidence': ['verification.json', 'AUDIT_DETAILS.md', 'REPRODUCTION.json', 'exact_replay/RUN_RECORD.json'],
        'errors': [], 'gaps': []}
    write_new('STATE_DELTA.json', json.dumps(delta, ensure_ascii=False, indent=2) + '\n')
    write_new('DEPENDENCY_GRAPH.mmd', '''flowchart TD
  H[Entire Helmholtz wave, W_YY=0, real saddle trace] --> D[Section 2 global division W=Q A with A independent of Y]
  C[Section 1 physical metric and exact quotient PDE] --> R[Section 3 rotation invariance and entire radial F]
  D --> R
  R --> O[Convergent recurrence: A=c Phi_k]
  O --> K[Complete entire-wave classification]
  M[Section 4 exact disk moments] --> G[Section 5 intrinsic angular functional and exact Fourier signs]
  G --> S[Section 6 support, order, non-measure and annihilator]
  F[Smooth harmonic completeness and compact distribution injectivity] --> AK[Complete angular kernel]
  K --> AK
  G --> AK
  S --> CAP[Section 7 strict-cap exclusion in second annihilator class]
  AK --> CAP
  E[Finite-order cap decay and imaginary-axis growth] --> CAP
  O --> Z[Section 8 simple positive zeros and full regularity classification]
  L[Entire W_YY=0 and affine line section] --> WALL[No complete bounded zero boundary]
  D2[Section 2 general monic entire graph division] --> N[Section 9 quadratic W gives entire affine quotient]
  N --> EQ[Equation 15 and m=1 coupled equations]
  P[General quotient product rule] --> EQ
  EQ -. first open arrow .-> OPEN[Classify m=1 solutions with angular spectral support]
  TEST[Private finite exact replay] -. corroborates coefficients only .-> C
  TEST -. corroborates moments and signs only .-> G
  TEST -. checks five instances only .-> EQ
  CAP --> SCOPE[Restricted theorem accepted; original inverse problem unresolved]
  Z --> SCOPE
  WALL --> SCOPE
''')
    evidence = HERE / 'native_memory_snapshot'
    evidence.mkdir(exist_ok=False)
    for name in ['meta.json', 'statement_checks.jsonl', 'reference_checks.jsonl',
                 'verification_reports.jsonl', 'failed_checks.jsonl', 'events.jsonl']:
        with (evidence / name).open('xb') as stream:
            stream.write((MEMORY / name).read_bytes())
    manifest = HERE / 'CHECKSUMS.sha256'
    paths = sorted(p for p in HERE.rglob('*') if p.is_file() and p != manifest)
    raw = ''.join(hashlib.sha256(p.read_bytes()).hexdigest() + '  ' + p.relative_to(HERE).as_posix() + '\n' for p in paths)
    write_new('CHECKSUMS.sha256', raw)
    for line in raw.splitlines():
        wanted, name = line.split('  ', 1)
        assert hashlib.sha256((HERE / name).read_bytes()).hexdigest() == wanted
    print(json.dumps({'files_hashed': len(paths), 'verdict': payload['verdict'],
                      'statement_records': len(checks),
                      'individual_deduction_checks': sum(len(r['deductions']) for r in checks),
                      'manifest_verified': True, 'verification_written': str(HERE / 'verification.json')}))

if __name__ == '__main__':
    main()
