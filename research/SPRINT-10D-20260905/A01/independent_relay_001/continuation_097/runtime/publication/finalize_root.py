"""Freeze C097 root reports after actual return review and supported safe closeout.

This performs no Goal, Git, account, service or remote mutation. A human-facing
mathematical adjudication must precede execution; readiness is not a verdict.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

H = Path(__file__).resolve().parent
A = H.parents[1]
G = A / 'native/generation'
P = G / 'results/c018_topology/T002'
E = A / 'runtime/native_execution_001'
PACKET = P / 'evidence/submission02_shifted'
BASE = 'ef60bb8e2837213b830c0e1778b4520a72a1f8f9'
LEAD = '01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
OLD = '01a080e3-282a-72b1-9b37-66bc1ef76205'
SH = 'b6a97e59d9e6d53704cd45de9cdf9f55299353b286f6f0e50a9d1b5a464caa8d'
PH = 'e30f41ec12c7621acfd5b2eef00265ca3548fac5fb3ad6db2105ac36ca92f841'
QH = 'c3e800205f5d52438403459fabf31b57f380883384d3139bf9ab96e84a837049'

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def load(path):
    return json.loads(path.read_bytes())

def write(path, text):
    assert not path.exists(), 'Preserve an existing final file: ' + str(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + '\n', encoding='utf-8', newline='\n')

def save(path, value):
    write(path, json.dumps(value, ensure_ascii=False, indent=2))

def copy(source, destination):
    assert not destination.exists()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(source.read_bytes())
    assert source.read_bytes() == destination.read_bytes()

assert not (H / 'ALLOWLIST.json').exists()
assert (G / 'FINAL_READY.json').exists(), 'Native lead has not reached safe final boundary.'
ending = load(E / 'PROCESS_EXIT.json')
assert ending['exit_code'] == 0
completed = load(E / 'NATIVE_TURN_COMPLETED.json')
assert completed['threadId'] == LEAD and completed['turn']['status'] == 'completed'
assert completed['turn'].get('error') is None
old = load(E / 'OLD_GOAL_FINAL_READBACK.json')
new = load(E / 'TOPOLOGY_GOAL_FINAL_READBACK.json')
before = load(E / 'TOPOLOGY_GOAL_BEFORE.json')
assert old == load(E / 'OLD_GOAL_BEFORE.json')
assert old['goal']['threadId'] == OLD and old['goal']['status'] == 'paused'
assert new['goal']['threadId'] == LEAD and new['goal']['status'] == 'paused'
assert new['goal']['createdAt'] == before['goal']['createdAt']
assert new['goal']['tokensUsed'] >= before['goal']['tokensUsed']
assert new['goal']['timeUsedSeconds'] >= before['goal']['timeUsedSeconds']
assert new['goal']['objective'] == (A / 'CURRENT_GOAL_OBJECTIVE.md').read_text(encoding='utf-8')
roles = load(P / 'ROLE_REGISTRY.json')
assert len(roles['authors']) == 3 and len(roles['reviewers']) == 2
assert all('closed' in row['status'].lower() for row in roles['authors'] + roles['reviewers'])
for name, expected in [('STATEMENT.md', SH), ('PROOF.md', PH), ('REQUEST.json', QH)]:
    assert sha((PACKET / name).read_bytes()) == expected
req = load(PACKET / 'REQUEST.json')
assert set(req) == {'statement', 'proof'}
assert req['statement'].encode('utf-8') == (PACKET / 'STATEMENT.md').read_bytes()
assert req['proof'].encode('utf-8') == (PACKET / 'PROOF.md').read_bytes()
actual_bytes = (P / 'evidence/verifier01/ACTUAL_RETURN.json').read_bytes()
actual = json.loads(actual_bytes)
payload = actual['structuredContent']
assert actual['isError'] is False and payload['verdict'] == 'correct'
assert payload['statement'] == req['statement']
assert not payload['verification_report']['critical_errors']
assert not payload['verification_report']['gaps']
assert json.loads(actual['content'][0]['text']) == payload
call = load(A / 'runtime/ACTUAL_SERVICE_CALL_BINDING.json')
returned = load(A / 'runtime/ACTUAL_SERVICE_RETURN_BINDING.json')
assert len(call['calls']) == len(returned['calls_returned']) == 1
assert call['calls'][0]['item_id'] == returned['calls_returned'][0]['item_id']
assert all(row['exact_packet_match'] for row in call['calls'][0]['bindings'].values())
assert returned['archived_return_sha256'] == sha(actual_bytes)
assert returned['calls_returned'][0]['archived_content_and_structuredContent_exact']
for path in [P / 'reviewers/R1/REVIEW.md', P / 'reviewers/R2/REVIEW.md',
             P / 'reviewers/R1/v2/ADDENDUM_V2.md', P / 'reviewers/R2/v2/ADDENDUM_V2.md']:
    assert path.is_file()
assert 'Terminal verdict: AUDIT_FAILED' in (P / 'reviewers/R1/REVIEW.md').read_text(encoding='utf-8')
assert all('PROVED' in (P / ('reviewers/' + role + '/v2/ADDENDUM_V2.md')).read_text(encoding='utf-8')
           for role in ('R1', 'R2'))
now = datetime.now(timezone.utc).isoformat()
receipt_time = ending['at']

for name in ('GEOMETRY_AND_TOPOLOGY.md', 'ORIGINAL_PLANE_MATCHING.md',
             'ATTEMPTS_AND_FAILURES.md', 'DEPENDENCY_SCOPE.md'):
    copy(P / name, A / name)
copy(PACKET / 'STATEMENT.md', A / 'STATEMENT.md')
copy(PACKET / 'PROOF.md', A / 'PROOF.md')
copy(A / 'RESUME.md', A / 'execution_evidence/ROOT_RESUME_ACTIVE_001.md')
(A / 'RESUME.md').unlink()  # Exact active checkpoint copied before final replacement.

write(A / 'RESULT.md', f'''# C097 / topology_T002: final mathematical checkpoint

CB = UNRESOLVED. SC = UNRESOLVED. No equal-data pair was constructed; no full-class
uniqueness theorem was established. This stage proves that one precisely specified
finite nonnested reflected family cannot match the original unit plane wave.

## New carrying mathematics

For every k>0, fixed unit d, finite a>0, tau in [1/40,1/20], and real smooth eta
supported in |omega1|>=1/4 with sup norm<=1/10, the profiles in STATEMENT.md define
two legal SC/CB materials with unequal complete complex far fields. There is no
upper or lower wavelength-size restriction and no derivative bound on eta.
They have no shared open wall. Their boundaries cross along a right-angle circle;
their materials overlap and contain B_(47a/160)(0). Each own exterior and the
entire common fluid are connected. Opposite exclusive points protect distinctness.
The eta=0 materials have no continuous rotation axis.

The new nonautomatic arrow is from hypothetical equal *actual* responses to a
general-b curved-wall compatibility equation for every finite leading order
N=2 mod4. All harmonic freedoms through the first resonance N+4 are retained.
For b=-2/5+tau cos(psi)sin(psi), its coefficients admit a positive periodic
energy, excluding every nonzero smooth complex leading amplitude for every ka>0.
This prevents complete affine outer-sphere Cauchy matching, including at interior
Dirichlet resonance. All angular modes, zero-trace kernels, original walls,
true fluid regions and the coefficient-one forcing are retained.

This changes a genuine physical matching constraint for that family; it is not
a finite-mode residual reduction or a constructed root. It supplies no uniform
far-field gap, no nonlinear correction scheme and no general CB/SC conclusion.
The local five-jet consequence has the explicitly stated reflection, full-circle
accessibility and original-incidence hypotheses of the complete proof.

## Parallel attacks and remaining arrow

The strictly nested existence attack studied complete real controls on a finite
nonseparable P2/P4 radial box beyond the old confocal calibration. Source-specific
inward continuation cannot be assumed from analytic walls alone. An actual
centered-sphere solve does bypass that continuation obstruction: its complete
fixed-plane field extends to every r>0, with a nonremovable center. Its net
total-field current on every centered sphere is nevertheless zero, and infinitely
many singular multipoles prevent a highest-pole argument. Any hypothetical
smooth enclosing inner zero wall is forced to be axisymmetric, not spherical.
No such nonspherical wall has been found or excluded. These are AUTHOR_RESEARCH
records, not covered by the selected fresh acceptance.

The independent static source-work attack kept both true wall densities and the
outgoing DtN. A finite nonsymmetric nested ellipsoid test has strictly positive
high-character source work, refuting an unconditional nonpositive-work shortcut.
Under an actual equal-data hypothesis the low-sector compensation remains open.
This is not a proof that the ellipsoid pair matches or that all nested pairs fail.

The first open arrow on the recommended construction is: determine whether the
complete actual field of B_(40/k)(0), continued to punctured space, has a smooth
closed nonspherical inner zero wall enclosing its center and strictly inside the
ball. The exact coupled two-phase system is in
topology_T002/authors/A/round2/CENTERED_SPHERE_SEED_TEST.md. There is no claimed
matched seed, controlled contraction, nonlinear inverse, cumulative cost bound,
or legal exact endpoint.

**Unique recommended next decision:** attack that source-specific complete
closed-zero-wall question with the full two-phase field. Do not optimize this
already excluded reflected collar or return to shared-wall connectors. This is
a recommendation only: C098 is not dispatched.

## Reuse and contribution correction

Complete C033 already proves exposed open-wall component propagation, hence E,
and already implies C096 T in its nested connected-material scope. It also
covers the first constant-rational-angle test. Those remain valid reused proofs;
their project-contribution wording is corrected here without changing any old
freeze, acceptance binding or canonical status. C033 Lemma1's entire one-sided
finite-order proof is included as D0. C077 is method/scope provenance only.
No worldwide-first claim is made. No new issue was found in C095's separated
candidate by this scoped research; C095 remains frozen at its prior evidence level.

## Actual evidence and exact limits

R1 rejected submission01's literal material-only-circle assertion; R2 interpreted
it as a boundary claim. The lead upheld the literal objection. Submission01 was
NOT_SUBMITTED to the service. Submission02 corrects all three operative clauses,
explicitly records positive overlap, and clarifies the 4pi normalization. Its
five text replacements and the full old/new bindings are preserved.
Both independent original symbolic-in-N reconstructions preceded disclosure of
the other original disposition labels. Revised addenda saw those labels in diff
metadata, so they are not claimed completely blind; neither read the other report.
Both returned PROVED on the exact revised statement and proof.

The one actual existing-service request returned correct at
2026-10-02T10:35:53.096017Z, with empty critical_errors and gaps. Root independently
matched actual MCP arguments and returned content/structuredContent to the frozen
files. The transport timeout remained the existing 3600 seconds; no timeout was
added as a tool argument. The service received only statement and proof, with no
reviewer verdict metadata. The acceptance covers only the submitted family,
matching consequence and declared corollary/eta=0 moment assertion. A/B research
and later application records do not inherit it. NOT_FORMALIZED; no Lean run,
no external expert acceptance and no canonical promotion.

Statement SHA256: {SH}

Complete proof SHA256: {PH}

Actual request SHA256: {QH}

Actual archived mathematical-return SHA256: {sha(actual_bytes)}

## Supported closeout and archive boundary

T0=2026-10-02T09:03:21Z; hard end=2026-10-02T21:03:21Z, with the last three hours
reserved. Safe native process exit zero was observed at {receipt_time}.
The SAME topology Goal {LEAD} is actually paused by the supported interface and
read back. Its creation identity and accumulated counters are preserved. The old
Goal {OLD} is byte-equal to its paused before-state and the old native was not
resumed. All three authors and two reviewers were closed; the one verifier returned.
Hidden backend/global queue counts are UNKNOWN. No automatic next batch exists.

This report is frozen after mathematical closeout and before private publication.
The additive archive uses sole parent {BASE}, preserves C064 and the intentional
local fork/index, and changes neither canonical nor PR91 merge status. Actual
commit and remote byte readback are reported separately; uploading is not a
mathematical promotion. Root report frozen at {now}.
''')

control = {'schema': 'c097-final-supported-control-state-v1', 'observed_utc': now,
    'same_goal': new, 'old_goal': old, 'old_goal_byte_equal_before': True,
    'same_native_uuid': LEAD, 'new_goal_created': False, 'new_lead_created': False,
    'old_native_resumed': False, 'createdAt_preserved': True, 'counters_not_reset': True,
    'native_turn': {'threadId': LEAD, 'turnId': completed['turn']['id'],
                    'status': completed['turn']['status'], 'error': completed['turn'].get('error')},
    'native_process_exit': ending, 'authors_closed': 3, 'reviewers_closed': 2,
    'owned_verifier_requests': {'started': 1, 'returned': 1, 'pending': 0},
    'hidden_global_queue': 'UNKNOWN', 'original_targets': {'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED'},
    'automatic_C098': False, 'canonical_write': False, 'old_frozen_evidence_changed': False,
    'public_release': False, 'PR91_merge': False}
save(A / 'FINAL_CONTROL_STATE.json', control)
save(A / 'ROOT_ADJUDICATION.json', {'schema': 'c097-root-adjudication-v1',
    'reviewed_by': 'root_adjudicator', 'observed_utc': now, 'baseline': BASE,
    'original_targets': {'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED'},
    'result_grade': 'SCOPED_ACTUAL_FAMILY_OBSTRUCTION_NONFORMAL',
    'statement_sha256': SH, 'complete_proof_sha256': PH, 'request_sha256': QH,
    'fresh_actual_verdict': payload['verdict'], 'critical_errors': [], 'gaps': [],
    'actual_return_sha256': sha(actual_bytes), 'source_privacy_reviewed': True,
    'complete_evidence_and_failure_history_reviewed': True,
    'minimal_historical_dependencies_reviewed': True, 'fresh_actual_returns_reviewed': True,
    'independent_reports_reviewed': True,
    'review_metadata_exposure': 'Revised addenda saw original disposition labels; '
        'independent original reconstructions predated disclosure; no other report consulted.',
    'service_input': 'Only exact statement/proof; no reviewer verdict metadata',
    'C033_contribution_correction': 'E, C096 T and first rational-angle test already covered; '
        'old validity/evidence/canonical unchanged',
    'unsubmitted_A_B_records': 'AUTHOR_RESEARCH; do not inherit this acceptance',
    'terminal_gap': 'Actual nonspherical enclosing inner zero wall for complete sphere field',
    'formalization': 'NOT_FORMALIZED', 'canonical_write': False})
write(A / 'RESUME.md', f'''# C097 final recovery point

Same topology Goal/native {LEAD}, actually paused and read back; native finite
turn completed and its owned app-server exited zero at {receipt_time}.
Old Goal/native unchanged, old Goal paused. See FINAL_CONTROL_STATE.json and
execution_evidence/native_execution_001 for supported interface receipts.
CB and SC remain UNRESOLVED. No automatic C098 and no owned request pending;
global hidden queues are UNKNOWN. Continue only on a new explicit authorization.

Read RESULT.md, CONTRIBUTION_CORRECTION.md, the exact STATEMENT/PROOF, actual
topology_T002/evidence/verifier01 return/binding, both original reviews and both
v2 addenda. Submission01 was literally false as written and NOT_SUBMITTED;
submission02 is the exact scoped correct object. A/B are unsubmitted author
research, not fresh-accepted corollaries. Revised review metadata exposure is
disclosed. Root aliases have hashes {SH} and {PH}.

The one next mathematical decision is the actual centered-sphere nonspherical
inner closed-zero-wall question, not further optimization of excluded designs.
Read topology_T002/authors/A/round2/CENTERED_SPHERE_SEED_TEST.md for its full actual
field and remaining arrow. No root, Newton neighborhood or generic uniqueness is
assumed. Keep the original k,d, coefficient-one plane, every wall and outgoing
remainder. Preserve C095/C064, fork/index, old evidence and canonical.

This recovery point is frozen before private upload. Inspect local
runtime/publication/PUBLISHED.json and REMOTE_READBACK.json for actual publication
receipts; never infer a push or mathematical promotion from this file.
''')
write(A / 'PAUSE_HANDOFF.md', f'''# Actual safe pause: C097

Supported final readback: same topology Goal {LEAD} paused; createdAt preserved,
counters accumulated. Old Goal {OLD} is unchanged and paused. The same native turn
completed and owned app-server exited zero at {receipt_time}; no hard kill or DB
edit. Three native authors and two independent reviewers were closed, and the
single actual verifier returned. No owned pending work; hidden global requests
UNKNOWN. No automatic next stage, background wakeup or restart.

CB=UNRESOLVED; SC=UNRESOLVED. RESULT.md separates the new all-scale family
obstruction, reused C033, unsubmitted nested investigations and exact remaining
arrow. The next recommended decision is source-specific complete inner zero-wall
analysis for the actual centered sphere field; it has not been dispatched.

Source-native handoff is preserved byte-exact in topology_T002/PAUSE.md. Exact
Goal and process receipts are in execution_evidence/native_execution_001. The
original active root RESUME was preserved before replacement in execution_evidence.
''')
write(A / 'ROUTE_SELF_REVIEW.md', '''# C097 route self-review

Shared exposed-wall connectors stop: complete C033 already implies E and C096 T,
so these are reuse/correction, not newly closed physical gaps. Two rounds used
the same three independent author identities, retaining earlier failures.

Strict nesting was actually attacked using a nonseparable finite radial box and
the centered sphere's complete fixed-plane response. The inward-extension arrow
can fail for analytic walls and is not a generic control theorem. For the actual
centered sphere it is genuinely bypassed, but a nonspherical enclosing inner zero
wall remains unresolved; total-current and highest-pole shortcuts were refuted.
The source-work attack refutes an unconditional sign, not an equal-data pair.

The nonnested competitor earned selection by a complete all-leading-order
curved-wall equation and a strict periodic energy, tied to actual two-body
scattering. The shifted negative-curvature interval eliminates degeneracy and
keeps every scale, resonance and allowed remote wall control. This is a physical
family exclusion beyond a first angle test. It does not close CB/SC, supply a
uniform gap or produce a legal nonlinear path.

The first integrated wording was literally false about material intersection;
root and lead upheld the objection and preserved all bytes. Revised reviewers
saw disposition labels in diff metadata, so blindness is limited and disclosed.
The actual service received pure exact theorem/proof, no labels, and returned
correct only for that object. Formalization was not run.

Continue, if authorized, with the actual sphere field's two-phase closed inner
zero-wall question. Do not mistake axisymmetry of a possible wall for spherical
shape, or an old two-ball theorem for this nonspherical problem. No new phase is
automatically started. This decision is based on its already established actual
continuation, not merely on being outside a prior exclusion.
''')
write(A / 'ARCHIVE_GUIDE.md', '''# C097 private archive guide

Start with RESULT.md, then STATEMENT.md and PROOF.md. Root theorem/proof are exact
copies of the actual submission02_shifted object. The complete proof includes D0,
generalized recurrence, all-order certificate, source code/raw exact arithmetic,
energy and full original-plane Cauchy gluing. No external frozen verdict is a premise.

topology_T002/evidence/submission01_shifted retains the false literal first object;
submission02_shifted includes the five complete replacements and their bindings.
reviewers/R1 and reviewers/R2 retain independent original reconstructions plus
v2 exact reassessment, including the metadata-exposure limitation.
evidence/verifier01 contains the one actual request, actual returned mathematics,
service payload and exact acceptance bindings. Root execution_evidence independently
binds the actual native MCP arguments and return to those archived mathematical bytes.

The native _meta, raw model/event/configuration/account streams and downloaded
public source corpora remain local; they are not proof premises. Mathematical
content/structuredContent in the archived return are exactly the actual MCP result;
explicit isError=false is the normalised completed/null-error view. The local
ACTUAL_SERVICE_RETURN_BINDING explains this precise boundary. ARCHIVE_CURATION
records every retained and omitted source by size/hash and reason.

Authors A/B first and round2 records are unsubmitted author research; no selected
acceptance is transferred to them. Source paths/hashes in INPUT_MANIFEST retain
minimal C096/C095 dependency context, complete C033 and provenance-only C077.
Read CONTRIBUTION_CORRECTION before claiming E or C096 T as project-new.

Publication is one additive private sibling commit with sole C096 remote parent.
The original local branch/index and intentional fork stay untouched; C064 and all
private exclusion originals stay absent from the archive. PR91 stays open/draft
and unmerged, canonical unchanged. Actual commit and all-file immutable remote
readback receipts are local runtime/publication records, reported in final chat.
Archive/CI success is operational, not a mathematical or canonical promotion.
''')
write(H / 'PR_ADDITION_TEMPLATE.md', '<!-- A01-C097-T -->\nC097: #89; CB/SC UNRESOLVED.')
write(H / 'PR_TITLE.txt', load(H / 'SNAPSHOT.json')['pr']['title'])
write(H / 'ISSUE_COMMENT_TEMPLATE.md', '''<!-- A01-C097-T -->
C097 / topology_T002 — same topology Goal/native, finite research safely paused.

**CB and SC remain UNRESOLVED; no equal-data pair was constructed.** New scoped
result: the explicitly defined reflected, nonnested radial SC/CB family has
unequal complete original-unit-plane far fields at every ka>0 and under every
allowed smooth real control outside its unchanged contact collar. A generalized
curved-wall equation for every finite leading order and a positive periodic
energy make its full affine Cauchy matching set empty, including all resonances.
The two *boundaries* cross on a right-angle circle; the *materials* overlap and
contain a positive ball. This is not general CB/SC uniqueness or a near-root.

Private additive commit: `{{HEAD}}` (sole parent ef60bb8e2837213b830c0e1778b4520a72a1f8f9).

- [RESULT](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/RESULT.md)
- [Exact statement](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/STATEMENT.md)
- [Complete actual submitted proof](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/PROOF.md)
- [Actual fresh return](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/topology_T002/evidence/verifier01/ACTUAL_RETURN.json)
- [Contribution correction](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/CONTRIBUTION_CORRECTION.md)

Both original nonauthor mathematical reconstructions were independent. R1
rejected the first freeze's literal material-intersection clause; R2 interpreted
it as a boundary statement. The literal objection was upheld, not hidden.
Submission01 was NOT_SUBMITTED to the service. Submission02 has the five exact
text corrections and full diff. Both revised addenda returned PROVED, but saw
original disposition labels in diff metadata, so they are not described as fully
blind. Neither consulted the other mathematical report. One actual fresh service
call on the exact corrected statement/proof returned `correct` with empty error
and gap lists. Root independently bound actual MCP input and returned mathematical
payload. No Lean or external expert acceptance is claimed; canonical is unchanged.

Project contribution correction: complete C033 already covers E, implies C096 T
in its stated nested scope, and covers the first rational-angle diagnostic.
Those valid results are reuse, not new C097/C096 discoveries. Old freezes and
accepted evidence are not rewritten. C077 is method/scope provenance only.
The new carrying content is the all-order curved-wall/periodic-energy obstruction
for actual original-plane response; no worldwide priority claim is made.

Strict nesting was independently attacked. The actual centered-sphere plane-wave
field has complete inward continuation on r>0, but its nonspherical enclosing
closed inner zero wall remains open. Flux and highest-pole shortcuts do not settle
it. The source-work countertest rejects an unconditional sign, not all equal-data
geometries. A/B author investigations do not inherit the selected fresh verdict.
Unique next recommendation: decide that complete source-specific inner zero-wall
question; no C098 is dispatched.

Same topology Goal actually paused and read back; old Goal unchanged/paused,
old native not resumed, all owned authors/reviewers closed and verifier returned.
C095/C064, the local fork/index, old evidence and canonical are preserved.
PR91 remains draft/open/unmerged. Private archive and remote byte readback are
operational evidence only, not a mathematical promotion or public publication.
''')
print(json.dumps({'root_finalized_utc': now, 'original_targets': control['original_targets'],
    'same_goal_status': new['goal']['status'], 'old_goal_unchanged': True,
    'native_exit': ending['exit_code'], 'statement_sha256': SH, 'proof_sha256': PH,
    'Git_or_remote_mutations': False}, ensure_ascii=False, indent=2))
