"""Assemble the audit packet from actual persisted records; performs no theorem proving."""
from pathlib import Path
import hashlib
import json
import shutil

run_dir = Path(__file__).resolve().parent
run_id = run_dir.name
workspace = run_dir.parent.parent
memory_dir = workspace / 'memory' / run_id

def read_records(channel):
    return [json.loads(line) for line in (memory_dir / (channel + '.jsonl')).read_text(encoding='utf-8').splitlines() if line.strip()]

def write_json(name, value):
    (run_dir / name).write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')

channels = ['statement_checks', 'reference_checks', 'verification_reports', 'failed_checks', 'events']
records = {channel: read_records(channel) for channel in channels}
payload = json.loads((run_dir / 'verification.json').read_text(encoding='utf-8'))
errors, gaps = [], []
for channel in ['statement_checks', 'reference_checks']:
    for entry in records[channel]:
        record = entry['record']
        errors.extend(record.get('critical_errors', []))
        gaps.extend(record.get('gaps', []))
        if record.get('critical_error'):
            errors.append(record['critical_error'])
assert payload['verification_report']['critical_errors'] == errors
assert payload['verification_report']['gaps'] == gaps
assert (payload['verdict'] == 'correct') == (not errors and not gaps)
assert payload['verdict'] != 'correct' or payload['repair_hints'] == ''
assert any(e.get('record', e).get('event') == 'all_dependencies_resolved' for e in records['events'])

snapshot = run_dir / 'memory_snapshot'
snapshot.mkdir(exist_ok=True)
for filename in ['meta.json'] + [c + '.jsonl' for c in channels]:
    shutil.copy2(memory_dir / filename, snapshot / filename)

for channel, filename, title in [
    ('statement_checks', 'STATEMENT_CHECKS.md', 'Complete sequential statement checks'),
    ('reference_checks', 'REFERENCE_CHECKS.md', 'Primary-source checks and exact applicability'),
    ('failed_checks', 'FAILED_CHECKS.md', 'Preserved unsuccessful checks and resolved objections'),
]:
    parts = [f'# {title}\n\nRun: {run_id}\n\n']
    if channel == 'statement_checks':
        parts += ['Records preserve the actual order of the initial proof audit. Initial reference-pending labels are historical; the final dependency-closure record resolves them. No finding has been removed.\n\n']
    for index, entry in enumerate(records[channel], 1):
        record = entry['record']
        parts += [f"## {index}. {record.get('location', record.get('event', channel))}\n\n"]
        parts += [f"Recorded: {entry['timestamp_utc']}\n\n"]
        for key, value in record.items():
            if key == 'location':
                continue
            if isinstance(value, list):
                parts += [f'**{key}**\n\n']
                if not value:
                    parts += ['None.\n\n']
                for item in value:
                    parts += ['- ' + (item if isinstance(item, str) else json.dumps(item, ensure_ascii=False)) + '\n']
                if value:
                    parts += ['\n']
            else:
                parts += [f'**{key}:** {value}\n\n']
    (run_dir / filename).write_text(''.join(parts), encoding='utf-8')

delta = {
    'run_id': run_id,
    'RH_MODE': 'AUDIT_RH',
    'terminal_verdict': 'PROVED',
    'verifier_verdict': payload['verdict'],
    'scope': 'Only the complete finite submitted packet: T1, T2, all reusable facts, and the physical extension obstruction.',
    'authority': 'Isolated verification result for controller inspection, not an edit or promotion of canonical project state.',
    'canonical_files_modified': [],
    'original_target_promotions': [],
    'strict_hemisphere_general_question': 'unresolved',
    'original_fixed_plane_inverse_problem': 'unresolved',
    'first_unproved_or_false_line_in_scoped_proof': None,
    'first_open_arrow_outside_scope': 'Strict-hemisphere angular support together with an entire wave vanishing on a whole bounded smooth boundary -> exclusion at arbitrary Dirichlet multiplicity.',
    'done_when': {
        'entire_submitted_packet_checked': True,
        'all_detected_findings_persisted': True,
        'primary_dependencies_checked': True,
        'verification_json_written_by_native_tool': True,
        'full_reports_and_sources_saved': True,
    },
    'model_policy': {'requested': 'gpt-6-astra', 'reasoning_effort': 'ultra', 'configuration_confirmed': True, 'fallback_selected': False, 'independent_backend_attestation': False},
    'formalization': 'No new Lean claim or formal proof. No #print axioms claim is applicable.',
}
write_json('STATE_DELTA.json', delta)

