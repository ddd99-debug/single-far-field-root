"""Current C108 root scope and byte bindings; no model, Goal, Git or API calls."""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib

H = Path(__file__).resolve().parent
A = H.parents[1]
G = Path(json.loads((A / 'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T013'
BASE = '775d031945188554f909ac1c3d1db8028b8598ca'
N = '01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
assert not (H / 'FINALIZATION_INPUT.json').exists()

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def save(path, value):
    assert not path.exists(), str(path)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')

local_only = [
    'retrieval/**', 'requests/INITIAL_NATIVE_RECORD.json',
    'authors/*/*MEMORY*.json', 'authors/*/*WEB*.json',
    'authors/*/*SEARCH_ARXIV*.json', 'authors/*/native_receipts*.json',
    'authors/*/native_final_receipts.json', 'authors/P1/REQUEST_OUTPUT_RECEIPTS.json',
    'authors/H/PACKAGE_METADATA_REQUEST_RETURN.json',
]
reviewed = []
for file in sorted(P.rglob('*')):
    if not file.is_file():
        continue
    relative = file.relative_to(P).as_posix()
    # All current mathematical derivations/corrections were read, together with
    # selected actual provenance metadata. This is not a nonauthor verification.
    if file.suffix.lower() in {'.md', '.mmd', '.py', '.ps1', '.diff'} or relative in {
        'ROLE_REGISTRY.json', 'STATE_DELTA.json', 'FINAL_READY.json', 'REQUEST_RECORD.json',
        'authors/H/BYTE_ACCOUNT.json', 'authors/H/SOURCE_BINDING.json',
        'authors/P1/SOURCE_BINDINGS.json', 'authors/P2/SOURCE_BINDINGS.json',
        'requests/FINAL_LIFECYCLE_RECEIPTS.json', 'evidence/FINAL_INTEGRITY.json',
        'evidence/MATH_ALIAS_BINDING.json', 'authors/H/seed_bound_exact_output.json',
        'authors/H/seed_bound_exact_powershell_output.json',
    }:
        raw = file.read_bytes()
        reviewed.append({'path': relative, 'bytes': len(raw), 'sha256': sha(raw),
            'scope': 'Current-stage author derivation, correction, boundary or execution provenance; root scope check, not independent mathematical acceptance.'})

registry = json.loads((P / 'ROLE_REGISTRY.json').read_bytes())
roles = []
for row in registry['authors']:
    assert row['actual_final_received'] and row['actual_close_return_received']
    assert row['previous_status_on_close'] == 'completed' and row['owned_pending'] == 0
    roles.append({'role': row['role'], 'id': row['id'], 'kind': 'AUTHOR',
        'requested_model': row['model_requested'], 'reasoning_effort': row['reasoning_effort'],
        'fork_context': row['fork_context'], 'status': 'closed',
        'backend_execution_identity': 'UNKNOWN'})

documents = {}
documents['RESULT.md'] = r'''# C108 result: known-solution anchors and mechanism discrimination

**CB: UNRESOLVED. SC: UNRESOLVED.** Stage outcome: **CHECKPOINT / NO_NEW_TERMINAL_BRIDGE**. Contribution grade **M**, with old-method applications **N**. No new P1, H1 or P2 claim is established. These labels grade terminal contribution, independently of correctness or novelty.

The same topology Goal and native mathematical lead were used. Three genuinely new fork=false author contexts performed the P1/P2/H competition. The stage did not stop at its first small lemma: P was followed through actual fixed-source response, remote-wall regularity and finite non-small correction tests; H was followed through the complete tail, actual source and finite zero-control core. The native stage reached a concrete researched boundary and closed normally. No C109 is started.

## P: all connecting walls included in the actual plane-wave problem

The finite design joins each central C095 ball-like node to finitely many remote solid tori by a positive-thickness embedded star, including rounded roots, exposed side walls and buried end caps. Its whole material, boundary and exterior are connected. Its boundary has genus N and its material fundamental group is F_N; hence it is CB, not SC when N>=1. The two materials retain a fixed exclusive interior-ball witness of differentness. C107's separate genus-two test remains lawful CB with residual UNDETERMINED; no verdict was changed.

Two proposals were tested on this same object. Retaining the old SECTION and unchanged remote walls fails its actual domain/control assumptions and meets the old C033 shared-wall obstruction. Rebuilding the fluid ports includes all value and conormal data, hidden resonant modes and the entire inhomogeneous outer-sphere plane-wave load. Free port values do not become physical controls. The full outgoing auxiliary correction cancels when the whole material scatters; no additional incident loading is thereby created.

For fixed finite roots/stars and small tube radius epsilon, actual unit-plane responses were compared using the old cutoff/compact-form method, adding the necessary old-wall root recovery. Their H1 error is bounded by C |log epsilon|^(-1/2), plus C eta under a C2-small real ambient deformation. A fixed remote reference wall patch must be EXACTLY unchanged before that ambient deformation. The pulled equation and local W2,4 estimate then yield actual C1 convergence on a smaller root-free collar. Equal far fields would force the two wall graphs to agree there by a phase integral; old C033 propagation then contradicts the exclusive-ball witness.

This screens that specified uniformly small anchored family, including coincident stems. It is an old-method application, not general CB uniqueness, a uniform far-field gap, regularity at shrinking roots, or an exclusion of finite non-small connected realizations. The preserved P2 draft 004 MUST be read with REMOTE_NODE_ADDENDUM_005: arbitrary oscillatory edits merely confined to a thin old-wall collar are outside the corrected scope.

For finite non-small geometry the full joint derivative was tested with each device's own actual normal data and all walls. Neither free outgoing loading, axisymmetric target preservation nor freely assigned ports yields a legal all-mode real correction. No favorable actual residual, near-root, real inverse, nonlinear budget or endpoint was obtained. Absence of this evidence is not an impossibility theorem.

Complete author arguments: [P1 shared geometry](topology_T013/authors/P1/SHARED_MODEL_001.md), [whole response](topology_T013/authors/P1/ROOT_RESPONSE_002.md), [actual stem test](topology_T013/authors/P1/ACTUAL_STEM_TEST_003.md), [finite correction and geometry](topology_T013/authors/P1/GEOMETRY_AND_FINITE_CORRECTION_004.md), [P2 full port/response derivation](topology_T013/authors/P2/P_MECHANISM_DERIVATION.md), [remote-wall argument](topology_T013/authors/P2/REMOTE_NODE_FOLLOWTHROUGH_004.md) and [mandatory scope addendum](topology_T013/authors/P2/REMOTE_NODE_ADDENDUM_005.md). The earlier straight-cylinder record is unsubmitted author research, not a dependency of the selected result.

## H: actual C105 branch, full infinite tail and physical source

The state is the exact positive auxiliary-incident zero-control state S0=s*/4 on the C105 ramified arc. It is an attained SC/CB state in the old SECTION, not a newly extended region or the original-p endpoint. Its incident field remains (1-t)q_z+t p even though c_sec=0.

The author constructs a true outer FLUID collar, within the old analytic forward margin, and keeps the full meridian gauge, true surface/normal factors and complete rows. At the same analytic width the normalized Green remainder gains ONE polynomial order. The conormal at the remote collar loses one order; its exponential return factor pays that loss. This gives an author-level compact-remainder transfer calculation. It does not follow from ordinary unnormalized smoothing or from a field evaluated inside material.

The ordered multipliers Q^(-N) M_f Q^N remain in the principal symbol. The actual phase ratio is nonconstant at the positive state by the reused C102 source-specific argument. A real weakly-null high-mode test proves that replacing its conjugated multiplier by M_f modulo compactness is false. The full symbol calculation and usual Toeplitz index do not exclude a finite-dimensional obstruction. The auxiliary Q control matrix does not substitute for the allowed zero-control parameter core.

An initial seed-symbol majorant omitted |alpha/beta|Q^3 terms. Its original draft is preserved, with a separate repair/diff and exact rational return: 432391892121/64000000000000 < 7/1000. A failed Python invocation is retained as a tool error, not a mathematical rejection. One earlier attempts record was reconstructed after an author overwrite; BYTE_ACCOUNT explicitly says its original hash/byte equivalence is NOT known. No old frozen evidence was rewritten.

The actual bounded-source follow-through retains the center, weighted constant, all tails and real two-row core. A guaranteed-null-source shortcut fails; the source-tail estimate and old arc tangent supply only old local coverage. The calculation produces no H1 protected range, original-p return, new core lower bound or new attained non-small zero-control state.

Complete author arguments: [actual state/operator](topology_T013/authors/H/ACTUAL_STATE_AND_OPERATOR_001.md), [full operator derivation](topology_T013/authors/H/H_OPERATOR_DERIVATION.md), [fluid-collar proof](topology_T013/authors/H/FLUID_COLLAR_GAIN_002.md), [multiplier countertest](topology_T013/authors/H/ACTUAL_MULTIPLIER_COUNTERTEST_003.md), [scope/gauge](topology_T013/authors/H/SCOPE_AND_GAUGE_ADDENDUM_004.md), [repair](topology_T013/authors/H/SEED_BOUND_REPAIR_005.md) and [actual source/core](topology_T013/authors/H/SOURCE_CORE_FOLLOWTHROUGH_006.md).

## Evidence and remaining arrow

Correctness level: **AUTHOR_RESEARCH plus native lead/root checks**. Current independent reviewers: **0, NOT_DISPATCHED_NO_NEW_MATURE_CLAIM**. Current fresh calls/returns: **0, NOT_SUBMITTED_NO_NEW_MATURE_CLAIM**. No current acceptance, inherited verdict or Lean proof is claimed; NOT_FORMALIZED. Novelty of the H structure and exact P family is **NOVELTY_UNRESOLVED**. Standard Toeplitz factorization and old C033/C068/C073 applications are labeled as such. This is not a world-firstness certificate or a reacceptance of C095.

The first terminal gap is actual full-source response -> attainable real all-mode correction with a protected legal nonlinear region. For P it remains open outside the specified small anchored family. For H the first new step would be a critical-width actual outgoing fluid-collar bound with analytic slack on a genuinely attained zero-control region beyond old SECTION; the actual symbol/core and cumulative geometry/source budgets would still have to be controlled.

**Unique next decision:** keep automatic C109 off. If a new finite stage is explicitly authorized, pursue the actual beyond-SECTION critical-width collar on H before repeating the unsupported finite-star correction inference. Discovery may begin without a prevalidated inverse or near-root; missing current control is not a proof of impossibility. No new stage is launched here.

The same Goal was actually paused and read back at 2026-10-04T05:28:31.036246Z; the native turn completed without error and its process exited 0 at {{EXIT_TIME}}. All three authors returned and closed, with no owned pending requests. The old Goal stayed paused unchanged. Backend execution identity and hidden global queue remain UNKNOWN. T0=2026-10-04T04:12:53Z; the 12-hour upper bound is not a minimum duration. Archive/readback/CI are separate from mathematical acceptance.

See [ROOT_READ_SCOPE](ROOT_READ_SCOPE.md), [PRIOR_COMPARISON](PRIOR_COMPARISON.md), [ROOT_ADJUDICATION](ROOT_ADJUDICATION.json), [FINAL_CONTROL_STATE](FINAL_CONTROL_STATE.json) and [RESUME](RESUME.md) for exact source and control limits.
'''
documents['RESUME.md'] = r'''# C108 safe resume point

Same topology Goal/native: 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. Actual status: PAUSED, supported readback. Old multicomponent Goal: 01a080e3-282a-72b1-9b37-66bc1ef76205, paused unchanged. Old multicomponent native lead was not resumed. The topology native turn 01a1052a-41c1-7260-a1b3-343584bd0348 completed normally; process exit 0 at {{EXIT_TIME}}. Three owned author contexts closed, independent reviewers/fresh 0, pending 0; hidden backend queue UNKNOWN. No C109 or wakeup.

Outcome: CHECKPOINT / NO_NEW_TERMINAL_BRIDGE, M/N. CB and SC UNRESOLVED. C107 legal genus-two object remains UNDETERMINED in residual. C105 G1 and all frozen evidence retained. No new current acceptance/formalization/canonical promotion.

Read RESULT first, then the exact topology_T013 P/H derivations. P2 REMOTE_NODE_FOLLOWTHROUGH_004 requires REMOTE_NODE_ADDENDUM_005. H's failed seed-bound draft, repair, exact success/failure returns and BYTE_ACCOUNT are preserved. The attempts-v001 record labeled RECONSTRUCTED is not the original byte object. A present missing estimate is not a false theorem.

P screened only the fixed, uniformly small anchored connecting-star family using old methods and actual collar convergence. Finite non-small original-p matching remains open. H derived a same-width one-order transfer remainder and ordered principal structure on the OLD attained positive auxiliary state; actual source/core follow-through yields only old local bounds. First new H arrow: an attained beyond-SECTION zero-control region with a true critical-width fluid collar and analytic slack. Symbol, real core and legal cumulative budget remain further obligations.

One next decision is to keep automatic C109 off. Future expressly authorized discovery may explore that actual H collar without first proving an inverse or near-root. Do not reinterpret this recommendation as a prerequisite that forbids research.

T0 2026-10-04T04:12:53Z; old stage end bounds are not a new automatic authorization. No new float scattering, optimization, scan, numerical continuation or large interval exhaustion was performed. Same Astra/ultra REQUEST settings were retained; backend identity UNKNOWN. Config/Goal objective/history/counters were not reset.

Fixed parent for this private additive archive: 775d031945188554f909ac1c3d1db8028b8598ca. Publisher fills an immutable commit externally after this file is frozen. Final publication and HTTPS-byte receipts live under runtime/publication locally; postcommit receipt hashes are not claimed to be inside their own commit. Original local HEAD/index/fork and C064/canonical remain separate and unchanged. PR91 is not merged.
'''
documents['PAUSE_HANDOFF.md'] = r'''# C108 actual safe handoff

Research completed; no automatic next stage. Same Goal actually paused through the supported interface, read back at 2026-10-04T05:28:31.036246Z. Main turn completed with error=null; main process exited 0 at {{EXIT_TIME}}. P1/P2/H all returned and closeAgent returned completed, with no owned pending task/service. Independent review and fresh were not dispatched because no new mature carrying object was reached. No pending native shell belongs to this batch. The inaccessible backend/global queue is UNKNOWN, not asserted empty.

The old Goal remained paused with an exactly unchanged supported response. No new Goal/lead, reset, database edit, configuration mutation, installation or normal-service restart. Existing requested Astra/ultra settings retained; backend execution identity UNKNOWN.

Old native evidence audit: all 3,411 frozen old files and four configuration sources match their pre-stage SHA256/bytes. Original local HEAD 006686eddaa0575e1fe113c3b28612000d0020ee and index hash df2c3183d3377a850d1c32ee3852552597572448d9ec554a0f759e177da0fc12 remain the publication guards. The archive uses one additive sibling commit on remote C107 parent, no reset/rebase/force push, no C064, canonical change, public release or PR91 merge.

Mathematical state: CB/SC UNRESOLVED; AUTHOR/M/N, no P1/H1/P2. P finite non-small joint correction and H beyond-SECTION actual critical-width collar remain unproved. Preserve all draft failures, reference-patch scope addendum and recommendation clarification. Future discovery can begin without an already validated inverse; no future stage is dispatched here.
'''
documents['ROOT_READ_SCOPE.md'] = r'''# Root source, scope and privacy check — not independent mathematical acceptance

The outer root read the current P1/P2/H derivations, actual-state/source/core arguments, corrections, rejected author shortcuts and final scope reports. The native lead checked their calculations and complete used dependency arguments. Author source-read coverage files distinguish full proofs, used blocks and navigation-only statements. This root check authorizes exact private archiving of the disclosed evidence; it is not a fresh/non-author verdict.

For historical inputs the root fully read C095 physical_realization and central, C105 statement/core/budget, and the used C095 analytic-foundations gauge/Green/forward block. The native lead read the C105 Parts I–X and complete used C095 modules; author H read the four targeted C102 files. P authors read the actual C033 proof and the specified C068/C069/C072/C073 blocks/full records. The root did NOT re-audit all C095/C105 embedded certificates, programs or public-paper appendices. No old certificate arithmetic or historical acceptance was rerun. Necessary old source aliases retain commit/OID/hash/byte bindings and per-author read scope; possession of an alias is not a full-root-read assertion.

No complete private native event/thread transcript, memory snapshot, raw retrieval response, model reasoning, credential, account identifier or private configuration is exported. Those raw records stay LOCAL_ONLY with hash identities. Current exact mathematical request/return aliases for the small rational check and its failed Python invocation are included. Requested model parameters are distinguished from UNKNOWN backend execution identity. The finalizer independently checks actual child spawn/close events and absence of verifier requests, not model self-identification.

Historical immutable old files/configuration sources passed the actual frozen audit. Within current C108, the original incorrect H seed-bound draft and P2 narrower-hypothesis addendum are retained. H disclosed an overwritten earlier attempts record: its reconstruction is labeled RECONSTRUCTED, with original hash unavailable. This exception must not be erased by the archive's byte equality: readback certifies exact bytes of the present disclosed objects, not restoration of the lost draft.

The effective recommendation is the bound RECOMMENDATION_CLARIFICATION_001. It stops automatic repetition/C109, not discovery without a pre-existing inverse. All new statements here retain author-level correctness, unresolved firstness where applicable and M/N terminal contribution. No hidden new assumption, original-plane endpoint, mathematical acceptance or canonical status is inferred from upload/CI/hash integrity.
'''
byte_docs = {name: name for name in ('P_MECHANISM_DERIVATION.md', 'H_OPERATOR_DERIVATION.md',
    'MECHANISM_SELECTION.md', 'PRIOR_COMPARISON.md', 'ATTEMPTS_AND_LIMITS.md',
    'ROUTE_SELF_REVIEW.md', 'COMPUTATION_ACCOUNT.md', 'DEPENDENCY_GRAPH.mmd',
    'RECOMMENDATION_CLARIFICATION_001.md')}
for name in byte_docs:
    documents[name] = ''

comment = r'''<!-- A01-C108-T -->
C108: known-solution anchors and mechanism discovery — same topology Goal/native, safe closeout.

**CB/SC remain UNRESOLVED. CHECKPOINT / NO_NEW_TERMINAL_BRIDGE; M/N, not P1/H1/P2.** Three new fork=false Astra/ultra-requested authors returned and closed; backend identity UNKNOWN. The old multicomponent Goal/native and frozen C095/canonical evidence were not reactivated or promoted.

P included every connecting root/stem/cap/node in the actual unit-plane problem. Fixed-star complete-response convergence and a fixed remote-wall C1 argument screen only the specified uniformly small anchored family by old C033/C068/C073 methods. The exact reference-patch scope addendum is mandatory. Finite non-small connected matching, all-mode real reachability and legal nonlinear budget remain open. C107's separate genus-two CB test remains lawful, with residual UNDETERMINED.

H used the actual C105 positive zero-control auxiliary-incident state, all infinite tails and real source/core. A true outer fluid collar yields an author-level same-width one-order normalized transfer remainder; the ordered phase multipliers must remain. The actual nonconstant-phase multiplier commutation shortcut is false. The repaired seed majorant and exact rational return are preserved together with the failed invocation and the disclosed reconstructed-draft exception. Source/core follow-through returns only old local coverage, not a new protected region or original-p endpoint.

Correctness: author research plus lead/root checks. Novelty: H structure/exact P family NOVELTY_UNRESOLVED; standard/old tools labeled. Independent reviewers=0 and fresh=0 because no new mature carrying object was reached; no acceptance or Lean proof claimed. Upload/CI are not mathematical verification.

Unique next decision: keep automatic C109 off; a future expressly authorized finite discovery stage may pursue the actual beyond-SECTION critical-width outgoing collar without needing an already validated inverse or near-root. No such new stage is started. Actual supported Goal pause/readback and native exit0 are archived; old Goal remains paused unchanged and no owned request is pending. Hidden global queue UNKNOWN.

Immutable additive archive: `{{HEAD}}`, sole parent `775d031945188554f909ac1c3d1db8028b8598ca`.
[RESULT](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/RESULT.md) contains direct links to all complete author derivations, repairs and scope corrections. [RESUME](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_108/RESUME.md) binds the safe checkpoint. C064, the original local fork/index, old evidence and canonical are unchanged; private repository preserved, PR91 not merged.
'''

inp = {
    'reviewed_by': 'root_adjudicator', 'created_utc': datetime.now(timezone.utc).isoformat(),
    'baseline': BASE, 'grade': 'NO_NEW_TERMINAL_BRIDGE', 'mechanism_grade': 'M',
    'original_targets': {'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED'},
    'correctness_grade': 'AUTHOR_RESEARCH plus native lead/root checks; no current independent acceptance',
    'novelty_grade': 'H structural and exact P-family firstness NOVELTY_UNRESOLVED; standard tools/old-method applications separately labeled',
    'terminal_contribution_grade': 'M/N; no P1/H1/P2, no protected newly attained range or original-plane endpoint',
    'P1_established': False, 'P2_established': False, 'D_established': False, 'H1_established': False,
    'complete_derivations_and_failures_read': True, 'source_privacy_reviewed': True,
    'scope_and_prior_contribution_corrections_read': True, 'actual_role_rows': roles,
    'reviewed_native_files': reviewed, 'reviewed_reports': [], 'actual_service_bindings': [],
    'actual_fresh_status': 'NOT_SUBMITTED_NO_NEW_MATURE_CLAIM', 'actual_fresh_verdict': None,
    'independent_review_status': 'NOT_DISPATCHED_NO_NEW_MATURE_CLAIM',
    'terminal_gap': 'P: actual finite non-small connected-star original-p response to attainable real all-mode correction with nonlinear/legal budget. H: first a critical-width actual fluid-collar estimate with analytic slack on a NEW attained beyond-SECTION zero-control region; then true principal/core, rate and cumulative geometry/source protection.',
    'documents': documents, 'byte_exact_documents': byte_docs, 'issue_comment': comment,
    'root_documents': ['BOUNDARY.json', 'C107_DISPOSITION.md', 'CURRENT_GOAL_OBJECTIVE.md',
        'CURRENT_STAGE_REGISTRATION.md', 'GOAL_BINDING.json', 'INPUT_MANIFEST.json',
        'NATIVE_STAGE_PROMPT.md', 'START_SCOPE_AND_STATE.md', 'USER_TASK.md'],
    'runtime_receipts': ['T0_INPUT_RECEIPT.json', 'FAILED_INPUT_STAGE_001.json',
        'INPUT_SETUP_RECEIPT.json', 'ENTRY_ADAPTATION.json', 'UPSTREAM_READONLY_BOUNDARY.json',
        'UNCHANGED_NATIVE_CONFIG_SOURCES.json', 'OLD_NATIVE_BOUNDARY_HASHES.json',
        'FROZEN_BOUNDARY_READBACK.json', 'ROOT_READ_CHECKPOINT_001.json',
        'ROOT_AUTHOR_COUNTERCHECK_002.md', 'RESOURCE_OBSERVATION_001.json',
        'HORIZON_READONLY_DOCTOR.stdout.txt', 'HORIZON_READONLY_DOCTOR.stderr.txt',
        'HORIZON_READONLY_DOCTOR_EXIT.txt', 'native_execution_001/SAFE_NATIVE_CLOSEOUT.json',
        'ROOT_OPERATIONAL_FAILURES.md'],
    'native_local_only_patterns': local_only,
}
save(H / 'FINALIZATION_INPUT.json', inp)

# Archive only sources actually bound by the current authors or explicit root
# reads. No new corpus enumeration, history replacement or frozen file edit.
deps = {}
def bind(entry, role, scope):
    staged = entry.get('staged_path')
    if not staged:
        return
    file = G / staged
    assert file.is_file(), str(file)
    raw = file.read_bytes()
    assert len(raw) == entry['bytes'] and sha(raw) == entry['sha256'], staged
    key = entry['blob_oid']
    if key not in deps:
        suffix = file.suffix.lower()
        if suffix not in {'.md', '.tex', '.txt', '.json', '.mmd', '.py', '.ps1'}:
            suffix = '.txt'
        deps[key] = {'source': str(file), 'archive': 'dependencies/objects/' + key + suffix,
            'bytes': len(raw), 'sha256': sha(raw), 'bindings': [], 'read_scope': []}
    deps[key]['bindings'].append(entry)
    deps[key]['read_scope'].append({'role': role, 'scope': scope})

for role in ('P1', 'P2'):
    for row in json.loads((P / 'authors' / role / 'SOURCE_BINDINGS.json').read_bytes()):
        entry = row.get('entry') or (row.get('binding') if isinstance(row.get('binding'), dict) else None)
        if entry:
            bind(entry, role, row.get('read_coverage', 'See role SOURCE_READ_COVERAGE/PRIOR_COMPARISON; actual_lines/hash are integrity, not full-read verdict.'))
hb = json.loads((P / 'authors/H/SOURCE_BINDING.json').read_bytes())
for row in hb['manifest_entries']:
    bind(row['binding'], 'H', 'See H SOURCE_READ_COVERAGE: full used module or navigation, not automatic whole-old-packet audit.')
for row in hb['targeted_existing_c107_records']:
    bind(row['index_binding'], 'H', row['H_read_scope'])
manifest = json.loads((A / 'INPUT_MANIFEST.json').read_bytes())
for row in manifest['entries']:
    if row['staged_path'].startswith('inputs/c108/C095/manuscript/') or row['staged_path'] in {
        'inputs/c108/C105/CORE_NORMALIZATION_AND_RANK.md',
        'inputs/c108/C105/NONLINEAR_STEP_AND_BUDGET.md',
    }:
        bind(row, 'root/archive context', 'Necessary frozen manuscript dependency or explicit source-read checkpoint; no new C095 acceptance/compile/certificate replay.')
save(H / 'DEPENDENCY_COPY_PLAN.json', {'schema': 'c108-selected-dependency-copy-plan-v1',
    'baseline': BASE, 'files': list(deps.values()), 'corpus_reenumerated': False,
    'source_index': 'Existing frozen C107 index, targeted exact OIDs only',
    'root_full_read_limit': 'ROOT_READ_SCOPE.md; source alias presence does not prove full-root reading.'})
print(json.dumps({'root_documents': len(documents), 'reviewed_current_objects': len(reviewed),
    'authors': len(roles), 'reviewers': 0, 'fresh': 0, 'selected_dependency_objects': len(deps),
    'dependency_bytes': sum(row['bytes'] for row in deps.values()), 'Git_Goal_API_mutations': False}))
