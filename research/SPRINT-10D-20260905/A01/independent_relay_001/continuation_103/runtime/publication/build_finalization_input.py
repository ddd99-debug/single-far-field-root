"""Build the explicitly adjudicated C103 closeout from actual returned evidence.

This reuses the existing private additive finalizer. No requests or publication.
Run after root has read the final mathematics, reports and actual service return.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

H = Path(__file__).resolve().parent
A = H.parents[1]
G = Path(json.loads((A / 'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T008'
E = A / 'runtime/native_execution_001'
def load(path): return json.loads(path.read_bytes())
def sha(raw): return hashlib.sha256(raw).hexdigest()
def save(path, value):
    assert not path.exists(), path
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n',
                    encoding='utf-8', newline='\n')

assert load(E / 'PROCESS_EXIT.json')['exit_code'] == 0
assert load(E / 'TOPOLOGY_GOAL_FINAL_READBACK.json')['goal']['status'] == 'paused'
review = load(A / 'runtime/ROOT_FINAL_REVIEW_READ.json')
assert review['complete_selected_proof_and_both_independent_first_reports_read']
rows = review['reviewed_native_files']
for row in rows:
    assert sha((P / row['path']).read_bytes()) == row['sha256'], row['path']
bindings = []
for path in sorted((A / 'runtime').glob('ACTUAL_*_BINDING.json')):
    value = load(path)
    if 'actual_item_id' in value:
        bindings.append({'file': path.name, 'sha256': sha(path.read_bytes()), 'value': value})
assert len(bindings) == 1, 'Current input is for exactly one returned service submission.'
binding = bindings[0]['value']
assert binding['packet'] == 'submission02'
assert binding['actual_verdict'] == 'correct', 'Do not disguise rejection/error as acceptance.'
assert binding['actual_input_exact_packet_match']
assert binding['actual_content_and_structuredContent_exact_archive_match']
assert binding['statement_sha256'] == '2d172f44e5246e40fd13858af6837379fc17746941f7cc7d6b8c8cc739df6e25'
assert binding['complete_proof_sha256'] == '393cca65e83c6cb23b5f5fdaf1920232c855b553edfdcff01addcc69d7085d5f'
copies = {name: name for name in (
    'BASELINE_DOMAIN.md', 'EXACT_ZERO_CONTROL_SET.md', 'CORE_RANK_AND_CROSSING.md',
    'FULL_TAIL_AND_GEOMETRY_BUDGET.md', 'ATTEMPTS_AND_FAILURES.md',
    'DEPENDENCY_SCOPE.md', 'REUSE_MAP.md')}
copies.update({'STATEMENT.md': 'submission02/STATEMENT.md',
               'PROOF.md': 'submission02/PROOF.md'})
documents = {name: (P / source).read_text(encoding='utf-8') for name, source in copies.items()}
documents['COMPUTATION_ACCOUNT.md'] = (P / 'COMPUTATION_ACCOUNT.md').read_text(encoding='utf-8') + '''

## Outer root computations and lookup failures

The root made one successful exact standard-library Fraction run for the fixed seed
polynomial identities and rational sign checks. Its complete source, literal JSON stdout
and empty stderr are retained in execution_evidence. A preceding optional SymPy script
failed at import, exit1, ModuleNotFoundError; its unmodified failed source and actual
failure record are retained. No dependency was installed, and no numerical or historical
interval certificate was rerun. The lead independently rebuilt the carrying algebra
with BigInt, and the submitted proof includes that executable and its literal output.

Two readonly root attempts used the absent runtime/BOUNDARY.json; the actual stage
BOUNDARY.json was read successfully. A lookup of the nonexistent native freeze directory
was also corrected to submission01/submission02. These were lookup errors, not mathematical
rejections or state changes. Truncated R2 review and B core displays were recovered in
directed rereads. Hash/binding/curation commands are bookkeeping, not math executions.

The root contributed source-center mathematics and is not a nonauthor reviewer.
There were three actual native author contexts and two independent reviewer contexts;
the native peak was four including the existing lead. One fresh call returned; internal
review counts in its result are service-reported, not measured total backend requests.
Hidden backend/global request counts remain UNKNOWN. Requested math model/effort remained
gpt-6-astra/ultra. No model tests, config/service changes or new platform.
'''
for name in ('STATE_DELTA.json', 'DEPENDENCY_GRAPH.mmd'):
    assert not (A / name).exists()
    (A / name).write_bytes((P / name).read_bytes())

meaning = ('Actual fresh correct is accepted only for the byte-bound standalone nearby '
    'axisymmetric mirror-wall exclusion, for all real source centers and each fixed compact '
    'positive-v interval. It supplies no fold, new positive-t zero state, quantitative delta, '
    'cumulative continuation budget, general CB/SC uniqueness, or old-candidate reacceptance.')
gap = ('A protected attained reflection-breaking complete zero-control state set beyond old '
       'SECTION, with actual source-specific core/tail compatibility and cumulative '
       'positive-width, geometry and endpoint estimates.')
next_decision = ('Seek an attained reflection-breaking complete zero-control state region '
    'with source-specific joint core/tail estimates supporting set continuation beyond the '
    'old local coverage; do not continue mirror-preserving near-seed returns or infer a fold '
    'from minors alone. No next stage is automatically authorized or dispatched.')

documents['RESULT.md'] = f'''# C103 — complete zero-control branch and physical route test

**CB: UNRESOLVED. SC: UNRESOLVED. NO_NEW_TERMINAL_BRIDGE.**
Same topology Goal and native lead; baseline b599fe11b39db1be34a4dedc92e6807c8d256107.

The new accepted result is a restricted physical route obstruction. For the exact seed
a=-pi+sqrt(pi^2+T), b=a+2pi, T=(-15+sqrt(160pi^2-375))/4, both walls may have
arbitrarily many angular degrees but must be smooth axisymmetric and equatorially even
small C2 radial graphs. For u in [2/25,9/100], every prescribed 0<v_min<=v<=v_max<infinity,
all chi, every real z and every 0<t<=1, there is a uniform sufficiently small graph
neighborhood in which the actual complete U=g+P_A[-g|A], g=(1-t)q_z+t exp(iy3),
cannot have zero trace on the entire outer wall. c1=c2=0 exactly. The graph-neighborhood
radius is existential and may depend on the v interval. At t=1 the incident is the original
unit plane. These particular materials are independently proved diffeomorphic to balls,
with spherical connected boundaries and connected simply connected exteriors.

New carrying steps: the complete axial parity multiplicity bound on moving shells;
phase selection by the actual plane at infinity; full-source escape normalization
L=max(t,(1-t)/|z|) including L tending to zero; forced nonzero backward coefficient;
complete forward-operator continuity; and all-moment classification using the plane atom.
The all-real-center step exceeds the small-center draft, which remains unsubmitted.
Exact low-degree algebra is reproduced; the infinite angular tail is proved by energy,
not truncated. The standalone proof uses no inherited C095 inverse or verdict.

The actual seed's u,v,chi compatibility columns vanish, so optional v does not restore
rank there. Actual positive-t phase trials solve full high rows with order t|theta|
geometry cost and a quadratic remainder only after retaining the complete low/weighted
constant residual. No new zero-control state, full-rank attained fold, signed t_ss,
crossing beyond old coverage, or cumulative endpoint budget was proved. Old local
full-tail secants and connected-set passage are explicitly OLD_LOCAL. The complete
parameter-C2 estimate remains unproved, not disproved. The original translation sign
error and the constant-row clarification are preserved with their corrections.

Evidence: two independent first reports each say PROVED on the same frozen packet;
one actual fresh request returned **{binding['actual_verdict']}**. {meaning}
R1's separated-kernel wording limit is retained: no uniform high source-coordinate
derivative bound is inferred from C2 graph control. NOT_FORMALIZED; no Lean proof.

First remaining arrow: {gap}
One recommended decision: {next_decision}

Actual final native exit: 0 at {{{{EXIT_TIME}}}}. Both Goals are read back paused;
old Goal unchanged, objective/creation time/history counters preserved. The mathematical
targets are not marked complete. Private additive archival is separate from acceptance.
'''
documents['REVIEW_COVERAGE.md'] = f'''# Exact independent and service coverage

Two new native nonauthor contexts reviewed only submission02 before their first reports.
Both reported PROVED. Full exposure records and independent exact reproductions are
preserved in topology_T008/reviews/R1 and R2. Both are distinct from the three authors.
Root supplied source-center mathematics and is an adjudicator, not a third independent reviewer.

One actual existing-service request, item {binding['actual_item_id']}, started
{binding['actual_started_utc']} and returned {binding['actual_returned_utc']}.
Actual verdict: {binding['actual_verdict']}. Input and returned mathematical fields match
the archived bytes, independently bound by execution_evidence/{bindings[0]['file']}.
Statement SHA256 {binding['statement_sha256']}.
Complete proof SHA256 {binding['complete_proof_sha256']}.

{meaning}
Other author calculations, the original erroneous note, its correction, local C2 audit,
optional-v inverse and full-tail trials do not inherit this acceptance. Submission01 was
never independently accepted or submitted. No canonical change or worldwide-first claim.
R1's wording limit concerns high pulled-source derivatives; the carrying proof uses bounded
separated kernels and observation convergence, not those stronger derivative bounds.
'''
documents['ROOT_SCOPE_REVIEW.md'] = f'''# Root scope adjudication

Root read the complete selected statement/proof, both complete independent first reports,
their exposure records, the actual returned service result and the directed author derivations.
Read hashes are in execution_evidence/ROOT_FINAL_REVIEW_READ.json. Root contributed
mathematics and does not claim nonauthor independence.

{meaning}
The bare minors, seed v neighborhood and complete Hessian formulas do not produce a
positive-t regular reduction or attained fold. The genuinely corrected translation identity
is L tau=+(1-t) M H_z. The combined acceleration coefficient is z_ss-B_h;
the recovered coordinate acceleration is z_ss=ell(y_A)+B_h. They must not be conflated.
The actual phase trial must retain d0=-omega1 d1-omega2 d2 before a quadratic remainder.
The spectral chart does not attach the actual source, and spatial enclosure still assumes
an inner forward budget. No local estimate is promoted to all-geometry compactness.

No cumulative controlled return, original-plane counterexample or full-class uniqueness.
Exact arithmetic is finite polynomial verification; the analytic full tail is an explicit proof.
No formalization, numerical continuation, floating scattering, parameter scan or optimization.
'''
documents['RESUME.md'] = f'''# C103 safe restore point

Same Goal/native UUID 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611.
Old Goal 01a080e3-282a-72b1-9b37-66bc1ef76205 remains paused unchanged.
Baseline b599fe11b39db1be34a4dedc92e6807c8d256107. Final source at continuation_103.
No C104 launched; explicit new finite authorization is needed for further work.

Read RESULT first, then exact STATEMENT/PROOF and REVIEW_COVERAGE, the packet and real
service binding. Original CB and SC remain UNRESOLVED. The new theorem excludes only
the specified mirror-preserving near-seed source route, including arbitrary real z.
The old selected zero set can break mirror symmetry and is not contradicted.

{gap}
{next_decision}
Preserve C095/C064, the local fork/index, old accepts/rejects and canonical. Do not reuse
seed norms at changed states, assume a C2 section, drop low/constant rows, or restore
automatic continuation. Actual process exit {{{{EXIT_TIME}}}}; final control is read back
paused in FINAL_CONTROL_STATE.json. Hidden/global backend queues remain UNKNOWN.
'''
documents['PAUSE_HANDOFF.md'] = '''# Actual supported pause and handoff

The same native turn completed normally with exit 0; all three authors and both independent
reviewers were closed through their existing native interface. The owned fresh call returned;
no stage-owned verification is pending. Both Goals were read back paused using the supported
Goal interface. Original objective, creation time and accumulated counters were preserved;
the old Goal is byte-equal to its starting readback. No new Goal or mathematical lead.

Native exit time {{EXIT_TIME}}. Root final observation {{FINAL_OBSERVATION}}.
Exact state requests and readbacks are in execution_evidence and FINAL_CONTROL_STATE.json.
CB and SC are UNRESOLVED. No C104, service restart, config/database mutation or public release.
Do not interpret the restricted fresh result, archival or CI as terminal success.
'''
documents['ROUTE_SELF_REVIEW.md'] = f'''# Route decision after actual research

The seed and old selected positive-t sets were actually used; no off-chart state was
assumed. Full source columns, second variation, centered geometry and tails were retained.
The primary route did not attain a new crossing. Optional v restores no seed rank;
source-center translation is a gauge with real cost, not a new compatibility direction.
The old connected subset need not be rectifiable or extend to t=1.

The competing mirror-preserving route is now physically excluded in the exact near-seed
scope. The all-real-center argument prevents its source center from bypassing the local
phase obstruction. This is a new scoped obstruction, with no unrestricted geometry or
continuation-cost conclusion. The unrelated spectral/source and enclosure tests retain
their AUTHOR_RESEARCH limits.

{next_decision}
The first open arrow remains {gap} Both original target classes are UNRESOLVED.
'''
documents['ARCHIVE_GUIDE.md'] = '''# Private exact archive map

RESULT is the self-contained mathematical closeout. STATEMENT and PROOF are byte-identical
to topology_T008/submission02. That packet contains the exact executable, literal output
and binding; both independent reports and reproduction logs are under topology_T008/reviews.
Actual fresh return and byte binding are explicitly located in REVIEW_COVERAGE.

The required zero-set/rank/tail documents and author originals retain AUTHOR_RESEARCH or
OLD_LOCAL scopes. Rejected inferences and author corrections are preserved; they inherit
no later verdict. INPUT_MANIFEST and C095_DEPENDENCY_BINDING identify the exact historical
dependencies without replaying or upgrading old certificates. The accepted standalone
mirror theorem carries its own proof and uses no C095 infinite inverse.

Raw native event streams, private source-read transcripts, configuration/account material,
public full-text download corpora and transport metadata remain LOCAL_ONLY. Exact
mathematical outputs, necessary identities/hashes and status receipts are curated separately.
Only additions under continuation_103 are committed, on the frozen remote parent's tree.
The preserved local divergent checkout/index is not reset or force-pushed. No C064,
canonical change, PR merge, public release, expert contact or automatic next stage.
'''

roles = [{'kind': kind, 'context': context} for kind, context in (
    ('AUTHOR', '01a100b7-be17-7000-b287-c5c1477bcf55'),
    ('AUTHOR', '01a100b7-beb8-7dc1-ab77-a9e80779acdd'),
    ('AUTHOR', '01a100b7-bf6f-7161-8488-6daee7868620'),
    ('NONAUTHOR', '01a100e9-db1a-7c91-90f9-ef3e087c2758'),
    ('NONAUTHOR', '01a100e9-dc18-7cf3-be2b-408919efd58d'))]
issue = f'''<!-- A01-C103-T -->
## C103 — complete zero-control set and physical mirror-route obstruction

**CB UNRESOLVED; SC UNRESOLVED; NO_NEW_TERMINAL_BRIDGE.**

New scoped result: near the exact a,b seed, arbitrary-degree smooth axial/equatorially
even full walls cannot match g=(1-t)q_z+t p for any 0<t<=1, all real z, u in [.08,.09]
and each prescribed compact positive-v interval. The graph radius is existential. The
actual full outgoing solver, both walls and infinite angular tail are kept. New source
escape normalization and all-moment/plane-atom classification close the all-real-center
step. This is a route obstruction, not general CB/SC uniqueness or a counterexample.

Primary fold route: actual seed source columns vanish; no attained rank-two positive-t
fold, signed Hessian, new zero state or protected larger state region. Optional v,
old-local secants/connected-set passage and phase trials do not supply a crossing. The
translation sign error and complete weighted constant-row correction are retained.

Two independent first reports PROVED and one actual fresh **{binding['actual_verdict']}**
bind the precise statement/proof hashes; no other author record inherits acceptance.
NOT_FORMALIZED. {meaning}

First remaining arrow: {gap}
One next decision: {next_decision}

Private additive commit {{{{HEAD}}}}. Read [RESULT](https://github.com/ddd99-debug/single-far-field-root/blob/{{{{HEAD}}}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_103/RESULT.md),
[complete PROOF](https://github.com/ddd99-debug/single-far-field-root/blob/{{{{HEAD}}}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_103/PROOF.md) and REVIEW_COVERAGE there.
Same native lead completed safely; both Goals actually paused. C064/local fork/index,
all frozen evidence and canonical remain unchanged; PR91 unmerged, no public release,
no automatic C104. Archival/CI is not mathematical promotion.
'''
value = {'reviewed_by': 'root_adjudicator', 'grade': 'NO_NEW_TERMINAL_BRIDGE',
    'complete_derivations_and_failures_read': True, 'both_independent_reports_read': True,
    'source_privacy_reviewed': True, 'scope_and_prior_contribution_corrections_read': True,
    'reviewed_native_files': rows, 'reviewed_reports': review['reviewed_reports'],
    'actual_role_rows': roles,
    'actual_service_bindings': [{k: row[k] for k in ('file', 'sha256')} for row in bindings],
    'actual_fresh_status': 'RETURNED_correct', 'actual_fresh_verdict': 'correct',
    'fresh_review_meaning': meaning,
    'independent_review_scope': 'Exact frozen submission02; new nonauthor contexts, no peer/verifier exposure before first reports; root contributed mathematics.',
    'terminal_gap': gap, 'byte_exact_documents': copies, 'documents': documents,
    'issue_comment': issue, 'created_utc': datetime.now(timezone.utc).isoformat()}
save(H / 'FINALIZATION_INPUT.json', value)
print(json.dumps({'documents': list(documents), 'actual_service_bindings': value['actual_service_bindings'],
    'grade': value['grade'], 'new_model_Goal_or_Git_requests': 0}))