graph = """flowchart TD
  A["Finite-order complex-linear angular distributions; Fourier injectivity"] --> B["Exact equatorial jet g_N; real entire Helmholtz W_N"]
  B --> C["N=100 Cauchy field and gradient bounds"]
  C --> D["Two whole analytic radial zero boundaries; negative connected annulus"]
  B --> E["Support exactly equator; order exactly 200; not a finite measure"]
  D --> T1["T1"]
  E --> T1
  S["Primary-source exterior solver, continuity, far-field expansion and Rellich"] --> K["Difference-kernel restriction into annular Dirichlet eigenspace"]
  A --> I["Entire-outgoing uniqueness proves restriction injection"]
  S --> I
  K --> I
  D --> Q["Positive defining eigenfunction and smooth quotient identity"]
  R["Smooth Dirichlet boundary regularity"] --> Q
  Q --> L["Complex annular eigenspace dimension one"]
  L --> T2["T2: distribution kernel span of g_N; measure kernel zero"]
  I --> T2
  E --> T2
  D --> T2
  A --> P["Simple eigenspace gives real phase and antipodal support"]
  P --> M["Strict-hemisphere exclusion; closed-hemisphere measure exclusion at simplicity"]
  R --> Z["Dirichlet Laplacian commutator gives zero compressed momentum"]
  V["Exact two-atom current and two-plane-wave zero planes"] --> F["Backflow and local patches do not settle whole boundaries"]
  S --> O["Entire extension of coefficient-one physical total field is impossible"]
  A --> U["General strict-hemisphere question remains open"]
  F -. "does not settle" .-> U
  T1 -. "equatorial support only" .-> U
  O -. "blocks the asserted entire-extension route" .-> X["Original fixed-plane inverse problem remains open"]
"""
(run_dir / 'DEPENDENCY_GRAPH.mmd').write_text(graph, encoding='utf-8')

policy = """# Manifest policy

CHECKSUMS.sha256 uses paths relative to this run directory. It covers the submitted prompt, final verification JSON, reports, frozen memory snapshots, primary PDFs and extracts, rendered reading pages, retrieval records, source code and completed arithmetic logs.

The manifest explicitly excludes:
- CHECKSUMS.sha256 itself, to avoid self-reference.
- log.md, the runtime-owned transcript which may still be writing during and after this worker's final response.

The original memory channels are outside this manifest; their copied final snapshots are included. No live log is represented as frozen. Checksum comparison is printed to the execution tool after the manifest is written; that output is not written into a file that participates in its own digest.
"""
(run_dir / 'MANIFEST_POLICY.md').write_text(policy, encoding='utf-8')

execution = f"""# Execution and reproducibility record

Run: {run_id}
RH_MODE: AUDIT_RH
History visibility: only the current full submitted packet, current verifier instructions/configuration, and explicitly fetched public mathematical primary literature.

The root verified the proof in textual order. One bounded supporting native model role independently cross-checked sections 5-8 and then audited boundary regularity; it was explicitly requested as gpt-6-astra / ultra. The local verifier configuration also specifies gpt-6-astra / ultra. Configuration evidence is not independent backend attestation. The supporting report is evidence of a reconstructed argument, not a vote or an independent authority to promote the target.

All new work is inside this isolated verification workspace. No B, Git, publishing, merge, goal-status manipulation, additional native verifier process, package/runtime installation, upgrade, purchase, redemption, replacement interpreter or paid external API was used. The theorem-search endpoint and public web were used only for retrieval. The required native verification output tool wrote verification.json.

Installed interpreter used:
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe

To repeat the exact arithmetic supplement in this directory:
    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' './check_exact_bounds.py'

All ten rational checks succeeded; exact_bounds.log is the completed raw log. It checks rational inequalities only. It is not a numerical PDE certificate, scattering computation, large-derivative evaluation or Lean proof.

Read prompt.md first; then STATEMENT_CHECKS.md in order and REFERENCE_CHECKS.md with the cited page ranges. Original primary PDFs and extracted texts are under sources/ and regularity/. KERNEL_CROSSCHECK.md retains the separate section audit; regularity/ retains the complete boundary-source audit. FAILED_CHECKS.md and retrieval/ preserve nonmatching searches, source-opening failures, and the corrected auditor search query. These failures are not evidence that a mathematical theorem is false.

To reassemble the review packet after all native memory writes:
    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' './build_audit_packet.py'

The assembly program only formats already recorded checks, validates consistency, copies final memory snapshots, and computes SHA-256 hashes. It does not verify mathematical deductions. The root's full mathematical reasoning is in the persisted statement/reference checks.

The live runtime log.md is explicitly excluded from CHECKSUMS.sha256. No checksum claim concerns its still-changing contents.
"""
(run_dir / 'EXECUTION_RECORD.md').write_text(execution, encoding='utf-8')

