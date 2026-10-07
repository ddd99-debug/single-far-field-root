"""Save ROOT's exact bounded-stage adjudication ONLY after actual supported safe closure.

No native/model/Goal/Git/remote operations. Archive approval is not mathematical promotion.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

B = Path(__file__).resolve().parents[1]
G = B.parents[1] / 'continuation_097/native/generation'
N = G / 'results/c018_topology/T030'
E = B / 'runtime/native_execution_001'
H = B / 'runtime/publication'
BASE = '1e7a67d9cca2abd19621d2a1ce2d02bed1f4ee36'
TASK = '764da1e6ab5b8caeeeb7d912a82d4315f2e4cbcd'
UUID = '01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda file: json.loads(file.read_bytes())
now = datetime.now(timezone.utc).isoformat()

def write(name, content):
    file = B / name
    assert not file.exists(), str(file)
    file.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(content, (dict, list)):
        content = json.dumps(content, ensure_ascii=False, indent=2) + '\n'
    file.write_text(content, encoding='utf-8', newline='\n')

done = load(E / 'NATIVE_TURN_COMPLETED.json')
close = load(E / 'SAFE_NATIVE_CLOSEOUT.json')
exited = load(E / 'PROCESS_EXIT.json')
assert done['native_uuid'] == UUID and done['turn']['status'] == 'completed'
assert done['turn']['error'] is None and exited['exit_code'] == 0
assert close['same_goal_native'] == UUID and close['Goal_status'] == 'paused'
assert close['old_unchanged'] is True and close['automatic_next_batch'] is False
assert (N / 'FINAL_READY.json').is_file()
review = load(B / 'ROOT_REVIEW_ADJUDICATION_002.json')
assert review['reviewed_by'] == 'root_adjudicator'
assert review['object'] == 'topology_T030/candidate002: conclusions1-4 only'
assert review['independent_native_reconstruction_supported'] is True
assert review['carrying_repairs_required'] is False
assert review['fresh_service'] == 'NOT_SUBMITTED' and review['canonical_write'] is False
for row in load(N / 'candidate002/FROZEN_BINDING.json')['files']:
    raw = (N / 'candidate002' / row['path']).read_bytes()
    assert len(raw) == row['bytes'] and sha(raw) == row['sha256'], row['path']
for role, digest in review['initial_report_sha256'].items():
    assert sha((N / 'reviews' / role / 'INITIAL_REPORT.md').read_bytes()) == digest

roles = []
for role in ('A', 'B', 'C', 'R1', 'R2'):
    args = load(N / f'prompt_lineage/{role}_spawn_args.json')
    spawned = load(N / f'prompt_lineage/{role}_spawn_return.json')
    close_args = load(N / f'prompt_lineage/{role}_close_args.json')
    closed = load(N / f'prompt_lineage/{role}_close_return.json')
    assert args['model'] == 'gpt-6-astra' and args['reasoning_effort'] == 'max'
    assert args['fork_context'] is False
    spawn_result = spawned.get('return', spawned.get('actual_return'))
    close_result = closed.get('return', closed.get('actual_return'))
    assert close_args.get('args', close_args)['target'] == spawn_result['agent_id']
    assert 'completed' in close_result['previous_status']
    roles.append({'role': role, 'native_uuid': spawn_result['agent_id'],
        'model_request': args['model'], 'effort_request': args['reasoning_effort'],
        'fork_context': False, 'backend': 'UNKNOWN', 'actual_normal_close': True,
        'spawn_receipt': f'topology_T030/prompt_lineage/{role}_spawn_return.json',
        'close_receipt': f'topology_T030/prompt_lineage/{role}_close_return.json'})

write('ROOT_NATIVE_STAGE_COMPLETION.json', {
    'observed_utc': now, 'native_thread_id': UUID,
    'latest_mathematical_turn_status': 'completed', 'actual_turn': done,
    'all_current_stage_owned_roles_closed': True, 'roles': roles,
    'new_nonauthor_reviewers_dispatched': 2,
    'review_gate': 'Two fresh isolated native nonauthors reconstructed frozen candidate002 conclusions1-4; no service acceptance or terminal solution.',
    'supported_same_topology_Goal_status': 'paused', 'old_Goal_unchanged_paused': True,
    'Goal_and_native_turn_states_distinct': True, 'native_client_exit_code': exited['exit_code'],
    'safe_close_receipt': 'execution_evidence/native_execution_001/SAFE_NATIVE_CLOSEOUT.json',
    'legacy34478_and_hidden_global_queue': 'UNKNOWN_UNTOUCHED',
    'automatic_next_batch': False, 'forced_termination': False})

write('README.md', '''# CB-NEXT-03 — whole-wall/support and real-localization checkpoint

CB and SC remain UNRESOLVED. The exact conditional theorem in candidate002 has two independently bound fresh native nonauthor reconstructions; this is not fresh-service acceptance, formalization, a physical counterexample, or general uniqueness.

Read [RESULT](RESULT.md), then [the exact statement](topology_T030/candidate002/STATEMENT.md), [complete proof](topology_T030/candidate002/PROOF.md), and the two actual isolated [R1](topology_T030/reviews/R1/INITIAL_REPORT.md) / [R2](topology_T030/reviews/R2/INITIAL_REPORT.md) reports and their bindings. The full carrying C033 and minimal targeted priors are supplied inside candidate002. Follow-through drafts remain AUTHOR_RESEARCH outside the four reviewed clauses.

The input is a hypothetical lawful distinct connected-material, connected-entire-boundary pair, illuminated by the same original fixed unit plane. No actual matching pair, complete new zero wall, controlled near-root or protected matching region was created. The theorem makes the actual compact difference carry both whole walls in a connected support and forbids a nonconstant exact REAL scalar localization without a volume commutator. Hidden fluid and complete actual source layers are retained.

The local finite-order/common-patch and complete-source cutoff engines are OLD. Current scope concerns the smaller actual support S and same-side hidden patches. The real weighted identity is elementary; worldwide/whole-corpus novelty remains UNKNOWN. Filled-K connectedness for connected materials is already an old C084 consequence. None of these refinements provides a new geometric uniqueness region.

Actual native requests used gpt-6-astra/max for the same lead, three new authors, and two genuinely new nonauthors, with peak four owned open contexts; backend concurrency/identity UNKNOWN. All five roles were observed completed and normally closed. The main turn completed/client exited normally, supported same-Goal pause was read back, and the old Goal remained unchanged. No new Goal, permission bypass, denied-service retry, model test, configuration change, floating scattering/optimization/scan/continuation, or Lean was performed.

Task commit764da1e6ab5b8caeeeb7d912a82d4315f2e4cbcd and math parent1e7a67d9cca2abd19621d2a1ce2d02bed1f4ee36 are retained with exact task/manifest bytes. Only this stage is added on a separate private archive ref. C064, fork/HEAD/index, frozen evidence, canonical, author ref and unmerged PR91 remain unchanged. Private archival is not mathematical promotion.
''')

write('RESULT.md', '''# CB-NEXT-03 result

CB and SC remain UNRESOLVED. No actual counterpair, complete second zero wall, controlled near-root or new protected matching range was obtained.

For a hypothetical ACTUAL distinct lawful CB pair D1,D2 with the same fixed k,d and coefficient-one p=exp(ik d.x), let Wj be each total field's mathematical extension by zero into its OWN material, V=W1-W2, and S=supp(V). Each material, ENTIRE boundary and own exterior is connected; arbitrary allowed genus, contacts, nesting and hidden common fluid remain. Only the scattered parts are outgoing.

The frozen independent validation object proves exactly:

1. Both complete original walls lie in S. V cannot be silent in an ambient neighborhood of any original-wall point.
2. S is nonempty, compact and connected.
3. On a common SAME-MATERIAL-SIDE open wall patch, the actual q1-q2 cannot vanish on an open subpatch, including a patch facing bounded hidden common fluid. This is not pointwise nonvanishing or a uniform bound.
4. For REAL smooth compact chi, the exact identity (Delta+k^2)(chi V)=chi(Delta+k^2)V forces chi to be one real constant on S, hence chi V=bV. This only excludes exact scalar localization with no added volume source.

The new scope bridge first derives equality on a PARTICULAR common-fluid component J from local actual silence, instead of inheriting equality on hidden fluid from the far field. Complete old C033 finite boundary order and tangent-sheet propagation then use each ENTIRE connected wall. Whole-wall inclusion permits clopen separation of ALL compact support, not selection of an isolated component. A one-source separation is compared with the mathematical global field Wj-p; its physical scattered meaning is used only on Gj. The REAL localization adds the weighted identity integral |V|^2|grad chi|^2=0 and the same complete actual-source contradiction. Every original source, hidden field, angular mode and outgoing condition remains.

Two genuinely new NONAUTHOR native contexts R1/R2 independently reconstructed all four clauses, including the complete C033 signs, moving center, weight comparisons, dyadic bound, harmonic lift, actual-source allocation, and real-energy argument. Both found no carrying gap and required no repair. R1's PROVED is scoped informal correctness; R2's CHECKPOINT is the stage disposition. They are not contradictory findings, verifier-service returns or CB completion. Their immutable initial reports, exact hashes, read ranges, disclosed historical labels, actual completed returns and normal closures are retained. Fresh service NOT_SUBMITTED; NOT_FORMALIZED.

The construction competitor and its counterattacks were actually tested:

- Complete rough own-fluid pocket and resonance equations retain both hidden Cauchy datasets. The fixed-geometry observation/angle estimates can force a positive V norm, which is compatible with nonzero compact V; they do not exclude or realize the physical sources.
- Full hidden-fluid Green energy and all-angle source moments reduce to existing matching identities. No sign contradiction survives retaining both actual fields. In the no-common-open-wall case, source support non-silence is already automatic after complete physical matching, not an extra coefficient equation.
- The explicit two-cup SC geometry has a hidden component but is already excluded by an OLD size criterion. Its arithmetic/topological diagnostics are calibration, not a new candidate or exclusion range. No modified scale/angle search was performed.
- Exact nonconstant REAL multiplicative cutoff/reassembly, while keeping only old wall layers, is blocked by clause4. This does not rule out recomputing fields and sources on new walls, complex multipliers, nonmultiplicative construction or approximate localization. No quantitative approximate-commutator cost is proved.

Prior accounting: C033 and C097 provide the old local mechanism; C097's printed theorem is exposed-only. C084 already supplies actual-source cutoff/nonempty-hybrid machinery and connected filled K for connected materials. S is a different smaller object, not connected int(S), a thick bridge, or a CB-preserving regrouping theorem. C088 already separates actual from free source densities. No external GL86 result, old verdict or F040 is newly imported; no world-first or whole-corpus novelty is claimed.

| Axis | Actual outcome |
|---|---|
| Correctness | Candidate002 conclusions1-4 independently reconstructed by two isolated native nonauthors, followed by scoped ROOT adjudication |
| Novelty | Scoped whole-wall/support and hidden-patch refinement of OLD tools; elementary real-localization addition; broader novelty UNKNOWN |
| Actual state/range | NONE: no matched physical geometry, near-root, new inverse or protected matching region |
| CB terminal contribution | Necessary static restriction and rejection of exact source-preserving scalar reassembly; no original terminal gap closed |

First still-unproved arrow: exclude or realize a connected nonzero actual compact difference satisfying ALL original-p source normals, full own-wall zeros, hidden-pocket Cauchy data and legal connected topology. Source/support restrictions and positive norm do not supply that arrow.

Single recommended decision: stop automatic support/norm or scalar-cutoff expansion at this researched boundary. Any separately authorized next discovery should require a genuinely nonmultiplicative complete-wall/source realization mechanism or a new static incompatibility of these same actual sources. No inverse/near-root is required before exploration, but it must not be assumed.

The stage closes because the competing physical bridges were tested without a further executable realization estimate, not because the first small theorem received a favorable review. Supported same-Goal pause and normal native completion are separately recorded. The original goal is not marked complete, no next batch is scheduled, and unrelated historical handles/global queues stay UNKNOWN/untouched. Archive, hashes, policy or CI are not mathematical promotion.
''')

write('RESUME.md', '''# Same topology Goal — exact safe recovery point

CB-NEXT-03 is a reviewed conditional checkpoint; CB/SC remain UNRESOLVED. Read RESULT, ROOT_NATIVE_STAGE_COMPLETION, ROOT_REVIEW_ADJUDICATION_002, candidate002's exact statement/full proof/complete C033, both isolated initial reports and bindings, then the native PAUSE_HANDOFF and ROUTE_SELF_REVIEW. Follow-through author files inherit no four-clause review verdict.

The source is the SAME original fixed unit plane, under a hypothetical actual CB pair. Both whole walls must belong to connected supp(V), and SAME-side common patches cannot be relatively silent, including hidden ones. Opposite-side source cancellation is outside that assertion. An exact real source-preserving scalar localization is constant. No connected interior, positive bridge width, source-support equality, actual counterpair, new geometric exclusion region, quantitative inverse or nonlinear correction is obtained.

Reuse complete C033 and exact C097/C084/C088 scope. Filled-K connectedness is OLD for connected materials; multi-component recombination is not an internal CB construction. The two-cup test is already size-excluded. Complete source moments/hidden-energy substitutions are automatic identities; positive pocket norm is not impossibility. Do not return to unsupported transverse-torus/source-only/mirror expansion, scalar cutoffs, or angle/size variants as automatic next tasks.

First remaining arrow is complete actual source/Cauchy incompatibility OR lawful realization beyond these restrictions. Single decision: close automatic support/norm/scalar-localization expansion; future discovery needs new nonmultiplicative complete-wall physics or a new same-object static conflict, without requiring a validated idea before exploration.

Same topology/native UUID01a0fb2c-a632-7ac3-bb69-45d6ec7d9611 and old Goal01a080e3-282a-72b1-9b37-66bc1ef76205 were checked separately through supported interfaces. The Goal interface has no resume operation: the authorized bounded native turn ran while the control-plane Goal remained paused; supported pause/get was performed again after normal completion. All three authors and two new nonauthors completed and were normally closed; the main client exited0. Hidden backend/global queues and legacy34478 remain UNKNOWN, not claimed closed.

Unified T0=2026-10-07T13:49:08Z, hard end16:49:08Z including archive; no budget/counter reset. Exact task764da1e6ab5b8caeeeb7d912a82d4315f2e4cbcd and math parent1e7a67d9cca2abd19621d2a1ce2d02bed1f4ee36 retained. No new Goal/platform/service, config/account/permission change, model test, denied-service retry, floating scattering/optimization/scan/continuation or formalization. Visible prompts, revisions, failed attempts and actual returns are archived; private/raw streams and author-declared LOCAL_ONLY material are excluded with exact digest inventory. Missing original setup-command source is not reconstructed as a historical original.

Private archive is additive on its own ref; C064, fork/HEAD/index, old accept/reject evidence, canonical, author ref and PR91 remain unchanged. See post-publication actual readback receipt for the immutable commit. No automatic next stage or disconnected-session wakeup is promised.
''')

write('STATE_DELTA.json', {
    'observed_utc': now, 'stage': 'CB-NEXT-03', 'math_parent': BASE, 'task_commit': TASK,
    'stage_disposition': 'INDEPENDENT_NATIVE_REVIEWED_CONDITIONAL_CHECKPOINT',
    'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED', 'primary_object': review['object'],
    'new_original_plane_pairs': 0, 'new_second_complete_zero_walls': 0,
    'new_controlled_nearroots': 0, 'new_protected_matching_ranges': 0,
    'actual_state_range_increment': 'NONE', 'new_original_terminal_gap_closed': False,
    'independent_native_reviewers': 2, 'fresh_service': 'NOT_SUBMITTED',
    'formalization': 'NOT_FORMALIZED', 'carrying_repair_required': False,
    'old_acceptance_promoted': False, 'whole_corpus_world_novelty': 'UNKNOWN',
    'known_denials_retried': False, 'same_goal_pause_supported_and_observed': True,
    'old_goal_unchanged_paused': True, 'native_turn_completed_normally': True,
    'current_owned_roles_closed': True, 'backend': 'UNKNOWN',
    'legacy_handles_hidden_global_queue': 'UNKNOWN_UNTOUCHED',
    'automatic_next_batch': False, 'canonical_write': False,
    'new_float_scattering_optimization_scan_continuation': 0})

write('DEPENDENCY_GRAPH.mmd', '''flowchart TD
  T[Exact fixed task and manifest] --> M[Same native M plus three new authors]
  P[Hypothetical actual distinct CB pair and fixed original unit plane] --> W[Complete own-wall zero extensions and actual layers]
  OLD[C033 full finite-order and tangent-sheet proof] --> J[Locally derived equality in particular hidden or exposed J]
  PRIOR[C097 exposed patch mechanism] --> J
  W --> J
  J --> S[Both ENTIRE connected original walls inside S]
  S --> C[Connected compact S via complete actual single-source obstruction]
  O84[C084 old complete-source cutoff and filled K] --> C
  O88[C088 actual versus free source and hidden-fluid scope] --> W
  C --> R[Exact REAL zero-commutator scalar localization constant]
  S --> R
  C --> Q[Candidate002 conclusions1-4 only]
  R --> Q
  Q --> V[Two fresh isolated nonauthor reconstructions]
  V --> A[ROOT scoped adjudication]
  W --> F[Actual matching and hidden energy countertests]
  F --> B[No actual state or terminal matching arrow obtained]
  A --> B
  B --> Z[CB SC UNRESOLVED and supported safe pause]
''')

roots = ['README.md', 'RESULT.md', 'RESUME.md', 'STATE_DELTA.json', 'DEPENDENCY_GRAPH.mmd',
    'BOUNDARY.json', 'CURRENT_GOAL_OBJECTIVE.md', 'GOAL_BINDING.json', 'DEPENDENCY_INPUTS.json',
    'INPUT_MANIFEST.json', 'TASK_BYTES_VALIDATED.json', 'NATIVE_STAGE_PROMPT.md',
    'ROOT_NATIVE_STAGE_COMPLETION.json', 'ROOT_REVIEW_ADJUDICATION_002.json',
    'ROOT_MATHEMATICAL_RECONSTRUCTION_001.md', 'ROOT_READ_SCOPE_003.json',
    'ROOT_ADJUDICATION.json', 'CHECKSUMS.sha256', 'PRESERVATION_BASELINE.json']
inputs = [{'path': f.relative_to(B).as_posix(), 'bytes': f.stat().st_size,
    'sha256': sha(f.read_bytes())} for f in sorted((B / 'INPUTS').rglob('*')) if f.is_file()]
write('INPUT_MANIFEST.json', {'task_commit': TASK, 'math_parent': BASE,
    'exact_task_manifest_inputs': inputs, 'validation': 'TASK_BYTES_VALIDATED.json',
    'baseline_seven_exact_dependencies': 'DEPENDENCY_INPUTS.json; retained in mathematical parent',
    'current_full_carrying_dependencies': 'topology_T030/candidate002/SOURCE_BINDING.json',
    'current_exact_frozen_files': 'topology_T030/candidate002/FROZEN_BINDING.json',
    'hashes_are_not_semantic_reading': True})

pins = {f.relative_to(N).as_posix(): sha(f.read_bytes()) for f in sorted(N.rglob('*.md'))
    if not any(part.lower() in {'sources', 'local_only'} for part in f.relative_to(N).parts)}
write('ROOT_ADJUDICATION.json', {
    'observed_utc': now, 'reviewed_by': 'root_adjudicator', 'canonical_write': False,
    'source_privacy_reviewed': True, 'complete_evidence_and_failure_history_reviewed': True,
    'minimal_historical_dependencies_reviewed': True,
    'scope_and_prior_contribution_corrections_read': True,
    'source_scope': 'FULL exact candidate002 statement/proof/C033 and supplied targeted C097/C084/C088 priors; current selected physical competitor, scope and failure documents; both initial reports/read and exposure bindings and actual normal completions/closures; exact mandatory seven baseline inputs. Ancillary author drafts are preserved, not blanket accepted; raw/private streams and declared LOCAL_ONLY retrievals excluded.',
    'read_provenance': 'ROOT_READ_SCOPE_003, ROOT_MATHEMATICAL_RECONSTRUCTION_001 and ROOT_REVIEW_ADJUDICATION_002; current final documents read before curation. Hash pins are integrity, never semantic read or novelty evidence.',
    'native_mathematical_document_pins': pins,
    'mathematical_disposition': 'INDEPENDENT_NATIVE_REVIEWED candidate002 conclusions1-4 only',
    'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED', 'actual_state_range_increment': 'NONE',
    'terminal_contribution': 'Static necessary restriction and exact real scalar-reassembly obstruction; no original terminal gap closed',
    'whole_corpus_world_novelty': 'UNKNOWN', 'fresh_service': 'NOT_SUBMITTED',
    'nonauthor_reviews': 'Two new isolated native reconstructions; no carrying repair',
    'formalization': 'NOT_FORMALIZED', 'publication_is_not_mathematical_promotion': True})
proof_files = [f for f in sorted(N.rglob('*')) if f.is_file()
    and f.suffix.lower() in ('.md', '.mmd', '.sha256')
    and not any(part.lower() in {'sources', 'local_only'} for part in f.relative_to(N).parts)]
lines = [sha(f.read_bytes()) + '  topology_T030/' + f.relative_to(N).as_posix() for f in proof_files]
lines += [sha((B / name).read_bytes()) + '  ' + name for name in roots if name != 'CHECKSUMS.sha256']
write('CHECKSUMS.sha256', '\n'.join(lines) + '\n')

publication_sources = [
    'runtime/publication/cb_next_03_contract.py', 'runtime/publication/publish_private_ref.py',
    'runtime/publication/curate_cb_next_03.py', 'runtime/publication/curate_cb_next_03_v002.py',
    'runtime/publication/curate_cb_next_03_v003.py', 'runtime/publication/adapt_curator_v003.py',
    'runtime/publication/review_exact_whitespace.py', 'runtime/publication/read_snapshot.py',
    'runtime/adapt_existing_publication.py', 'runtime/check_frozen_preservation.py',
    'runtime/finalize_root_documents.py', 'runtime/finalize_root_documents_v002.py', 'runtime/finalize_root_documents_v003.py', 'runtime/verify_review_bindings.py', 'runtime/launch_native.py', 'runtime/read_fixed_task.py',
    'runtime/read_versions.py']
assert all((B / name).is_file() for name in publication_sources)
runtime_receipts = ['ENTRY_ADAPTATION.json', 'RH_READ_ONLY_VERSION_OBSERVATION.json',
    'ROLE_REQUEST_OBSERVATION_002.json', 'ROOT_TIME_AND_READ_ERRATA.md',
    'ROOT_METADATA_FILTER_ERRATUM_002.md', 'ROOT_METADATA_FILTER_ERRATUM_003.md',
    'ROOT_TOOL_PARSE_FAILURE_004.json', 'ROOT_OPTIONAL_DIRECTORY_ERROR_005.json',
    'USAGE_CHECKPOINT_002.json', 'USAGE_CHECKPOINT_003.json', 'PRESERVATION_CHECK_ADAPTATION.json',
    'publication/SNAPSHOT_RECEIPT.json', 'publication/PUBLICATION_ADAPTATION.json',
    'publication/CURATOR_LOCAL_ONLY_SCOPE_CORRECTION.json',
    'publication/CURATOR_DECLARED_LOCAL_ONLY_SCOPE_CORRECTION.json']
assert all((B / 'runtime' / name).is_file() for name in runtime_receipts)
write('runtime/publication/ROOT_FINAL_MANIFEST.json', {
    'baseline': BASE, 'root_documents': roots, 'owner_receipts': [
        'STARTING.json', 'REQUEST_005.json', 'RESPONSE_005.json',
        'REQUEST_006.json', 'RESPONSE_006.json', 'NATIVE_TURN_STARTED.json',
        'NATIVE_TURN_COMPLETED.json', 'SAFE_NATIVE_CLOSEOUT.json', 'PROCESS_EXIT.json',
        'CONTROL_RETURN_001_ROOT_UPDATE.json', 'CONTROL_RETURN_002_ROOT_UPDATE.json',
        'CONTROL_RETURN_003_STATE_READ.json', 'CONTROL_RETURN_004_STATE_READ.json',
        'CONTROL_RETURN_005_GOAL_READ.json', 'CONTROL_RETURN_006_ROOT_UPDATE.json'],
    'runtime_receipts': runtime_receipts, 'publication_sources': publication_sources,
    'approved_native_record_names': ['020_EXACT_ALGEBRA_RUN.json'],
    'private_raw_streams_live_memory_declared_LOCAL_ONLY_included': False})

write('runtime/publication/ISSUE_COMMENT_TEMPLATE.md', '''<!-- A01-CB-NEXT-03 -->
CB-NEXT-03 completed as a bounded independently native-reviewed conditional checkpoint. CB and SC remain UNRESOLVED; no counterpair, new complete zero wall, near-root or protected matching range was attained.

For a hypothetical actual distinct lawful CB pair under the SAME fixed coefficient-one plane, candidate002 proves: both whole original walls belong to the compact difference support S; S is connected; same-material-side common open patches cannot have an open zero of the relative normal layer, including hidden patches; and an exact REAL scalar zero-commutator localization is constant on S. Opposite-side source cancellation, connected int(S), positive bridge width, approximate localization and general geometry changes are outside this conclusion.

The full C033/C097 local and C084/C088 actual-source mechanisms are old. The scoped support/hidden-patch refinement and elementary real-localization addition do not demonstrate worldwide novelty or a new uniqueness range. Construction countertests retained all hidden Cauchy data: full energy/moment identities did not supply a conflict, the explicit cup geometry was OLD size-excluded, and exact scalar source-preserving reassembly is blocked. Remaining arrow is complete actual-source exclusion OR lawful realization beyond those restrictions.

Two genuinely NEW NONAUTHOR native contexts independently reconstructed the exact four-clause statement and complete dependencies; both found no carrying gap or repair. These are bound isolated informal reviews, not fresh-service acceptance (NOT_SUBMITTED) or Lean (NOT_FORMALIZED). Follow-through drafts inherit no review verdict. Single decision: stop automatic support/norm/scalar-localization expansion at this researched boundary; no next batch.

Private immutable archive: [RESULT](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/RESULT.md), [complete exact proof](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/PROOF.md), [R1 initial report](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/reviews/R1/INITIAL_REPORT.md), [R2 initial report](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/reviews/R2/INITIAL_REPORT.md).

Same topology Goal actually paused/read back; old Goal unchanged. Same native finite turn and all three authors/two reviewers completed and normally closed. Hidden legacy/global queues UNKNOWN/untouched. Only this directory is added on its private archive ref; C064, original local fork/HEAD/index, old evidence, canonical, author branch and unmerged PR91 remain untouched. Archive or policy/CI results are not mathematical promotion.
''')
print(json.dumps({'root_documents_saved': len(roots), 'actual_native_turn': done['turn']['id'],
    'owned_roles_normally_closed': len(roles), 'same_topology_goal': 'paused',
    'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED', 'independent_native_reviews': 2,
    'fresh_service': 'NOT_SUBMITTED', 'new_remote_writes': 0}))
