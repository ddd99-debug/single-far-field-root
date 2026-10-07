"""Freeze ROOT's actual bounded-stage adjudication after supported safe close.

No Goal/native dispatch, Git mutation, model request, or remote publication.
Archive authorization is distinct from mathematical acceptance.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

B = Path(__file__).resolve().parents[1]
G = B.parents[1] / 'continuation_097/native/generation'
N = G / 'results/c018_topology/T029'
E = B / 'runtime/native_execution_001'
H = B / 'runtime/publication'
BASE = '5efdebc2ad91c9ddda75912f0191c081dcde437f'
UUID = '01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda file: json.loads(file.read_bytes())
now = datetime.now(timezone.utc).isoformat()

def write(name, content):
    target = B / name
    assert not target.exists(), str(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(content, (dict, list)):
        content = json.dumps(content, ensure_ascii=False, indent=2) + '\n'
    target.write_text(content, encoding='utf-8', newline='\n')

done = load(E / 'NATIVE_TURN_COMPLETED.json')
close = load(E / 'SAFE_NATIVE_CLOSEOUT.json')
exited = load(E / 'PROCESS_EXIT.json')
assert done['native_uuid'] == UUID and done['turn']['status'] == 'completed'
assert done['turn']['error'] is None and exited['exit_code'] == 0
assert close['same_goal_native'] == UUID and close['Goal_status'] == 'paused'
assert close['old_unchanged'] is True and close['automatic_next_batch'] is False
assert (N / 'FINAL_READY.json').is_file()

roles = []
for letter in ('A', 'B', 'C'):
    dispatch = load(N / f'prompt_lineage/{letter}_spawn_args.json')
    dispatch_return = load(N / f'prompt_lineage/{letter}_spawn_return.json')
    closing = load(N / f'prompt_lineage/{letter}_close01_return.json')
    assert dispatch['model'] == 'gpt-6-astra'
    assert dispatch['reasoning_effort'] == 'max' and dispatch['fork_context'] is False
    assert ('actual_return' in closing) != ('return' in closing)
    close_result = closing.get('actual_return', closing.get('return'))
    assert 'completed' in close_result['previous_status']
    roles.append({'role': letter, 'actual_spawn_return': dispatch_return,
                  'model_request': 'gpt-6-astra', 'effort_request': 'max',
                  'backend': 'UNKNOWN', 'actual_normal_close': True,
                  'close_receipt': f'topology_T029/prompt_lineage/{letter}_close01_return.json'})

completion = {
    'observed_utc': now, 'native_thread_id': UUID,
    'latest_mathematical_turn_status': 'completed', 'actual_turn': done,
    'all_current_stage_owned_roles_closed': True, 'authors': roles,
    'new_nonauthor_reviewers_dispatched': 0,
    'review_gate': 'No mature new useful carrying application; author reconstruction is not independent acceptance.',
    'supported_same_topology_Goal_status': 'paused',
    'old_Goal_unchanged_paused': True,
    'Goal_and_native_turn_states_distinct': True,
    'native_client_exit_code': exited['exit_code'],
    'safe_close_receipt': 'execution_evidence/native_execution_001/SAFE_NATIVE_CLOSEOUT.json',
    'legacy34478_and_hidden_global_queue': 'UNKNOWN_UNTOUCHED',
    'automatic_next_batch': False, 'forced_termination': False}
write('ROOT_NATIVE_STAGE_COMPLETION.json', completion)

write('README.md', '''# CB-NEXT-02: actual complete-plane zero-wall research checkpoint

CB and SC remain **UNRESOLVED**. This archive contains complete author derivations and actual failed-mechanism tests; it is not a full uniqueness proof or a counterexample.

Read [RESULT](RESULT.md), then [the actual field and second-wall analysis](topology_T029/ACTUAL_FIELD_AND_SECOND_WALL.md), [nearest-prior/contribution table](topology_T029/CLAIM_VS_PRIORS.md), and [attempts and failures](topology_T029/ATTEMPTS_AND_FAILURES.md). Detailed full-source derivations are in topology_T029/authors/B/006-010 and lead/005-008. Reflection and phase-budget arguments are in authors/A/004, authors/C/003,007,008 and root_mathematics/. All are AUTHOR_RESEARCH.

The source is the original coefficient-one plane on a lawful transverse solid torus, major radius 3/k and tube radius 1/k. No complete second real wall, complex zero wall, matching pair, controlled near-root or protected matching range was obtained. The initially proposed thin graph is already excluded by an OLD comparison-domain criterion. Remaining nonrotational, critical, nonnested and asymmetric-first-material mechanisms are not excluded.

Actual native requests used gpt-6-astra/max in the same existing lead and three fresh author contexts. Backend identity is UNKNOWN. New nonauthor reviews were NOT_DISPATCHED; verifier NOT_SUBMITTED; NOT_FORMALIZED. Raw model/event/private streams, live memory and retrieved paper bodies stay LOCAL_ONLY. Visible task/prompts, mathematical arguments, errors, exact bindings and pause receipts are included.

Fixed task commit: fe1d77879d9bb78423e6cb0ac40450b328add1cf. Mathematical parent: 5efdebc2ad91c9ddda75912f0191c081dcde437f. Only this new directory is added on a separate private archive ref. C064, the original local fork/HEAD/index, frozen evidence, canonical, author ref and PR91 are preserved. Supported Goal pause and actual native completion are separate observations; see ROOT_NATIVE_STAGE_COMPLETION and execution_evidence/.
''')

write('RESULT.md', '''# CB-NEXT-02 result — researched mechanism boundary

**CB/SC remain UNRESOLVED. No new physical matching state or protected matching range was attained.**

The actual first material is the transverse solid torus of major radius 3/k and tube radius 1/k, with the same fixed original k,d and coefficient-one p. Its complete exterior field is U_A=p+P_A[-p|boundary A]. Material, boundary and exterior are connected (CB); this solid torus is not SC. No auxiliary illumination, free Green loading or reduced angular cutoff was retained.

The main attempt passed from the OLD excluded thin graph to the complete nonsymmetric source problem. Projected shell fields carry the actual q_B[p]=partial_nu p-Lambda_B p normal layer. Every sufficiently high mode is forced; separate modal zero traces are absent. The full correlated shell/exterior pair has ordinary fixed-geometry control, including its whole eigenspace, but inserting the actual original-plane source returns exactly U_A|Sigma. It does not construct a wall or reduce its remaining phase. This corrects the proposed inference that weak radiation alone would negate all strong control.

Secondary author deductions were saved with their full conditions:
- M006/B010 obtain a positive angular-oscillation times area floor for hypothetical exact matched graphs in a protected region. The source ratio is unevaluated and general CB has no area ceiling. This is not an upper correction bound or a new matching range.
- A004/C003 require reflection-breaking whole zero walls to pay a disconnecting critical locus under their regular-part assumptions. Critical walls and reflection-symmetric nonrotational walls remain allowed.
- ROOT's phase/mirror-distance estimate was fully reconstructed by the same author C. A unique equivariant real-root chart already has zero mirror distance. Therefore this otherwise conditional cost tool gives no control over the unresolved even nonrotational phase. Its direct full-trace form also lacks a supplied useful geometry with protected normal/Hessian/gap data.

The first still-unproved arrow is actual U_A -> a complete real-component wall beyond the rejected collar, with paid fluid, embedding and normal margins, or a direct solution of both real zero-wall equations. The full remaining phase and legal nonlinear geometric cost remain unpaid. No actual candidate is assumed merely from forward solvability, spectral multiplicity or a conditional bound.

Four-axis assessment:

| Axis | Actual disposition |
|---|---|
| Correctness | AUTHOR_RESEARCH and author cross-checks only; no new independent acceptance |
| Novelty | OLD/standard interfaces identified; broader corpus/world novelty UNKNOWN |
| State/coverage | No new pair, near-root, complete wall or protected matching region |
| CB terminal contribution | No original terminal gap closed; precise failures of proposed source/phase inferences saved |

No mature new useful carrying application was established, so two new nonauthor reviewers were not dispatched. The known-denied verifier/memory services were not retried; verifier NOT_SUBMITTED; NOT_FORMALIZED. T028's generator acceptance is preserved only in its old exact scope and does not certify this work.

**Single recommended decision:** freeze automatic extension of this unsupported torus real-wall chart. Do not continue adding source-budget or mirror-variant lemmas without new actual complete-wall/phase input. This is a researched route boundary, not a proof that all such walls are impossible and not a requirement that future discovery already possess an inverse or near-root.

Actual derivations, prompt revisions, tool/navigation failures and request/pause receipts are archived separately. The same topology Goal is actually paused by supported set/get, the old Goal is unchanged, the finite native turn completed normally, and all three owned authors were normally closed. Historical handles/global queues remain UNKNOWN. No next batch is started. Private archival or policy success is not mathematical promotion.
''')

write('RESUME.md', '''# Same topology Goal: safe recovery point

CB-NEXT-02 is CHECKPOINT/AUTHOR_RESEARCH; CB and SC remain UNRESOLVED. Read RESULT, ROOT_NATIVE_STAGE_COMPLETION, topology_T029/ACTUAL_FIELD_AND_SECOND_WALL, CLAIM_VS_PRIORS, ATTEMPTS_AND_FAILURES, ROUTE_SELF_REVIEW and PAUSE_HANDOFF. Read the precise supporting proof before using any conditional estimate; no T029 acceptance exists.

The current torus response used the original unit plane throughout. The thin h<1/(2k) graph was OLD-excluded. Larger graph regions are conditional tests, not near-roots. Complete forward source control returns the existing U_A trace; it is not physical controllability. Mirror cost is vacuous in the natural equivariant real-root chart. Neither phase-floor tool supplies a new real wall or nonlinear correction.

First open arrow: a source-supported complete real-component wall with full legal margins, or direct complete two-real matching. Critical, nonrotational, nonnested and asymmetric-first-material cases remain open. Do not presume arbitrary shell dimension, real inverse, auxiliary-source freedom, Taylor convergence or complete endpoint topology.

Single decision: stop automatic expansion of this unsupported chart. Any later explicitly authorized discovery retains all history and may explore without an already validated inverse/near-root. No automatic next batch, hidden monitor or wakeup is promised.

Same topology association/native UUID: 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611, separately checked through supported interfaces. Old Goal association: 01a080e3-282a-72b1-9b37-66bc1ef76205, unchanged. The Goal interface had no resume operation; a bounded native turn ran while its control-plane Goal remained paused, and supported pause/get was performed again on completion. Current owned roles closed; native turn completed/client exited normally. Legacy34478 and global queues remain UNKNOWN.

Original T0 2026-10-07T10:50:51Z; hard limit13:50:51Z including archive. No inherited old budget, counter reset, new Goal/platform/model test, configuration change, permission bypass, float scattering/optimization/scan/continuation, Lean, C064 push, canonical edit or PR merge. Fixed task fe1d77879d9bb78423e6cb0ac40450b328add1cf and math parent5efdebc2ad91c9ddda75912f0191c081dcde437f are retained with exact input bytes and manifest. See post-publication receipt for the actual private archive commit/readback; archive is not acceptance.
''')

write('STATE_DELTA.json', {
    'observed_utc': now, 'stage': 'CB-NEXT-02', 'math_parent': BASE,
    'task_commit': 'fe1d77879d9bb78423e6cb0ac40450b328add1cf',
    'stage_disposition': 'CHECKPOINT_AUTHOR_RESEARCH', 'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED',
    'actual_source': 'original unit plane on transverse solid torus (3/k,1/k)',
    'new_second_complete_real_walls': 0, 'new_complex_zero_walls': 0,
    'new_original_plane_pairs': 0, 'new_controlled_nearroots': 0,
    'new_protected_matching_ranges': 0, 'actual_state_range_increment': 'NONE',
    'new_original_terminal_gap_closed': False,
    'new_independent_acceptance': False, 'nonauthor_reviews': 'NOT_DISPATCHED_NO_MATURE_USEFUL_APPLICATION',
    'verifier': 'NOT_SUBMITTED', 'formalization': 'NOT_FORMALIZED',
    'known_denials_retried': False, 'old_acceptance_promoted': False,
    'same_goal_pause_supported_and_observed': True, 'old_goal_unchanged_paused': True,
    'native_turn_completed_normally': True, 'current_owned_roles_closed': True,
    'backend': 'UNKNOWN', 'legacy_handles_hidden_global_queue': 'UNKNOWN_UNTOUCHED',
    'automatic_next_batch': False, 'canonical_write': False,
    'new_float_scattering_optimization_scan_continuation': 0})

write('DEPENDENCY_GRAPH.mmd', '''flowchart TD
  T[Exact task fe1d778 and manifest] --> M[Same native M + three Astra max authors]
  OLD[5ef baseline packet002 and erratum: frozen] --> S[Scoped prior screening]
  P[Original fixed unit p] --> U[Actual complete U_A on lawful CB torus]
  S --> K[Complete shell kernel and outgoing Cauchy pair]
  U --> K
  K --> F[Actual source solve returns U_A trace: no free physical loading]
  U --> H[Nonrotational all-mode actual normal-layer forcing]
  H --> C[Conditional oscillation area budget; useful ratio unpaid]
  U --> R[Reflection and full phase cost author tools]
  R --> G[Equivariant real-root chart: mirror defect already zero]
  F --> B[No attained complete real wall or phase correction]
  C --> B
  G --> B
  B --> Q[CHECKPOINT; CB and SC UNRESOLVED]
  Q --> Z[Supported same Goal pause and private exact archive]
''')

roots = ['README.md', 'RESULT.md', 'RESUME.md', 'STATE_DELTA.json', 'DEPENDENCY_GRAPH.mmd',
         'BOUNDARY.json', 'CURRENT_GOAL_OBJECTIVE.md', 'GOAL_BINDING.json', 'DEPENDENCY_INPUTS.json',
         'INPUT_MANIFEST.json', 'TASK_BYTES_VALIDATED.json', 'NATIVE_STAGE_PROMPT.md',
         'ROOT_NATIVE_STAGE_COMPLETION.json', 'ROOT_ADJUDICATION.json', 'CHECKSUMS.sha256',
         'PRESERVATION_BASELINE.json']

inputs = []
for file in sorted((B / 'INPUTS').rglob('*')):
    if file.is_file():
        raw = file.read_bytes()
        inputs.append({'path': file.relative_to(B).as_posix(), 'bytes': len(raw), 'sha256': sha(raw)})
write('INPUT_MANIFEST.json', {
    'task_commit': 'fe1d77879d9bb78423e6cb0ac40450b328add1cf', 'math_parent': BASE,
    'exact_task_manifest_inputs': inputs,
    'validation': 'TASK_BYTES_VALIDATED.json',
    'exact_minimal_prior_copies': 'dependencies/EXACT_DEPENDENCY_COPY_MANIFEST.json',
    'hashes_are_not_semantic_reading': True})

pins = {}
for file in sorted(N.rglob('*')):
    if file.is_file() and file.suffix.lower() == '.md' and 'sources' not in file.relative_to(N).parts:
        pins[file.relative_to(N).as_posix()] = sha(file.read_bytes())
write('ROOT_ADJUDICATION.json', {
    'observed_utc': now, 'reviewed_by': 'root_adjudicator', 'canonical_write': False,
    'source_privacy_reviewed': True, 'complete_evidence_and_failure_history_reviewed': True,
    'minimal_historical_dependencies_reviewed': True,
    'scope_and_prior_contribution_corrections_read': True,
    'source_scope': 'Full current printed mathematical arguments, visible dispatches and error/final records; full eleven mandatory baseline inputs and scoped phase059 statement/proof. Retrieved paper statement/proof read, whole paper partial. Broader C081 ancestry not re-audited or newly accepted. Raw/live/private streams excluded.',
    'read_repair': 'Aggregate B documentary display was truncated and reread separately without truncation; no FULL claim rests on hashes or omitted text.',
    'pins_are_integrity_not_semantic_reading': True, 'native_mathematical_document_pins': pins,
    'mathematical_disposition': 'AUTHOR_RESEARCH; no new independent acceptance',
    'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED',
    'current_secondary_tools': 'Conditional actual angular/source and phase/reflection cost; no supplied useful physical application',
    'actual_state_range_increment': 'NONE', 'terminal_contribution': 'No original terminal gap closed',
    'whole_corpus_world_novelty': 'UNKNOWN', 'fresh_service': 'NOT_SUBMITTED',
    'nonauthor_reviews': 'NOT_DISPATCHED', 'formalization': 'NOT_FORMALIZED',
    'new_carrying_accepted_proof_or_repair': False,
    'publication_is_not_mathematical_promotion': True})

proof_files = [f for f in sorted(N.rglob('*')) if f.is_file()
               and f.suffix.lower() in ('.md', '.mmd', '.sha256')
               and 'sources' not in f.relative_to(N).parts]
lines = [sha(f.read_bytes())+'  topology_T029/'+f.relative_to(N).as_posix() for f in proof_files]
lines += [sha((B / name).read_bytes())+'  '+name for name in roots if name != 'CHECKSUMS.sha256']
write('CHECKSUMS.sha256', '\n'.join(lines)+'\n')

publication_sources = [
    'runtime/publication/cb_next_02_contract.py', 'runtime/publication/publish_private_ref.py',
    'runtime/publication/curate_cb_next_02.py', 'runtime/publication/curate_cb_next_02_v002.py',
    'runtime/publication/curate_cb_next_02_v003.py', 'runtime/publication/adapt_existing_publication.py',
    'runtime/publication/review_exact_whitespace.py', 'runtime/check_frozen_preservation.py',
    'runtime/finalize_root_documents.py', 'runtime/finalize_root_documents_v002.py', 'runtime/launch_native.py',
    'runtime/setup_stage.py', 'runtime/setup_stage_v002.py',
    'runtime/save_startup_evidence.py', 'runtime/snapshot_remote.py', 'runtime/read_fixed_task.py',
    'root_mathematics/001_ACTUAL_PHASE_REFLECTION_DEFECT_PROPOSAL.md',
    'root_mathematics/002_APPLICATION_GATE_AND_FULL_TRACE_VARIANT.md']
assert all((B / name).is_file() for name in publication_sources)
write('runtime/publication/ROOT_FINAL_MANIFEST.json', {
    'baseline': BASE, 'root_documents': roots,
    'owner_receipts': ['NATIVE_TURN_STARTED.json', 'NATIVE_TURN_COMPLETED.json',
                       'SAFE_NATIVE_CLOSEOUT.json', 'PROCESS_EXIT.json'],
    'runtime_receipts': ['ENTRY_ADAPTATION.json', 'publication/SNAPSHOT_RECEIPT.json', 'publication/PUBLICATION_ADAPTATION.json',
                         'publication/CURATION_PRIVACY_ADDENDUM.json',
                         'publication/CURATION_MEMORY_EXCLUSION_ADDENDUM.json'],
    'publication_sources': publication_sources, 'approved_native_record_names': [],
    'private_raw_streams_or_live_memory_included': False})

write('runtime/publication/ISSUE_COMMENT_TEMPLATE.md', '''<!-- A01-CB-NEXT-02 -->
CB-NEXT-02 completed as a bounded AUTHOR_RESEARCH checkpoint; CB/SC remain UNRESOLVED. No complete second real wall, complex zero wall, original-plane matching pair, controlled near-root or protected matching range was attained.

The same actual unit plane illuminated a transverse solid torus (major3/k, tube1/k). The full nonrotational system retains the actual normal layer and every mode. Complete fixed-geometry source control returns the existing U_A trace, not a geometric correction. The conditional oscillation-area and whole-phase/mirror-cost tools have no paid useful application; the natural equivariant real-root chart already has zero mirror defect, leaving its full even phase unresolved. OLD thin/rotational exclusions are not registered as new rigidity.

No mature new useful carrying application justified two new nonauthor contexts. Current deductions remain AUTHOR_RESEARCH; verifier NOT_SUBMITTED, NOT_FORMALIZED. Old generator acceptance is preserved in its exact scope and not inherited. First open arrow is source-supported complete-wall/full-phase realization with legal geometry. Single decision: stop automatic expansion of this unsupported chart; no next batch.

Exact private archive: [RESULT](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_124/CB_NEXT_02/RESULT.md), [complete actual-field analysis](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_124/CB_NEXT_02/topology_T029/ACTUAL_FIELD_AND_SECOND_WALL.md), and [failure/prior map](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_124/CB_NEXT_02/topology_T029/CLAIM_VS_PRIORS.md).

Same topology Goal actually paused/read back through supported interfaces; old Goal unchanged. Native finite turn and three owned authors completed/closed normally. Unrelated historical handles/global queue UNKNOWN, untouched. The separate private archive adds only this stage, preserving C064, local fork/HEAD/index, old evidence, canonical, author ref and draft unmerged PR91. Private upload or policy success is not mathematical promotion.
''')

print(json.dumps({'root_documents_saved': len(roots), 'actual_native_turn': done['turn']['id'],
                  'authors_normally_closed': len(roles), 'same_topology_goal': 'paused',
                  'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED', 'new_independent_acceptance': False,
                  'new_remote_writes': 0}, ensure_ascii=False))
