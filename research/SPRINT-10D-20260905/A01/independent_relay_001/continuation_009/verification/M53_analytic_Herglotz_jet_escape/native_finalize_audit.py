"""Assemble the scoped audit packet from persisted checks and native output JSON.

Uses only the standard library. Does not alter the supplied proof, canonical
state, Git, or Goal status. The native MCP writer creates verification.json.
"""
from pathlib import Path
import hashlib
import json
import shutil

out = Path(__file__).resolve().parent
workspace = out.parent.parent
run_id = out.name
memory = workspace / 'memory' / run_id

def records(channel):
    return [json.loads(line).get('record', {}) for line in (memory / (channel + '.jsonl')).read_text(encoding='utf-8').splitlines() if line.strip()]

statement_checks = records('statement_checks')
reference_checks = records('reference_checks')
failed_checks = records('failed_checks')
payload = json.loads((out / 'verification.json').read_text(encoding='utf-8'))
errors, gaps = [], []
for record in statement_checks + reference_checks + failed_checks:
    errors.extend(record.get('critical_errors', []))
    gaps.extend(record.get('gaps', []))
    if record.get('critical_error'):
        errors.append(record['critical_error'])
assert not errors and not gaps
assert payload['verdict'] == 'correct'
assert payload['verification_report']['critical_errors'] == []
assert payload['verification_report']['gaps'] == []
assert payload['repair_hints'] == ''

for name in ('meta.json', 'statement_checks.jsonl', 'reference_checks.jsonl', 'failed_checks.jsonl', 'events.jsonl', 'verification_reports.jsonl'):
    shutil.copyfile(memory / name, out / name)

parts = [
    '# Independent verification of the analytic incident-curve theorem',
    '',
    'Run: ' + run_id + '. RH_MODE = AUDIT_RH. Mathematical roles: gpt-6-astra / ultra.',
    '',
    'Allowed history: the current user-supplied statement and complete carrying proof packet, the verification contract and skills, and primary references retrieved for this audit. Previous verdicts, consensus, and numerical residuals are not mathematical premises.',
    '',
    'The declared completion condition is to check the statement and all carrying proof dependencies, persist all findings, replay the finite certificate, and successfully write the strict native verification JSON. This packet records that completed audit.',
    '',
    '## Theorem and hypotheses',
    '',
    json.loads((memory / 'meta.json').read_text(encoding='utf-8'))['statement'],
    '',
    'The spherical-harmonic basis is orthonormal and complex; all distribution pairings use the stated complex-linear convention. Spatial complex norms use the Hermitian Euclidean norm, while z dot z and z dot omega are bilinear. Limits and O estimates are in each fixed seminorm, with constants permitted to depend on that seminorm.',
    '',
    '## Audit conclusion',
    '',
    payload['verification_report']['summary'],
    '',
    'First unproved or false line in the theorem and its carrying dependencies: none identified. There is no first open arrow within this declared verification task.',
    '',
    '## Dependency boundary',
    '',
    'The analytic construction depends on the regular-wave factorial estimate, scalar damping, the directly supplied Fourier-distribution theorem, and the explicit complex-direction plane wave. The physical application additionally depends on the M33 first-order construction and finite/infinite inverse, the M47 second-order construction, the positive-Hankel all-degree sign proof, the complete normalized J/U limits, and the fixed-domain/collar/curved-right-hand-side proofs.',
    '',
    'The M39 paired-block equivalence is not needed for the curved incident construction. M45 reflected-sector and conditional Watson claims are not used. The actual M47 v2 is not assumed or concluded to be non-tempered. These exclusions follow the explicit submission boundary and do not narrow the submitted analytic theorem.',
    '',
    'The finite certificate was independently replayed with the permitted installed interpreter. All JSON fields match both supplied certificates, including all 128 inverse row-sum enclosures. Its PASS is used only together with the independently checked all-tail Neumann estimate. The complete theorem is not inferred from that finite computation alone.',
    '',
    '## Sequential statement and dependency checks',
    '',
]
for index, record in enumerate(statement_checks, 1):
    parts += ['### ' + str(index) + '. ' + record.get('location', 'Audit check'), '']
    for deduction in record.get('deductions', []):
        parts += ['- ' + deduction]
    if record.get('deductions'):
        parts += ['']
    for key in ('details', 'check', 'reasoning', 'notes'):
        if record.get(key):
            parts += [str(record[key]), '']
    parts += ['Critical errors: none. Gaps: none.', '']

parts += ['## External references and contextual checks', '']
for record in reference_checks:
    parts += ['### ' + record['location'], '', record['context_expansion'], '']
    urls = record.get('sources', []) or [record.get('source')]
    for url in urls:
        if url:
            parts += ['- [Primary source](' + url + ')']
    parts += ['', 'The theorem-search queries and returned records are preserved in reference_checks.jsonl. Nonmatching search results were not accepted as evidence.', '']

