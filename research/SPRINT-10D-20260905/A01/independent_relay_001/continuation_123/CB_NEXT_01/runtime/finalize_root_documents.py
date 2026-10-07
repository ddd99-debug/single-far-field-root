"""Additive owner disposition after observed native completion and semantic reading.

This script performs no Goal, model, Git or remote mutation. Root must read the
sources before executing it. Publication is a separate existing guarded action.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

B = Path(__file__).resolve().parents[1]
H = B / 'runtime/publication'
E = B / 'runtime/native_execution_001'
bound = json.loads((B / 'BOUNDARY.json').read_bytes())
P = Path(bound['native_results'])
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())

def save(name, obj):
    path = B / name
    assert not path.exists(), str(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(obj, str):
        raw = obj.encode('utf-8')
    else:
        raw = (json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
    path.write_bytes(raw)

close = load(E / 'SAFE_NATIVE_CLOSEOUT.json')
turn = load(E / 'NATIVE_TURN_COMPLETED.json')
exit_rec = load(E / 'PROCESS_EXIT.json')
ready = load(P / 'FINAL_READY.json')
preserved = load(B / 'execution_evidence/FROZEN_PRESERVATION_RECEIPT.json')
assert close['same_goal_native'] == bound['same_goal_native']
assert close['Goal_status'] == 'paused' and close['old_unchanged'] is True
assert turn['native_uuid'] == bound['same_goal_native'] and turn['turn']['status'] == 'completed'
assert turn['turn'].get('error') is None and exit_rec['exit_code'] == 0
assert ready['safe_to_pause'] and ready['integrity']['all_checks_pass']
assert ready['owned_contexts']['all_completed_before_close'] and ready['owned_contexts']['open'] == 0
assert preserved['all_old_native_and_frozen_dependencies_byte_unchanged']
assert all(preserved[k] for k in ('HEAD_unchanged', 'branch_unchanged', 'original_index_unchanged'))

pins = {
    'review_packet001/PROOF.md': '71308fc90c6253aad65e2ec5389ddbb604f11d8a2d8eaa4b2e2a849857039592',
    'review_packet002/PROOF.md': '8c16c088f38d9b1939ae57feb896dcb47003ed04f30ac6f1d30ed129c30d41e3',
    'review_packet002/STATEMENT.md': '981174b2160e57c9a80926f1a756e671e1069792a7a09a47cb967f4a17da1749',
    'review_packet002/DEPENDENCIES.md': '32f93a9a1e377537f8674881e8c46707bfe9bb7e8889c411f04fca4ab4736e4a',
    'reviews/R1/INITIAL_REPORT.md': 'ac7ca592679c7f5e5df27576e77d321f9acd45e2c8ab2ea8c3e566e57a4695a9',
    'reviews/R2/INITIAL_REPORT.md': '2570d9122aab1ac988ec6d0f30aedf725988295d03b740832ce289de948083f5',
    'reviews/R1/CLARIFICATION_REPORT002.md': '8322f2bbba23c3f20efa9537b048ffc6bcbeee6d134e64c55edc1f5bca972327',
    'reviews/R2/CLARIFICATION_REPORT002.md': 'd8642e13757ab217ebf312226f79805affe49930b432d5e993e956afc1b76997'
}
for name, digest in pins.items():
    assert sha((P / name).read_bytes()) == digest, name
for name in ('STATEMENT.md', 'DEPENDENCIES.md'):
    assert (P / 'review_packet001' / name).read_bytes() == (P / 'review_packet002' / name).read_bytes()
change = load(P / 'review_packet002/CHANGE_NOTE.json')
original = (P / 'review_packet001/PROOF.md').read_bytes()
assert original.count(change['exact_before'].encode()) == 1
assert original.replace(change['exact_before'].encode(), change['exact_after'].encode()) == (P / 'review_packet002/PROOF.md').read_bytes()
for role in ('A', 'B', 'C', 'R1', 'R2'):
    assert 'completed' in load(P / f'prompt_lineage/{role}_close_return.json')['return']['previous_status']
at = datetime.now(timezone.utc).isoformat()

save('ROOT_NATIVE_STAGE_COMPLETION.json', {
    'observed_utc': at, 'native_thread_id': bound['same_goal_native'],
    'mathematical_turn_id': turn['turn']['id'], 'latest_mathematical_turn_status': 'completed',
    'all_current_stage_owned_roles_closed': True, 'closed_owned_roles': 5,
    'supported_same_topology_Goal_status': 'paused', 'old_Goal_unchanged_paused': True,
    'native_process_exit_code': exit_rec['exit_code'], 'automatic_next_batch': False,
    'Goal_resume_simulated': False, 'old_goal_written': False,
    'legacy34478_and_global_queue': 'UNKNOWN_UNTOUCHED',
    'safe_native_closeout_sha256': sha((E / 'SAFE_NATIVE_CLOSEOUT.json').read_bytes()),
    'actual_turn_completed_sha256': sha((E / 'NATIVE_TURN_COMPLETED.json').read_bytes()),
    'actual_process_exit_sha256': sha((E / 'PROCESS_EXIT.json').read_bytes())
})
save('ROOT_ADJUDICATION.json', {
    'observed_utc': at, 'reviewed_by': 'root_adjudicator', 'canonical_write': False,
    'source_privacy_reviewed': True, 'complete_evidence_and_failure_history_reviewed': True,
    'minimal_historical_dependencies_reviewed': True, 'scope_and_prior_contribution_corrections_read': True,
    'pins': pins, 'stage': 'CHECKPOINT', 'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED',
    'accepted_scope': 'Restricted all-complex-weight nearby-first-wall test for the exact two-transverse-translation sphere-source generator only.',
    'correctness_evidence': 'Two independent native nonauthor full-chain reconstructions, followed by two separate changed-byte checks. Root disposition is not a third independent review.',
    'precision_error_original_preserved': True, 'new_carrying_hypotheses_or_repairs': False,
    'actual_joint_wall_estimates': 'AUTHOR_RESEARCH_NOT_COVERED_BY_GENERATOR_REVIEW',
    'new_original_p_pairs': 0, 'new_controlled_nearroots': 0, 'new_protected_matching_ranges': 0,
    'relative_novelty': 'Only relative to actually inspected scoped predecessors',
    'whole_corpus_world_novelty': 'UNKNOWN', 'fresh_service': 'NOT_SUBMITTED',
    'formalization': 'NOT_FORMALIZED', 'publication_is_not_mathematical_promotion': True
})
save('RESULT.md', r'''# CB-NEXT-01: mathematical result and terminal boundary

原单位平面波的 CB 与 SC 问题仍为 **UNRESOLVED**。本轮未取得不同障碍同远场对、受控近根或新的匹配保护范围。三位新作者实际推导完整场生成与真实双壁修正，两位全新非作者独立审查限定承重命题；原有限环面输运和旧三份冷审均未重跑。

For fixed k,R>0, unit d and nonzero a perpendicular to d, let U_R be the actual full sphere response to p=exp(ik d.x), and
W_(epsilon,c)=c U_R(x+epsilon a)+(1-c)U_R(x-epsilon a).
The incident part is exactly the same coefficient-one p and the scattered part is outgoing. The final theorem establishes a fixed annulus R-delta<|x|<R+delta and epsilon0, independent of ALL complex c: for 0<|epsilon|<epsilon0, any legal bounded smooth material containing0 whose ENTIRE boundary lies in that annulus and has W=0 on its full boundary requires c=0 or1. This includes coefficients approaching either endpoint at any rate. The translated spheres supply one-wall converse examples; their mutual farfields differ. The statement classifies weights, not every endpoint material or any distant second wall.

The complete global optical identity first forces |2c-1|=1. This optical tool is a predecessor. The additional nearby-wall argument chooses one actual regular radial point, constructs the unique uniform real root over the compact phase circle, and proves the exact factorization g=epsilon sin(phi)H with H uniformly nonzero even at both pure-translation limits. First-exit topology connects this pointwise failure to the entire proposed wall. Complete angular tails, source containment and outgoing uniqueness remain in the proof. No physical response is claimed before a legal whole zero wall is obtained.

The accurate statement and complete proof are in [packet002](topology_T028/review_packet002/STATEMENT.md) and [PROOF.md](topology_T028/review_packet002/PROOF.md). Original packet001 remains exact. Both independent initial reports found the same literal overstatement about an l+1 angular derivative factor. Only that sentence was clarified using the already printed complex-neighborhood tail bound; both reviewers separately checked the new bytes and full chain. See [REVIEW_COVERAGE](topology_T028/REVIEW_COVERAGE.md). These are informal native checks, not a fresh-service or Lean verdict. The known-denied service was not retried; NOT_SUBMITTED / NOT_FORMALIZED.

The real construction attempt used the SAME actual U_A and V_B, full outward responses and real wall speeds. It retained the mixed h_B Lambda_B F term and all normal, curvature, area, source and tail contributions. Its joint half-step gives dotF=-F+e+h_B Lambda_BF and dotr=-r+G_Be. The transport cancellation in the farfield does not make the coherent defect e small or pay strong nonlinear wall cost. The alternative inward-speed mechanism still requires an unproved whole pointwise second-phase compatibility. [The full researched boundary](topology_T028/PHYSICAL_FOLLOWTHROUGH_BOUNDARY.md) remains AUTHOR_RESEARCH and inherits no generator acceptance.

| Assessment | Exact outcome |
|---|---|
| Correctness | Two independent full-chain native reviews and two separately bound clarification checks support only the restricted final generator theorem. |
| Novelty | Additional uniform-wall restriction relative to the inspected generator/C089 records; optical tools are OLD. Whole-corpus/world novelty UNKNOWN. |
| State increment | No new original-p matched pair, controlled near-root or protected matching range. |
| CB/SC terminal contribution | A precise restriction on one attempted source/real-wall mechanism. No general reduction or topology uniqueness proof. |

第一条仍未证箭头：针对真实源，证明完整实壁修正的有用强缺陷控制，并同时支付非线性合法几何代价，足以实现完整第一壁及不同的返回端点。缺少该估计不等于机制不可能。

唯一推荐决定：停止本生成器／球种子路线的自动扩写。下一次明确授权的发现任务应探索有实质不同输入的非平移完整场—实壁机制；探索不需要预先已有被验证的逆或近根。本轮不自动续派。

The same mathematical turn actually completed, all five owned leaves completed before normal closure, and its client exited0. Supported Goal set/get confirms the same topology Goal paused and the old Goal unchanged. The Goal was a separate paused control object throughout finite native execution; no Goal resume was simulated. Unknown legacy/global queues were neither declared completed nor altered.

The archive is an additive private sibling of mathematical baseline 1bc1f1b5c3f710a6e8e904b095733426ce0031ef. C064, local divergence, frozen evidence, canonical and PR91 remain protected. Publication/readback receipts are separate operational evidence and confer no mathematical promotion.
''')
save('README.md', '''# CB-NEXT-01 private archive entry

Read [RESULT.md](RESULT.md) first. Exact final theorem/proof are in topology_T028/review_packet002; packet001, the two initial reports, the two changed-byte checks, failures and actual prompt lineage remain preserved. [RESUME.md](RESUME.md) is a saved navigation point, not automatic authorization. CB and SC remain UNRESOLVED.

ARCHIVE_CURATION.json maps byte-exact native sources to curated archive copies and explains LOCAL_ONLY exclusions/typed-log aliases. Native checksum manifests are preserved evidence of local seals; some entries intentionally refer to excluded raw captures or their original names. The publication allowlist and full remote readback govern the curated archive. No hidden reasoning, full private transcript, credentials or unrelated corpus is exported.
''')
save('RESUME.md', '''# CB-NEXT-01 saved boundary

The same topology Goal is actually paused; the finite native turn completed and the client exited0. Five current owned author/reviewer leaves completed and closed. Old Goal unchanged. No automatic next batch.

Read RESULT.md, final packet002, all four bound review reports and PHYSICAL_FOLLOWTHROUGH_BOUNDARY. The only independently supported theorem is the specified uniform nearby-first-wall generator restriction. All real-wall strong-defect/nonlinear followthrough remains AUTHOR_RESEARCH; no state/range gain. CB/SC unresolved.

First unpaid arrow: useful actual-source coherent strong defect plus lawful nonlinear geometry cost. Unique future decision: stop automatic expansion of the present generator/sphere route and, only under a new explicit finite authorization, explore a genuinely different nontranslation full-field/real-wall mechanism. Exploration need not wait for a prevalidated inverse/near-root.

T0 and hard deadline remain in BOUNDARY.json. Root operational receipts distinguish paused Goal from the completed native turn. Legacy34478/global backend and queue remain UNKNOWN_UNTOUCHED. Same process settings requested Astra/max; hidden backend identity remains UNKNOWN. No known denial was retried.
''')
save('STATE_DELTA.json', {
    'stage': 'CB-NEXT-01', 'verdict': 'CHECKPOINT', 'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED',
    'task_commit': bound['task_commit'], 'mathematical_baseline': bound['baseline'],
    'new_actual_original_p_pairs': 0, 'new_controlled_nearroots': 0, 'new_protected_matching_ranges': 0,
    'native_turn_status': 'completed', 'same_goal_status': 'paused', 'old_goal_unchanged': True,
    'roles_closed': 5, 'current_owned_pending': 0, 'native_client_exit': 0,
    'backend_global_and_legacy_queue': 'UNKNOWN_UNTOUCHED', 'automatic_next_batch': False,
    'fresh_service': 'NOT_SUBMITTED', 'formalization': 'NOT_FORMALIZED'
})
save('DEPENDENCY_GRAPH.mmd', (P / 'DEPENDENCY_GRAPH.mmd').read_text(encoding='utf-8'))
save('dependencies/MINIMAL_SCOPE.md', '''# Dependency and coverage boundary

The self-contained final packet002 prints the carrying sphere/tail, optical, compact-root and first-exit arguments. Old C033/F040, numerical certificates, old accepted verdicts and the C095 candidate are not imported carrying premises. The thirteen fixed input pins in DEPENDENCY_INPUTS.json preserve navigation and method lineage; original bytes remain in mathematical baseline1bc1f1b5c3f710a6e8e904b095733426ce0031ef.

The reviewers only read the permitted old C089 AppendixA1–A5 excerpt and the new full packet. This is targeted prior checking, not full-corpus/world novelty. Subsequent joint real-wall formulas are author research and cannot inherit the restricted theorem review.
''')
save('execution_evidence/ROOT_FINAL_READ_BINDING.md', '''# Root final semantic reading and actual bindings

Additive to ROOT_READ_SCOPE.md. Root fully read the final packet002 S/P/D and CHANGE_NOTE, all four final bound mathematical reports, FINAL_REVIEW_DISPOSITION, final RESULT/RESUME/PAUSE_HANDOFF/REVIEW_COVERAGE/STATE_DELTA/ROLE_REGISTRY/EVIDENCE_STATUS, the declared mathematical followthrough/failure/scope records, and final integrity/readiness and actual Goal/process receipts. Request counts, hash tables and nested source preservation were checked as metadata, not credited as independent proof reading.

The earlier R1 draft was reread at its final25273-byte binding, not silently treated as its initial24569-byte draft. Both updated checks apply directly to packet002. Packet002 only replaces the declared derivative-factor span (+205bytes); S/D unchanged. Root disposition is not a third independent review.

One final metadata display REQUEST_RECORD was truncated; no complete-read claim is made for that hash inventory. Counts/pairs and their exact files are machine-bound in the final seal and retained. A requested CHANGE_NOTE.md path was absent; actual CHANGE_NOTE.json was subsequently read in full. These display/navigation errors are not mathematical rejection or permission denial. The prior UTC-filter and combined-display errors remain separately recorded.

Only visible task/prompts, mathematical records, exact typed lifecycle/Goal evidence and scoped dependency bindings are curated. Raw event/read/model streams, unneeded corpus captures, account/configuration/private snapshots remain LOCAL_ONLY. Native checksum entries may reference intentionally excluded raw records; ARCHIVE_CURATION supplies exact alias/exclusion mapping, not a false claim of complete copied native streams.
''')

root_docs = ['README.md', 'RESULT.md', 'RESUME.md', 'STATE_DELTA.json', 'DEPENDENCY_GRAPH.mmd',
             'BOUNDARY.json', 'CURRENT_GOAL_OBJECTIVE.md', 'GOAL_BINDING.json', 'DEPENDENCY_INPUTS.json',
             'INPUT_MANIFEST.json', 'TASK_BYTES_VALIDATED.json', 'NATIVE_STAGE_PROMPT.md',
             'ROOT_NATIVE_STAGE_COMPLETION.json', 'ROOT_ADJUDICATION.json']
save('CHECKSUMS.sha256', ''.join(sha((B / f).read_bytes()) + '  ' + f + '\n' for f in sorted(root_docs)))
root_docs.append('CHECKSUMS.sha256')
owner_names = ['NATIVE_TURN_STARTED.json', 'NATIVE_TURN_COMPLETED.json', 'SAFE_NATIVE_CLOSEOUT.json', 'PROCESS_EXIT.json']
owner_names = [n for n in owner_names if (E / n).exists()]
assert len(owner_names) >= 3
runtime_names = ['publication/SNAPSHOT_RECEIPT.json', 'publication/PUBLICATION_ADAPTATION.json', 'publication/WHITESPACE_ADAPTATION.json']
pub_sources = ['runtime/publication/cb_next_01_contract.py', 'runtime/publication/publish_private_ref.py',
               'runtime/publication/curate_cb_next_01.py', 'runtime/publication/adapt_existing_publication.py',
               'runtime/publication/adapt_whitespace_stage.py', 'runtime/publication/review_exact_whitespace.py',
               'runtime/check_frozen_preservation.py', 'runtime/finalize_root_documents.py',
               'runtime/root_finalizer_failed001.py']
save('runtime/publication/ROOT_FINAL_MANIFEST.json', {
    'baseline': bound['baseline'], 'root_documents': root_docs, 'owner_receipts': owner_names,
    'runtime_receipts': runtime_names, 'publication_sources': pub_sources,
    'approved_native_record_names': [], 'private_raw_streams_included': False
})
prefix = 'research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_123/CB_NEXT_01'
web = 'https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/' + prefix
save('runtime/publication/ISSUE_COMMENT_TEMPLATE.md', f'''<!-- A01-CB-NEXT-01 -->
CB-NEXT-01 finite same-session research checkpoint; **CB and SC remain UNRESOLVED**.

New limited module: the exact original-plane sphere response, combined from two transverse translations with any complex weights, admits a complete origin-enclosing zero wall in one fixed sufficiently small annulus only at the two pure-translation weights. The uniform exact endpoint division covers arbitrarily epsilon-dependent weights. This classifies weights for that generator; it excludes neither distant second walls nor other generators and constructs no equal-data pair.

Two new independent NONAUTHOR native contexts reconstructed the full proof. Both identified the same noncarrying angular derivative-factor wording error. Original packet001 and both initial reports are preserved; packet002 clarifies only that sentence and was separately checked by both reviewers. No new carrying hypothesis or repair. Fresh service NOT_SUBMITTED (known denial not retried); NOT_FORMALIZED. Broader novelty UNKNOWN.

The same actual original-p full two-wall response was also tested with real controls, retaining outgoing operators, full tails, normal/area/mixed trace terms and second-phase constraints. Useful strong coherent defect and lawful nonlinear finite gain remain unproved and AUTHOR_RESEARCH. New pair/near-root/protected range increment0. Unique decision: stop automatic expansion of this generator/sphere route; future explicit discovery should seek a genuinely different complete-field/real-wall mechanism without a prevalidated-inverse prerequisite.

[Result]({web}/RESULT.md), [accurate statement]({web}/topology_T028/review_packet002/STATEMENT.md), [complete proof]({web}/topology_T028/review_packet002/PROOF.md), [exact review coverage]({web}/topology_T028/REVIEW_COVERAGE.md), [actual construction gap]({web}/topology_T028/PHYSICAL_FOLLOWTHROUGH_BOUNDARY.md), [saved boundary]({web}/RESUME.md).

The finite native turn actually completed; all five owned leaves completed before normal closure; client exit0. Supported same-Goal pause/readback confirms paused, old Goal unchanged. No fake Goal resume or automatic next batch. Private additive archive has sole parent1bc1f1b5c3f710a6e8e904b095733426ce0031ef; C064, local fork/index, old evidence, canonical, original author ref and PR91 remain unchanged. Archive is not mathematical promotion.
''')
print(json.dumps({'root_disposition_saved': True, 'pins_checked': len(pins), 'remote_writes': 0, 'automatic_dispatch': False}))