result = f"""# Scoped proof verification

Terminal verdict: PROVED
Native proof verdict: {payload['verdict']}
Run: {run_id}
RH_MODE: AUDIT_RH

The entire finite submitted statement and proof pass the mathematical audit: no critical errors and no gaps were found. This verdict concerns T1, T2, all three reusable facts, and the physical-total-field extension obstruction. It does not settle either explicitly unresolved conjecture.

## Theorem statements and hypotheses checked

For the original fixed k>0 and N=100, the displayed equatorial jet defines a nonzero complex-linear distribution of exact order 200, mass one and support exactly the equator. It is not a finite complex measure. Its real entire Helmholtz field has two complete analytic radial zero boundaries, each within 1/4 of j pi in dimensionless radius, enclosing nested bounded star-shaped domains with connected exteriors. The field is strictly negative throughout the entire intervening annulus.

For the actual physical sound-soft far-field operators of those particular two obstacles, extended to angular distributions by the smooth incident trace and outgoing exterior solution map, the difference kernel is exactly span_C{{g_N}}. Its intersection with finite complex measures is zero. Each coefficient-one plane wave distinguishes this particular pair.

At a one-dimensional complex Dirichlet eigenspace, a nonzero entire incident field with whole zero boundary has constant real phase and antipodally symmetric angular support. This excludes strict-hemisphere distributions and, using line invariance, closed-hemisphere finite measures under that simplicity hypothesis. At every fixed Dirichlet eigenspace, the compression of directional momentum is zero. The exact two-atom examples show that positive directional spectrum does not imply nonnegative restricted current on a general bounded region. The local zero-plane example meets the strict-hemisphere condition but provides no bounded whole zero boundary.

The coefficient-one physical-total-field entire-extension route is impossible by entire-outgoing uniqueness and the nonvanishing plane wave.

## Proof and dependency assessment

The field and gradient Cauchy estimates use the Hermitian Euclidean vector norm correctly. The fixed Taylor tail starts at degree 201, so its geometric sum is exactly 2^-200 before multiplication by M. Every collar derivative bound, endpoint sign, root uniqueness and gluing step was checked. The negativity argument covers each radial interval of the full annulus.

The order and non-measure test checks every normal derivative below 200 and the uniform smallness of all derivatives through order 199. It also localizes at every equatorial point.

The kernel proof uses the physical total field in the annulus, and uses the entire incident field only in the zero-restriction injection step. The quotient by the positive defining eigenfunction is smooth on both boundary components; the conjugated weighted-energy identity proves simplicity over C. The exact finite-measure kernel follows without a regularity upgrade or an L2-to-distribution theorem substitution.

Named standard inputs were checked with their precise scope. Sources and complete relevant proof reading are recorded in REFERENCE_CHECKS.md and regularity/. The 2009 source's Atkinson-Wilcox dependency is visible; the independently read 2003 Rellich proof supplies the required implication via spherical harmonics. Exterior solvability uses a combined layer and has no interior non-eigenvalue restriction. Smooth boundary regularity resolves the continuous-data regularity caveat in the exterior uniqueness discussion.

## First unproved or false line and scope

There is no first unproved or false line within the finite proof being accepted.

Exactly one first open arrow outside this scope is recorded:
strict-hemisphere angular support plus an entire wave vanishing on the complete boundary of a nonempty bounded smooth domain -> impossibility at arbitrary Dirichlet multiplicity.

No equatorial example is treated as a strict-hemisphere counterexample. No delta_d counterpair or original inverse-problem uniqueness result is claimed. The physical-total-field obstruction blocks the indicated extension route and does not close that open arrow.

## Evidence and reproduction

STATEMENT_CHECKS.md contains every sequential check; REFERENCE_CHECKS.md contains source scope and applications; KERNEL_CROSSCHECK.md and regularity/ contain supporting independent reconstructions. memory_snapshot/ preserves the actual native memory records. verification.json is the native final machine-readable result. STATE_DELTA.json records this scoped audit only and changes no canonical project state.

check_exact_bounds.py and exact_bounds.log reproduce all ten exact rational checks. They support the constants only; the PDE and kernel conclusions rest on the written analytic arguments. No numerical PDE certificate or formal Lean proof is claimed.

EXECUTION_RECORD.md gives commands, model-policy evidence and limitations. CHECKSUMS.sha256 covers frozen files as specified in MANIFEST_POLICY.md. The runtime-owned still-writing log.md is explicitly excluded.
"""
(run_dir / 'RESULT.md').write_text(result, encoding='utf-8')

excluded = {'CHECKSUMS.sha256', 'log.md'}
files = sorted(p for p in run_dir.rglob('*') if p.is_file() and p.relative_to(run_dir).as_posix() not in excluded)
manifest = []
for path in files:
    rel = path.relative_to(run_dir).as_posix()
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    manifest.append(f'{digest}  {rel}')
(run_dir / 'CHECKSUMS.sha256').write_text('\n'.join(manifest) + '\n', encoding='utf-8')
for row in manifest:
    digest, rel = row.split('  ', 1)
    assert hashlib.sha256((run_dir / rel).read_bytes()).hexdigest() == digest, rel

print(json.dumps({
    'run_id': run_id,
    'verdict': payload['verdict'],
    'statement_records': len(records['statement_checks']),
    'reference_records': len(records['reference_checks']),
    'critical_errors': len(errors),
    'gaps': len(gaps),
    'hashed_frozen_files': len(files),
    'all_manifest_entries_verified': True,
    'excluded': sorted(excluded),
    'runtime_log_claim': 'No hash or frozen-state claim is made for log.md',
}, indent=2))