parts += [
    '## Scope limitations',
    '',
    'Acceptance concerns the stated analytic field curve, its pointwise real-parameter distribution-Herglotz membership, its escaping second jet when the stated extra hypothesis holds, the unconditional explicit example, and local auxiliary two-obstacle agreement to order two. It does not establish exact equality at a nonzero parameter, continuation or admissibility of graphs at parameter one, or a counterexample or proof for fixed-plane obstacle uniqueness. The original global target remains unresolved.',
    '',
    'No formal proof assistant was used in this audit; no Lean or axiom-checking claim is made. This is an independently reconstructed mathematical audit with one replayed directed-ball arithmetic subcertificate.',
    '',
    '## Reproduction',
    '',
    'From the verification workspace, run the supplied certificate with the installed interpreter and a fresh destination:',
    '',
    '```powershell',
    "& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/" + run_id + "/certificate_audit/certify_complex_dipole.py' --output 'results/" + run_id + "/certificate_audit/reproduced_certificate.json'",
    '```',
    '',
    'The exact copied source, both supplied certificates, fresh_certificate.json, comparison.json and replay.log are in certificate_audit/. Mathematical primary PDFs, rendered inspected pages, retrieval hashes and the read-only retrieval script are in references/. The run-level JSONL files preserve the statement, reference, event and report records. CHECKSUMS.sha256 covers the output packet except itself.',
    '',
    'No package, interpreter or runtime was installed or replaced. No B workspace, frozen source, branch, publication, control state or Goal status was modified.',
    '',
    'Terminal verdict: PROVED',
    '',
    'This verdict is scoped to the submitted theorem as audited above. The machine verifier uses the required binary verdict correct in verification.json.',
    '',
]
(out / 'RESULT.md').write_text('\n'.join(parts), encoding='utf-8')

delta = {
    'run_id': run_id,
    'RH_MODE': 'AUDIT_RH',
    'model': 'gpt-6-astra',
    'reasoning_effort': 'ultra',
    'operation': 'isolated proof verification only',
    'terminal_verdict': 'PROVED',
    'verification_verdict': 'correct',
    'scope': 'Submitted analytic incident-curve theorem and local M47 scattering application under their exact hypotheses',
    'critical_errors': [],
    'gaps': [],
    'first_unproved_or_false_line': None,
    'first_open_arrow_in_this_task': None,
    'canonical_mutations': [],
    'claim_promotions_applied': [],
    'original_global_target_status': 'UNRESOLVED',
    'done_when_met': True,
    'statement_check_count': len(statement_checks),
    'reference_check_count': len(reference_checks),
    'certificate_replay': 'certificate_audit/fresh_certificate.json',
    'reproduction_evidence': 'certificate_audit/comparison.json',
    'verification_output': 'verification.json',
}
(out / 'STATE_DELTA.json').write_text(json.dumps(delta, indent=2) + '\n', encoding='utf-8')
(out / 'DEPENDENCY_GRAPH.mmd').write_text('''flowchart TD
  H[Exact k, geometric coefficients, distribution endpoints] --> R[Solid harmonics and factorial regular-wave estimate]
  R --> N[Normal convergence on strip times C3]
  D[l log l damping] --> N
  N --> A[Holomorphic field curve and exact jets/endpoints]
  D --> S[Smooth sphere densities for nonzero real parameters]
  S --> A
  F[Fourier support plus gT=0 eliminates normal derivatives] --> T[Distribution representation and strong-topology continuity]
  T --> O[Density derivative and finite-order bound obstruction]
  A --> O
  E[Complex-direction plane wave and geometric expansion] --> O
  R --> Y[Finite-wave approximation and dyadic flat interpolation]
  C[Fresh 768-bit finite certificate] --> Q[Full M33 inverse with analytic infinite-tail bound]
  Q --> X[Canonical first-order field and A1 X,Y]
  X --> L[Complete quadratic load and flux compatibility]
  L --> P[Global real correction and 4/5 projection]
  B[Positive Hankel polynomial and complete J/U limits] --> V[All-degree determinants and Cramer bounds]
  P --> V
  V --> Z[Entire v2 and common outgoing second coefficient]
  B --> U[Exact DtN inverse and bounded Poisson collar extension]
  U --> G[Actual moving-domain coefficients and strong Taylor remainder]
  K[Curved incident RHS including nonzero cubic remainder] --> G
  Z --> G
  G --> M[Both polynomial paths have actual far-field O epsilon cubed]
  U --> W[Uniform C1 incident to Cm far-field bound]
  A --> J[Analytic I minus polynomial J is O epsilon fourth]
  M --> I[Analytic incident preserves local far-field O epsilon cubed]
  W --> I
  J --> I
  O --> Final[Submitted scoped theorem]
  I --> Final
''', encoding='utf-8')

paths = sorted(p for p in out.rglob('*') if p.is_file() and p != out / 'CHECKSUMS.sha256')
checksums = [(hashlib.sha256(p.read_bytes()).hexdigest(), p.relative_to(out).as_posix()) for p in paths]
(out / 'CHECKSUMS.sha256').write_text(''.join(digest + '  ' + name + '\n' for digest, name in checksums), encoding='utf-8')
assert all(hashlib.sha256((out / name).read_bytes()).hexdigest() == digest for digest, name in checksums)
print(json.dumps({'run_id': run_id, 'verification_verdict': payload['verdict'], 'statement_checks': len(statement_checks), 'reference_checks': len(reference_checks), 'critical_errors': len(errors), 'gaps': len(gaps), 'files_hashed_and_verified': len(checksums)}, indent=2))
