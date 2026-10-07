"""Freeze root's reviewed C098 result only after actual service and safe closeout.

No model, Goal, Git, account, service or remote operation is performed here.
FINALIZATION_INPUT is root's separately supplied exact evidence adjudication.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

H = Path(__file__).resolve().parent
A = H.parents[1]
G = Path(json.loads((A / 'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T003'
E = A / 'runtime/native_execution_002'
BASE = '48e116a110e3d90f328bc7e7348f45976314e6d2'
LEAD = '01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
OLD = '01a080e3-282a-72b1-9b37-66bc1ef76205'
SH = 'ebf8dd7116e7ac5ecce9aa427ee119926694bab3d7f59caab5d7da31b43b985d'
PH = 'f835fd0446aec157d8ecc8dcb340b77c02c058a3f4aa682b556975b6379b90e2'
PACKET = P / 'submission02_equator'

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def load(path):
    return json.loads(path.read_bytes())

def write(path, text):
    assert not path.exists(), 'Preserve existing final artifact: ' + str(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + '\n', encoding='utf-8', newline='\n')

def save(path, value):
    write(path, json.dumps(value, ensure_ascii=False, indent=2))

def copy(source, destination):
    assert not destination.exists(), destination
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(source.read_bytes())

inp = load(H / 'FINALIZATION_INPUT.json')
assert inp['reviewed_by'] == 'root_adjudicator'
assert all(inp[key] is True for key in ('full_proof_and_revision_diff_read',
    'both_full_original_reviews_read', 'both_revision_addenda_read',
    'actual_service_return_read', 'all_author_scopes_and_failures_read',
    'source_privacy_reviewed'))
assert not (H / 'ALLOWLIST.json').exists()
assert (P / 'FINAL_READY.json').exists()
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
assert new['goal']['objective'] == before['goal']['objective']
assert new['goal']['tokensUsed'] >= before['goal']['tokensUsed']
assert new['goal']['timeUsedSeconds'] >= before['goal']['timeUsedSeconds']
roles = load(P / 'ROLE_REGISTRY.json')
assert len(roles['authors']) == 3 and len(roles['reviewers']) == 2
role_rows = roles['authors'] + roles['reviewers']
assert all(any(word in row['status'].lower() for word in ('closed', 'close_agent called'))
           for row in role_rows)
expected_children = {row.get('id', row.get('thread_id')) for row in role_rows}
closed_children, close_receipts = set(), []
for line in (E / 'native_events.jsonl').open(encoding='utf-8'):
    observation = json.loads(line)
    event = observation['event']
    params = event.get('params', {})
    item = params.get('item', {})
    if (params.get('threadId') == LEAD and event.get('method') == 'item/completed'
            and item.get('type') == 'collabAgentToolCall'
            and item.get('tool') == 'closeAgent'):
        assert item['status'] == 'completed'
        for child in item['receiverThreadIds']:
            assert item['agentsStates'][child]['status'] == 'completed'
            closed_children.add(child)
        close_receipts.append({'at': observation['observed_utc'], 'item_id': item['id'],
            'status': item['status'], 'receiverThreadIds': item['receiverThreadIds']})
assert expected_children == closed_children and len(expected_children) == 5
assert sha((PACKET / 'STATEMENT.md').read_bytes()) == SH
assert sha((PACKET / 'PROOF.md').read_bytes()) == PH
for row in inp['reviewed_reports']:
    raw = (P / row['path']).read_bytes()
    assert sha(raw) == row['sha256']
assert len(inp['reviewed_reports']) == 4
actual_path = P / inp['actual_return']
actual_raw = actual_path.read_bytes()
actual = json.loads(actual_raw)
payload = actual['structuredContent']
assert actual['isError'] is False and payload['verdict'] == 'correct'
assert payload['statement'].encode('utf-8') == (PACKET / 'STATEMENT.md').read_bytes()
assert payload['verification_report']['critical_errors'] == []
assert payload['verification_report']['gaps'] == []
binding = load(A / 'runtime' / inp['actual_binding'])
assert binding['actual_input_exact_packet_match'] is True
assert binding['actual_content_and_structuredContent_exact_archive_match'] is True
assert binding['statement_sha256'] == SH and binding['complete_proof_sha256'] == PH
assert binding['archived_return_sha256'] == sha(actual_raw)
assert binding['observed_total_owned_service_calls'] == 1
assert load(A / 'runtime/FROZEN_BOUNDARY_READBACK.json')['all_exact'] is True
now = datetime.now(timezone.utc).isoformat()
receipt_time = ending['at']

copy(PACKET / 'STATEMENT.md', A / 'STATEMENT.md')
copy(PACKET / 'PROOF.md', A / 'PROOF.md')
copy(P / 'DEPENDENCY_SCOPE.md', A / 'DEPENDENCY_SCOPE.md')
copy(P / 'ATTEMPTS_AND_FAILURES.md', A / 'ATTEMPTS_AND_FAILURES.md')
if (A / 'RESUME.md').exists():
    copy(A / 'RESUME.md', A / 'execution_evidence/ROOT_ACTIVE_RESUME.md')
    (A / 'RESUME.md').unlink()  # Exact former bytes preserved immediately above.

write(A / 'RESULT.md', f'''# C098 / topology T003 — actual K=40 sphere seed excluded

**SOURCE_SPECIFIC_DECISION. CB=UNRESOLVED; SC=UNRESOLVED.**

For every fixed k>0 and d in S², let U_R be the complete actual sound-soft
response of B_R(0) to the coefficient-one plane exp(ik d·x), R=40/k, mathematically
continued to x≠0. The exact newly established statement is

    d·x=0 and 0<k|x|<40  implies  Re U_R(x)<0.

Consequently no bounded open E containing the origin, with closure(E) compactly
inside B_R, can have U_R=0 on its entire boundary. E need not be spherical,
starshaped or axisymmetric for this implication. In particular the proposed smooth
ball-like inner zero wall does not exist. Every smooth E of this scope with
connected exterior has a different complete complex far field from B_R for this
same k,d and unit incident plane. This is exact equality exclusion, not stability.

## New carrying argument and terminal contribution

All angular orders are retained. On the equator, odd orders vanish exactly and
i^(2n)P_(2n)(0)=binomial(2n,n)/4^n is positive. Write
w_l(t)=j_l(t)y_l(40)-j_l(40)y_l(t). Exact coefficient bounds and the radial
energy equation prove that every omitted even term l≥42 has negative real
contribution on the whole interval 0<t<40. The finite l≤40 sum S(t) is therefore
an upper bound for the COMPLETE real field, not a substitute finite-mode field.

The submitted proof establishes S(t)<0 by a center estimate on 0<t≤0.1, exact
directed rational interval bounds on 1221 covering cells of [0.1,39.99], and an
outer derivative estimate on [39.99,40). It includes full BigInt source, rounding
rules, full trigonometric tails, cell variation bounds, the infinite angular-tail
sign, derivative convergence on punctured compact sets and original-plane/outgoing
normalization. The center is never evaluated, and the original zero wall t=40 is
not mislabeled as an interior zero. No largest singular multipole is assumed.

Every enclosing E must exit along any chosen equatorial ray before R. At that
exit point the proved strict sign contradicts the full complex zero-wall condition.
This closes the C097 centered-sphere seed's previously open COMPLETE-wall arrow.
The physical corollary uses equality outside a large ball, Rellich and unique
continuation only through the connected true exterior of E; the sphere's interior
continuation is identified as a mathematical field, not its material's physical field.
The proof needs no simple-axis-root assumption or division by an axis derivative.

It produces no non-diagonal matched pair, controlled near-root or general CB/SC
uniqueness theorem. Nonball sources, other dimensions/scales, nonenclosing and
nonnested geometries are not covered. No worldwide-first claim is made.

## Independent routes, history and literature

The axis author applied the full physical field and certified both axis rays on
5≤kr<40, with endpoint control and full-tail bounds. The central interval 0<kr<5
was not certified by that axis method; it is not claimed as a complete axis theorem.
Degenerate odd-order zeros and the signed negative-axis derivative convention are
retained. The selected equatorial argument bypasses that unfinished axis step.

The third author independently obtained an imaginary-part equatorial sign argument
with a different finite lower sum and tail. This and its failed initial cell-budget
attempt remain AUTHOR_RESEARCH; neither receives the selected proof's acceptance.
The actual original boundary coefficients also refute a global fixed-phase shortcut.
The literature check read the original relevant ball results: the single-incidence
comparison is two balls, whereas the broader 1997 comparison needs two independent
incidences. The inspected 2017 proof was an author-uploaded copy; the publisher PDF
was not obtained. Those results were not used to falsely exclude arbitrary inner shapes.

C097's actual sphere seed and complete C033 were read with their real scopes.
They are historical/method inputs, not inherited verdicts or missing proof premises.
The selected proof supplies its source expansion, continuation and physical return
in full. No C095 inverse/degree, F040, free complex loading, or extra incident wave
is imported. C095 and every frozen historical evidence status remain unchanged.

## Exact review and actual service evidence

Both nonauthor reports independently reconstructed the full theorem and returned
PROVED. R1 recomputed all cells using 130-decimal outward arithmetic with argument
reduction; R2 used independent dyadic 2^512 arithmetic, direct j series and a finite
complex Hankel representation. Each separately checked all coefficients, endpoints
and full coverage. Their exact code, output and input bindings are retained.

Submission01 had documentation defects: one binding filename, the claimed presence
of HTML pages, and one extra terminal LF in each embedded code block. Submission02
corrects only those items and adds the described checksum manifest. Statement,
mathematical assumptions, estimates and external executable bytes are unchanged.
Both same reviewers bound and approved the revised bytes separately; acceptance was
not simply copied. They added no new carrying mathematical premise. Historical-label
exposure is disclosed in their EXPOSURE records; these reviews are not called fully blind.

The existing fresh service was actually called once on exactly the revised statement
and COMPLETE proof, and returned correct at {binding['actual_returned_utc']}, with
empty critical_errors and gaps. Root independently matched the actual MCP arguments
and returned mathematical content to the frozen files. No reviewer verdict was part
of that submission. Archive or process success is not the acceptance evidence.

Statement SHA256: {SH}

Complete proof SHA256: {PH}

Actual mathematical-return SHA256: {sha(actual_raw)}

No Lean/Horizon formal proof or external expert acceptance is claimed:
**NOT_FORMALIZED. Canonical unchanged.**

## Remaining arrow and unique recommended decision

Stop this fixed K=40 sphere seed as a counterexample route. If further research is
authorized, select one genuinely nonspherical source with an established actual
unit-plane response/continuation and attack its complete inner zero wall or complete
two-wall equality, retaining both phases and a legal non-diagonal endpoint. Such a
source-specific closed wall/matching mechanism is still missing. Do not replace this
by blind K=41,42,… trials, a fixed-phase assumption or another partial axis certificate.
This is one recommendation, not an automatic next-stage dispatch.

## Actual closeout

T0=2026-10-02T11:58:38Z; hard end=2026-10-02T23:58:38Z. Safe native process exit
zero was observed at {receipt_time}. Same topology Goal/native {LEAD} is actually
paused and read back. Its creation identity, original objective and cumulative
counters were preserved. Old Goal {OLD} is byte-equal to its paused before-state;
old native was not resumed. Three authors and two reviewers were closed; the only
fresh request returned. No owned task remains pending; hidden upstream queues UNKNOWN.

The initial registration attempt was rejected by the interface's 4000-character
objective limit before any math turn started. The rejected bytes and actual error
are preserved. The successful same-native entry kept the Goal objective unchanged
and registered C098 scope separately. This was not a mathematical rejection or a
simulated resume. No model test, service restart, configuration change or DB edit.

The private additive archive has sole parent {BASE}; C064, local fork/index,
canonical, old evidence and PR91's unmerged state are preserved. Actual commit and
all-file remote readback receipts are reported separately after upload. No public
release, expert contact or automatic C099. Root report frozen at {now}.
''')

control = {'schema': 'c098-final-supported-control-state-v1', 'observed_utc': now,
    'same_goal': new, 'old_goal': old, 'old_goal_byte_equal_before': True,
    'same_native_uuid': LEAD, 'new_goal_created': False, 'new_lead_created': False,
    'old_native_resumed': False, 'createdAt_preserved': True, 'counters_not_reset': True,
    'objective_unchanged': True, 'stage_scope_registered_separately': True,
    'native_turn': {'threadId': LEAD, 'turnId': completed['turn']['id'],
        'status': completed['turn']['status'], 'error': completed['turn'].get('error')},
    'native_process_exit': ending, 'authors_closed': 3, 'reviewers_closed': 2,
    'native_child_close_receipts': close_receipts,
    'owned_verifier_requests': {'started': 1, 'returned': 1, 'pending': 0},
    'hidden_global_queue': 'UNKNOWN', 'original_targets': {'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED'},
    'automatic_C099': False, 'canonical_write': False, 'old_frozen_evidence_changed': False,
    'public_release': False, 'PR91_merge': False}
save(A / 'FINAL_CONTROL_STATE.json', control)
save(A / 'ROOT_ADJUDICATION.json', {'schema': 'c098-root-adjudication-v1',
    'reviewed_by': 'root_adjudicator', 'observed_utc': now, 'baseline': BASE,
    'original_targets': control['original_targets'], 'result_grade': 'SOURCE_SPECIFIC_DECISION',
    'statement_sha256': SH, 'complete_proof_sha256': PH,
    'fresh_actual_verdict': payload['verdict'], 'critical_errors': [], 'gaps': [],
    'actual_return_sha256': sha(actual_raw), 'source_privacy_reviewed': True,
    'complete_evidence_and_failure_history_reviewed': True,
    'minimal_historical_dependencies_reviewed': True, 'fresh_actual_returns_reviewed': True,
    'independent_reports_reviewed': True, 'reviewed_reports': inp['reviewed_reports'],
    'review_metadata_exposure': 'See both EXPOSURE records; not claimed fully blind.',
    'unsubmitted_author_records': 'AUTHOR_RESEARCH; no inherited fresh acceptance',
    'terminal_gap': 'A legal non-diagonal complete original-plane match outside excluded K40 seed',
    'formalization': 'NOT_FORMALIZED', 'canonical_write': False})
write(A / 'RESUME.md', f'''# C098 recovery point

Same topology Goal/native {LEAD} is actually paused and read back. Its owned
finite native process exited zero at {receipt_time}; all three authors and both
reviewers closed, one actual fresh request returned. Old Goal/native unchanged,
old Goal paused. No owned pending work, hidden queues UNKNOWN, no automatic C099.
CB=UNRESOLVED; SC=UNRESOLVED. Continue only on a new explicit authorization.

Read RESULT, exact STATEMENT/PROOF, topology_T003/submission02_equator, both original
reviews and their revision addenda, and topology_T003/{inp['actual_return']}.
Execution evidence independently binds the actual service arguments and return.
The accepted result is Re U_R<0 on the whole punctured equatorial disk for K=40,
hence exclusion of every enclosing strictly inner complete zero wall. This is a
source-specific decision, not general uniqueness or a counterpair. Axis (0,5)
remains uncertified by the independent axis method; the main theorem bypasses it.
Other author records are not promoted. NOT_FORMALIZED, canonical unchanged.

Unique recommended decision: stop this sphere seed and require an actual
nonspherical unit-plane source/continuation with a complete-wall or two-field
matching mechanism. None is claimed established here. No blind nearby-K trial.
Preserve C095/C064, all evidence, original fork/index and PR91.

This recovery point precedes publication. Actual private commit/readback are in
local runtime/publication/PUBLISHED.json and REMOTE_READBACK.json, once present.
''')
write(A / 'PAUSE_HANDOFF.md', f'''# C098 supported safe pause

Same topology Goal {LEAD}: actually paused by supported interface and read back.
Old Goal {OLD}: unchanged and paused. Old native not resumed; no new Goal or lead.
The same native turn completed and its owned process exited zero at {receipt_time}.
Three authors and two reviewers closed; one fresh request returned, none owned
pending. Hidden upstream queue UNKNOWN. No hard kill, DB edit or automatic C099.

The fixed K40 seed is excluded by complete equatorial negativity, but CB/SC remain
UNRESOLVED. Read RESULT and RESUME. Exact native handoff and request/return/state
receipts are preserved in topology_T003 and execution_evidence. Original active
root RESUME was saved before replacement. No old evidence or canonical changed.
''')
write(A / 'ROUTE_SELF_REVIEW.md', '''# C098 route decision

The primary axis approach was genuinely applied to the full source field and
yielded a limited complete-tail certificate on [5,40), with (0,5) unresolved by
that method. No finite-pole order or simple-root shortcut was accepted.
The selected competing route exploited equatorial parity of the actual unit-plane
coefficients, a signed infinite tail and exact whole-interval finite upper bounds.
It closed the complete inner zero-wall question without classifying every axis zero.
Thus this is SOURCE_SPECIFIC_DECISION rather than another pole lemma or sample test.

The independent imaginary-part route is preserved as author research; its initial
budget failure and later argument remain visible. Literature and fixed-phase
countertests blocked shortcuts. Two independent arithmetic reconstructions and an
actual fresh request cover only the selected exact theorem/proof, not all notes.
The revision was documentary; no unseen mathematical repair inherited acceptance.

No legal non-diagonal pair, quantitative stability, cumulative correction or
general CB/SC theorem has been constructed. The unique next decision is to leave
this excluded K40 source and require a genuinely nonspherical actual-source
complete matching mechanism, with both phases, full tails and a legal endpoint.
Changing only K without a new mechanism is not recommended. No next stage is started.
''')
write(A / 'ARCHIVE_GUIDE.md', '''# C098 private archive guide

Start with RESULT, then exact STATEMENT and PROOF. They are byte-identical to
topology_T003/submission02_equator. The proof embeds the complete certificate and
coverage checker, analytic endpoint bounds and signed infinite tail argument.
The frozen packet's REPRODUCTION and BINDING files explain concatenating the exact
certificate text parts to recover the original log and hash. The executable must
write to a NEW output path; do not overwrite frozen evidence.

submission01_equator and submission02's complete revision diff are retained.
reviewers/R1 and R2 preserve full original independent reconstructions, exact
input bindings, independent arithmetic/code/output, exposure disclosures and
separate revision addenda. verifier01 contains the actual prepared/submitted
object and actual returned mathematical payload; execution_evidence independently
binds it to the real native MCP call. Raw native transcripts/_meta/account/config
streams stay local. Mathematical content and structuredContent are exact returns;
normalised isError is explained by the actual completed/error-null binding.

Authors A/B/C records and failures remain under their original evidence levels.
Other author conclusions do not inherit the selected acceptance. INPUT_MANIFEST
pins historical dependencies at the C097 commit; complete formulas needed for the
accepted result are already in the proof. Downloaded public corpora remain local;
identifiers and exact source extracts are provided without copying whole papers.

ARCHIVE_CURATION records every included and local-only source by hash and reason.
The existing guarded private flow creates one additive sibling commit with sole
C097 remote parent, preserves the local HEAD/index/fork and C064 exclusions,
and independently rereads every new remote file at that immutable commit.
PR91 remains unmerged; canonical unchanged. Archive/CI are not math acceptance.
''')
write(H / 'PR_ADDITION_TEMPLATE.md', '<!-- A01-C098-T -->\nC098: #89; CB/SC UNRESOLVED.')
write(H / 'PR_TITLE.txt', load(H / 'SNAPSHOT.json')['pr']['title'])
link = 'https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_098/'
write(H / 'ISSUE_COMMENT_TEMPLATE.md', '''<!-- A01-C098-T -->
C098 / topology T003: SOURCE_SPECIFIC_DECISION, safely paused.

**CB and SC remain UNRESOLVED.** For the complete actual coefficient-one plane-wave
response of B_(40/k)(0), its mathematical continuation satisfies Re U_R(x)<0
whenever d·x=0 and 0<k|x|<40. Hence no bounded open E containing0 and compactly
inside that ball has a complete zero wall for this field, including nonspherical
or nonstarshaped smooth ball interiors. Smooth E with connected exterior cannot
share the sphere's full complex far field for this same fixed incident plane.
This excludes the fixed seed, not all CB/SC geometries and not a stability theorem.

The full angular tail is retained and proved negative; exact outward BigInt
intervals bound a finite upper sum over all 1221 middle cells, with separate
analytic center and outer-wall estimates. The whole actual-source, outgoing and
physical return argument is in the complete proof. It is not finite sampling,
a finite-mode field, or an assumption that all axis roots are simple.

Two nonauthors independently reconstructed the theorem and recalculated every
interval using different arithmetic/formulas. Their documentary objections were
fixed in a separately frozen revision and both rebound the revised bytes. Original
reports, full diff and exposure limits are retained; no complete blindness claim.
One actual fresh request on that complete revised object returned correct with
empty errors and gaps. Root independently bound actual input/return bytes.
NOT_FORMALIZED; no expert approval or canonical promotion is claimed.

The incomplete central axis test and independent imaginary-part alternative
remain AUTHOR_RESEARCH, with failures preserved. Known two-ball theorems were not
misapplied to arbitrary inner shapes. The accepted result closes C097's full
K40 inner-wall arrow, but constructs no matched pair or controlled near-root.
Unique next recommendation: leave this seed and demand an actual nonspherical
unit-plane source/continuation with a complete physical matching mechanism.
No blind adjacent-K search and no automatic C099.

Private additive commit: `{{HEAD}}`; sole parent 48e116a110e3d90f328bc7e7348f45976314e6d2.

''' + '\n'.join('- [' + title + '](' + link + path + ')' for title, path in [
    ('Result and scope', 'RESULT.md'), ('Exact statement', 'STATEMENT.md'),
    ('Complete submitted proof', 'PROOF.md'),
    ('Actual fresh return', 'topology_T003/' + inp['actual_return']),
    ('Certificate reproduction', 'topology_T003/submission02_equator/REPRODUCTION.md'),
    ('Supported final state', 'FINAL_CONTROL_STATE.json')]) + '''

Same topology Goal/native actually paused/read back; old Goal/native unchanged,
all owned children closed, fresh returned. C095/C064, local fork/index, prior
evidence and canonical preserved. PR91 remains draft/open/unmerged. No public
release or expert contact. Upload/readback/CI remain operational evidence only.
''')
print(json.dumps({'root_finalized_utc': now, 'grade': 'SOURCE_SPECIFIC_DECISION',
    'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED', 'same_goal': 'paused',
    'old_goal_unchanged': True, 'native_exit': 0, 'Git_or_remote_mutations': False}))
