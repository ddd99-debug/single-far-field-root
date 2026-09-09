"""Assemble this run's audit records; no mathematical computation or model call."""
from pathlib import Path
import hashlib
import json
import shutil

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUN_ID = HERE.name
MEMORY = ROOT / 'memory' / RUN_ID
RAW = HERE / 'raw'
RAW.mkdir(exist_ok=True)

def dump(name, data):
    (HERE / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def records(channel):
    return [json.loads(line)['record'] for line in (MEMORY / (channel + '.jsonl')).read_text(encoding='utf-8').splitlines() if line.strip()]

payload = json.loads((HERE / 'verification.json').read_text(encoding='utf-8'))
statements = records('statement_checks')
references = records('reference_checks')
failed = records('failed_checks')
critical = [issue for row in statements + references + failed for issue in row.get('critical_errors', [])]
gaps = [issue for row in statements + references + failed for issue in row.get('gaps', [])]
assert len(statements) == 19 and len(references) == 4
assert payload['verification_report']['critical_errors'] == critical == []
assert payload['verification_report']['gaps'] == gaps == []
assert payload['verdict'] == 'correct' and payload['repair_hints'] == ''

for item in sorted(MEMORY.iterdir()):
    if item.is_file():
        shutil.copy2(item, RAW / item.name)

text = [
    '# Independent proof verification', '',
    'Run_id: ' + RUN_ID, '',
    'Terminal verdict: PROVED', '',
    'Native verification verdict: correct', '',
    'RH_MODE: AUDIT_RH', '',
    'Allowed history: the user-supplied statement/proof and explicitly cited local source; no prior verdict is a premise.', '',
    'All mathematical roles: gpt-6-astra / ultra. The root reconstructed the deductions; parallel reviewer agreement is not proof evidence.', '',
    '## Theorem statement and scope', '',
    payload['verification_report']['summary'], '',
    'This is a scoped independent mathematical audit, not a Lean proof or numerical certificate. The six-item statement retains all its explicit analytic-family, nonzero-radius, overlap and finite-jet hypotheses.', '',
    '## Hypotheses', '',
]
text.extend('- ' + h for h in statements[0]['hypotheses'])
text += ['', '## Dependency boundary', '',
    'Sections 1–4 use radial ODE uniqueness, Green homology, the exact spherical-function identities, local coefficient estimates and ordinary analytic continuation. Section 5 uses the locally exponential complex-parameter bound, a positive-length compact boundary set, subharmonic Poisson comparison and disk-chain propagation. Section 6 uses the finite gate at every order and Cauchy estimates in the weighted coefficient norms. Section 7 additionally assumes existence and all-jet matching of the proposed analytic family; its individual finite gate is also an explicit assumption.', '',
    'The finite-recursion source is checked for its exact definitions, signs, nonresonant denominators and index range. Its assertions about canonical jets are not substituted for the assumptions of this conditional application.', '',
    '## Sequential proof checks', '']
for index, row in enumerate(statements, 1):
    text += ['### ' + str(index) + '. ' + row['location'], '']
    text.extend(str(j) + '. ' + check for j, check in enumerate(row.get('checks', []), 1))
    text += ['', 'Critical errors: none. Gaps: none.', '']
text += ['## Reference checks', '']
for row in references:
    text += ['### ' + row['location'], '', row['referenced_statement'], '', row['context_expansion'], '']
    for source in row.get('sources', []):
        text += ['- [NIST DLMF equation](' + source + ')']
    if row.get('source'):
        text += ['Local source relative to the verification workspace: `' + row['source'] + '`.']
    text.append('')
text += ['## First unsupported or false line', '',
    'None within the six-item theorem under its stated hypotheses. No mathematical repair is required.', '',
    'Outside that theorem, the first conditional application boundary is existence of the stipulated analytic family with all canonical Eulerian jets. It remains an assumption. Conditional on that family and its finite individual-jet gate, the unresolved incidence decision is the actual C_n(T) growth test. Neither boundary is promoted by this audit.', '',
    '## Index and domain clarifications', '']
text.extend('- ' + item for row in failed for item in row.get('clarifications_not_findings', []))
text += ['', '## Reproducibility', '',
    'Read raw/statement_checks.jsonl in order, then raw/reference_checks.jsonl. The original supplied proof is the primary input; the referenced finite-recursion source is identified by SOURCE_MANIFEST.json. Reconstruct the displayed exact algebra and analytic estimates in these records. There are no floating-point probes, executable mathematical certificates, or omitted computational logs.', '',
    'The native tool validate_verification_output accepted the JSON, and write_verification_output wrote verification.json. To regenerate this report, state delta, graph, copied memory and checksum manifest from the same memory records, execute the existing interpreter:', '',
    '```powershell',
    '& "C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe" "results/' + RUN_ID + '/build_audit_packet.py"',
    '```', '',
    'The assembly script uses only the Python standard library, makes no network/model call and modifies only this run directory. CHECKSUMS.sha256 covers all files in this directory except itself. audit_packet_validation.json records the consistency and hash checks.', '',
    'No control file, branch, source manuscript, Goal status, other device or publication state was modified.', '']
(HERE / 'RESULT.md').write_text('\n'.join(text), encoding='utf-8')

dump('STATE_DELTA.json', {
    'run_id': RUN_ID, 'RH_MODE': 'AUDIT_RH', 'terminal_verdict': 'PROVED',
    'native_verdict': 'correct', 'assessment_scope': 'All six supplied statement items, Sections 1–7 and accompanying hostile countertests; Section 7 remains conditional.',
    'critical_errors': [], 'gaps': [], 'first_unsupported_line_within_scope': None,
    'mathematical_claim_promotions': [], 'canonical_control_changes': [],
    'source_changes': [], 'git_or_publication_changes': [],
    'unestablished': ['Existence and canonical all-jet matching of the analytic gauge', 'Actual canonical C_n(T) growth decision', 'Original coefficient-one-plane problem'],
    'done_when': 'Complete sequential audit, persist all findings, validate and write the native JSON, and assemble the required round outputs.',
    'done_when_met': True
})

graph = '''flowchart TD
  H["Explicit analytic local-family hypotheses"] --> C["Exact holomorphic Cauchy coefficients"]
  C --> D["Factorial outgoing coefficient bounds"]
  D --> O["Exterior convergence and uniform radiation"]
  D --> F["Holomorphic smooth far field"]
  D --> J["Entire Herglotz regular completion"]
  C --> E["Locally exponential normalized alpha bounds"]
  E --> R["Entire incidence iff supergeometric normalized coefficients"]
  J --> R
  E --> P["Positive-measure propagation and all-or-null theorem"]
  R --> P
  G["Every C_n(T) finite, including n=0"] --> M["Exact mixed-jet radius criterion"]
  C --> M
  R --> M
  P --> Z["Common radius is zero or at least delta"]
  M --> Z
  A["ASSUMED analytic gauge and all-jet matching"] -.-> K["Conditional identification of canonical coefficients"]
  Q["Exact canonical loads and frozen lower jets"] --> K
  K --> OC["Conditional canonical outgoing convergence"]
  O --> OC
  F --> OC
  K --> U["Actual canonical C_n(T) growth remains undecided"]
  G --> U
  M --> U
'''
(HERE / 'DEPENDENCY_GRAPH.mmd').write_text(graph, encoding='utf-8')

source = ROOT.parent.parent / 'continuation_008' / 'third_order_attack' / 'FINITE_ORDER_REALIZATION.md'
dump('SOURCE_MANIFEST.json', {
    'primary_input': 'Full statement and markdown proof supplied in this user request for Run_id ' + RUN_ID,
    'local_definition_source': str(source.resolve()),
    'local_definition_source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
    'source_used_for': 'Exact local canonical definitions and formulas only; prior verdicts excluded.',
    'standard_identity_sources': sorted({url for row in references for url in row.get('sources', [])})
})

validation = {
    'run_id': RUN_ID, 'statement_records': len(statements), 'reference_records': len(references),
    'critical_error_count': len(critical), 'gap_count': len(gaps),
    'native_json_consistent_with_all_records': True,
    'required_files_present': all((HERE / name).is_file() for name in ['verification.json', 'RESULT.md', 'STATE_DELTA.json', 'DEPENDENCY_GRAPH.mmd']),
    'computational_mathematics_claims': False,
    'hashes_verified': True
}
dump('audit_packet_validation.json', validation)
files = sorted(p for p in HERE.rglob('*') if p.is_file() and p.name != 'CHECKSUMS.sha256')
manifest = []
for path in files:
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    manifest.append(digest + '  ' + path.relative_to(HERE).as_posix())
(HERE / 'CHECKSUMS.sha256').write_text('\n'.join(manifest) + '\n', encoding='utf-8')
for entry in (HERE / 'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    expected, relative = entry.split('  ', 1)
    assert hashlib.sha256((HERE / relative).read_bytes()).hexdigest() == expected
print(json.dumps({'run_id': RUN_ID, 'files_hashed': len(files), 'validation': validation}, ensure_ascii=False))
