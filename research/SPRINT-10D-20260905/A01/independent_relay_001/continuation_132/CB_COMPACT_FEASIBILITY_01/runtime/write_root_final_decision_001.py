"""ROOT's actual scoped adjudication after full packet/report reading and pause.
Writes only this stage's new final decision; no network, model or Git operation.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

B=Path(__file__).resolve().parents[1]
R=B.parents[1]
P=R/'continuation_097/native/generation/results/c018_topology/T037'
bindings=json.loads((B/'runtime/ROOT_ACTUAL_COLD_BINDINGS_001.json').read_bytes())
close=json.loads((B/'runtime/same_goal_close_001/SAFE_GOAL_CLOSEOUT.json').read_bytes())
assert close['Goal_status']=='paused' and close['old_Goal_unchanged_paused']
assert json.loads((B/'runtime/same_goal_close_001/PROCESS_EXIT.json').read_bytes())['exit_code']==0
now=datetime.now(timezone.utc).isoformat()
def row(name):
    raw=(P/name).read_bytes()
    return {'path':name,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
docs={
'RESULT.md':r'''# CB-COMPACT-FEASIBILITY-01 — ROOT final result

CB and SC remain UNRESOLVED. The scoped mathematical result is an exact match of all complex farfield coefficients of degrees zero and one, for two actual, distinct, strictly nested ball-like sound-soft materials under the SAME coefficient-one plane wave. This is a finite-data existence theorem, not complete farfield equality or a certified small complete residual.

For fixed k>0 and d, choose one sufficiently large finite integer n, set a=n*pi and b=a+pi. The outer material is B_(b/k). The inner material is the radial graph (a+f_z)/k, with four REAL signed Legendre modes of degrees near the positive roots j(j+1)=2a*lambda, lambda=0,pi/2,pi,3pi/2. An actual z_* with |z_*|_1<=4/a gives Pi_1(F_inner-F_outer)=0. Every m component at degrees0/1 is included; axisymmetry of each COMPLETE actual problem makes the remaining m coefficients zero. No incident or PDE high modes are truncated.

Fix a AND its four degrees once. The entire closed parameter ball K_four(a) is C-infinity compact and lawful before solving: ball-like materials, connected whole boundaries and exteriors, fixed finite support, positive reach, radial gap>=pi/(2k), and a fixed exclusive inner-ball witness of radius pi/(8k). This is not the old B003 exponential coefficient ball, and no common family is asserted while n, degrees or output dimension change.

The new nonautomatic payment combines the actual original-plane high-band four-column real response, its source-specific quadratic cancellation, complete outgoing Taylor comparison fields defined on a bilateral collar before evaluation, and a correction on the CURRENT whole physical exterior. Both Green value and normal terms and the full outgoing branch are retained. The paid remainder supports a real Brouwer self-map around the actual Newton direction; a rank count alone would not give this result. All constants used are bounded by the explicit series and finite recursions in the packet, not a free unverified uniform constant.

Complete immutable theorem: topology_T037/review_packet001/STATEMENT.md and PROOF.md, with FULL P2_COMPLETE_WALL.md, P3_UNIFORM_ASYMPTOTIC.md and P4_HANKEL_AND_OUTGOING.md. Statement SHA256 35256185e3c8eb3037c7d141573acb66e67f9ae904b9e36300f7cfc25357f4ae; proof SHA256 55b2e85b33d17705d7176a7c01106756b54d109b5a1a829120ae446f8b1c2e33. Frozen source bytes were preserved.

Two new nonauthor native cold contexts independently read and reconstructed the SAME complete nine-file packet. R1 reported scoped PASS_SCOPED_INDEPENDENT_MATHEMATICAL_AUDIT and first gap NONE_FOUND; R2 reported scoped finite PROVED and first gap NONE. ROOT read both actual full initial reports, read/exposure/binding records and the carrying packet; adoption is scoped to this finite theorem, not a vote or inherited verdict. Actual review returns are in topology_T037/reviews/R1 and R2 and ROOT_COLD_REVIEW_SYNTHESIS.md. No fresh-service request was submitted, no Lean/Horizon proof was performed, and backend response model identity remains UNKNOWN despite recorded gpt-6-astra/ultra requests.

The frozen proof's undefined-Jacobian phrase in section5 is a noncarrying notation defect, independently identified by both initial reviewers. The correct mass is ONE det(DPsi_z); the stiffness is det(DPsi_z)DPsi_z^-1DPsi_z^-T, with the full outgoing outer DtN and NONZERO original-plane load. Clarification and scope are separately preserved; no frozen editing or new carrying repair is adopted. The later A008 degree-two upper bound remains AUTHOR_RESEARCH and inherits no cold acceptance.

This changes actual finite-constraint/protection compatibility. It does not close Pi_2, arbitrary-N feasibility in the SAME family, a complete second zero wall, complete matching, a full-data near root, or general CB/SC uniqueness. Targeted historical increment is distinguished from standard tools; whole-corpus and world firstness are UNKNOWN.

First unproved arrow and one recommended future decision: establish actual Pi_2 feasibility OR an actual separating finite output on the Pi_1-zero set of this SAME once-fixed K_four(a), before changing a or the degree list. This recommendation is not a dispatched next task.

Actual lifecycle: T0 2026-10-08T13:27:03Z, HARD_END 16:27:03Z. Same native main turn completed with no error at 15:12:35Z. Three authors and two cold reviewers completed and were normally closed with actual receipts. Same topology Goal was supported-interface paused and read back at 15:14:38.232697Z; its objective/createdAt and the old paused Goal were preserved. Owned pending model/proof requests zero at that observation; global/backend/legacy queues UNKNOWN_UNTOUCHED. No automatic next batch.

ROOT curates a private additive sibling archive with sole parent 4c91b836ce3a5308da2066da9ff28c4045c95fd3. Original author branch, local/remote fork, C064, frozen evidence, canonical and PR91 are preserved. Publication and immutable remote readback receipts are postcommit local records; upload or policy success is not mathematical promotion.
''',
'ROOT_COLD_REVIEW_SYNTHESIS.md':r'''# ROOT independent-review synthesis

Adopted object: exact finite Pi_1 original-plane feasibility in one fixed K_four(a), the immutable nine-file review_packet001. FULL files and SHA-256 bindings are in runtime/ROOT_ACTUAL_COLD_BINDINGS_001.json. ROOT read the packet, both complete actual INITIAL_REPORTs, complete READ_SCOPE/EXPOSURE/BINDING and operational/freeze records. Hash equality is not semantic proof.

R1 (Kepler) and R2 (Hooke) were fresh native child contexts with fork_context=false and requested gpt-6-astra/ultra. Their initial exposures excluded peer reports, ROOT mathematical opinions and author result summaries as premises. Both actually completed before normal close. Backend identity is UNKNOWN; request settings are not backend attestations. The ordinary cold-channel reports are not service verifier returns or formalization.

Both reconstruct actual sphere source, all-mode Hankel/Gaunt response, the REAL four-column inverse and actual source direction, quadratic cancellation, cubic/quartic and complete fifth-order remainder, bilateral collar and moving-graph trace chain, current outgoing correction retaining both Green traces, finite Brouwer map, and full family topology/reach/gap/witness. R1 found no first carrying gap (NONE_FOUND); R2 found none (NONE). Their different terminal label words refer to different scope levels; ROOT retains the overall CHECKPOINT and unresolved full targets.

ROOT's direct tests include the finite inverse norm, actual negative leading wall displacement, preservation of outgoing DtN imaginary part, both Green boundary terms, graph-trace derivative and source binding. A positive-height obstruction is inapplicable: a*z_N tends to (1,0,1,0) in signed coefficient coordinates, with leading physical height -(1+(-1)^j P_j)/a. No peer agreement replaces these checks.

Both independently identified the section5 undefined-Jacobian wording as noncarrying. Exact mass/stiffness clarification is separately frozen in author_clarifications/PULLBACK_MASS_001.md; this note was not claimed as an independently re-reviewed second packet. The ordinary forward continuity argument does not supply an unknown physical matching inverse. P3's derivative interval qualifier must contain lambda+Delta; signed negative neighbors are retained by the explicit moment bounds. A006's unsupported rough constant was withdrawn and is not used; A008 is outside the reviewed packet. Full all-order geometry uses fixed finite modes and a global normal-chord bound, not curvature alone.

Correctness: scoped finite theorem supported by actual complete independent reconstructions and ROOT adjudication. Novelty: targeted new source-specific nonlinear payment, with standard forward/Bessel/Gaunt/Brouwer tools reused; exhaustive novelty UNKNOWN. State gain: exact finite outputs of two lawful actual problems, not full residual control. Terminal contribution: Pi_2 and all higher outputs still open. Service NOT_SUBMITTED; Lean/Horizon NOT_FORMALIZED; canonical promotion false.
''',
'ROOT_READ_SCOPE.md':r'''# ROOT actual semantic read scope

Exact remote TASK and MANIFEST were authenticated immutable reads at task commit c278c986df24c757239f2679a9c84283c96a594b. TASK 11808 bytes / SHA256 683ecf136846acb862c0332fd5d271cffc6b7a2b8e709e57537086622edde04a; MANIFEST 534 bytes / SHA256 bc94e0f0a64102e64ac63a8e78cd30f52d7180a6c7e816c289700eaeba362034. No checkout/reset/task-branch merge. rh-workflow and the actual native working directory AGENTS were read. Binding and active-turn snapshots were checked before dispatch.

Historical reads were targeted, with full current T036 definitions/proof limits and source records needed by the task, prior RESULT/RESUME/pause and contribution boundaries. No claim to re-audit all history, F040, all C095, or world literature. The source-specific theorem imports no C095 real inverse or historical acceptance. Native READ_SCOPE_001/002 and OLD_NEW_DOMAIN_COMPARISON distinguish mathematical dependencies from prior-method comparisons.

Current semantic reads: actual A001 through A008, B001 through B008, C001 through C011, M001 through M004, candidate/frozen packet modules, complete two cold initial reports/read/exposure/bindings/freeze/operation records, native RESULT/RESUME/pause/route/contribution/errata/computation/FINAL_READY/ROLE_REGISTRY. This scope was accumulated with bounded complete reads; locator grep/truncated output never counted as proof reading. A misfiltered UTC locator was corrected and missing later files were then fully read. The nine current carrying packet files were reread at closeout for exact final scope.

ROOT observed all five actual normal-close returns, the completed main turn and supported same-Goal pause. Native source and archive classification receives unchanged privacy checks. Raw public corpus downloads, sources/logs, private runtime/account data and raw unsupported JSONL remain local with byte inventory; complete carrying modules, truthful citations/scopes, prompt dispatches, failures and review returns are included. No hidden prompt or private full transcript is exported. Exact SHA binds evidence but does not imply mathematical acceptance.
''',
'TASK_TO_RESULT.md':r'''# Task / dispatch / result correspondence

Input TASK+MANIFEST: input/, immutable c278c986df24c757239f2679a9c84283c96a594b; mathematical baseline 4c91b836ce3a5308da2066da9ff28c4045c95fd3. Unified T0/hard end and no-consumption-target ordinary intensity are recorded in runtime/WINDOW_001.json. Same topology Goal and main are 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. No new Goal or top-level context.

ROOT -> SAME native main: actual MAIN_DISPATCH_001 plus FOLLOWUP arguments/returns in prompt_lineage. These are real user-visible dispatches and revisions, not reconstructed historical prompts. Main -> three independent authors: topology_T037/prompt_lineage and ROLE_REGISTRY. A addressed actual finite source response; B all-mode error/collar/cost; C static separation/topology and opposite-direction tests. Peak authors plus main four native contexts, not a backend request count. After a mature packet existed, two new nonauthor contexts read the SAME packet separately; both completed and normally closed. No automatic next batch.

Finite proposal -> main carrying problem: actual four-mode response and nonlinear payment. Complete output projection is finite, while fields, original illumination, all whole walls and outgoing PDE remain infinite/physical. Standard compactness, source representation, rank-only arguments, antipodal calibration and conditional guard frameworks are preparation/reuse. Restricted low-degree expensive controls, insufficient old tiny collars, withdrawn unsupported constant and degree-two incomplete followthrough are preserved separately.

Mature object -> independent reviews: exact nine-file packet hash binding; two actual complete initial reports/exposures, no inherited author labels. Noncarrying mass wording clarification separate. Service verifier issued0, pending0, NOT_SUBMITTED; formalization NOT_FORMALIZED.

Review -> adoption: exact Pi_1 theorem only. All current mathematical source files are separately classified byte-for-byte; no raw corpus/private runtime export. Lifecycle -> actual main completion 15:12:35Z and same-Goal supported pause 15:14:38.232697Z. Private archive is additive sibling-only, original branch/fork/C064/canonical/PR91 unchanged. Remote immutable readback is performed after publication and recorded separately.
''',
'RESUME.md':r'''# Preserved resume point — no automatic dispatch

Topology Goal/native main 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611 is actually PAUSED. Actual same main turn 01a11bc0-0df8-7743-8bbd-7644648ac953 completed with error null at 2026-10-08T15:12:35Z. Supported Goal pause/readback 15:14:38.232697Z; objective and createdAt preserved, old Goal unchanged paused. Five native roles actually completed then normally closed; external proof issued0/pending0. Global queues and legacy handles UNKNOWN_UNTOUCHED.

Restore by reading this RESULT, exact review_packet001 statement/proof and P2/P3/P4, ROOT_COLD_REVIEW_SYNTHESIS, actual cold bindings, native RESULT/RESUME/errata and A008's limited followthrough. No whole-history replay or verdict substitution. Frozen proof bytes and first attempts stay untouched.

Accepted scoped object: exact all-complex degrees0/1 original-plane matching in SAME fixed K_four(a); complete PDE retained; no complete residual estimate. The undefined Jacobian phrase is a separately recorded noncarrying notation error. The actual asymptotic Newton height is negative. Do not import the old B003 exponential coefficient ball, tiny lambda2 collar, or a positive-height obstruction. Later A008 is AUTHOR_RESEARCH only.

First remaining arrow: actual degree-two feasibility OR actual finite-output separation on the Pi_1-zero set of the SAME fixed a/degree family. No result for all N, no complete second zero wall and no general CB/SC solution. One recommended future decision is this exact next-output test, requiring new user authorization. Do not automatically increase radius/degrees, resume source/donor/cup variants, or launch another batch.

All original branches, local divergence, C064, old evidence, canonical and PR91 retained. Publication receipts follow the one-write private sibling archive flow. Upload/policy is not mathematical promotion. Native Goal control has no resume interface; no simulated resume, database edit, account/config/tier change or forced kill was used.
''',
'PAUSE_HANDOFF.md':r'''# Actual safe pause handoff

Finite stage CB-COMPACT-FEASIBILITY-01; T0 2026-10-08T13:27:03Z, HARD_END 16:27:03Z. Same native mathematical turn completed at 15:12:35Z, no error. Five actual author/cold roles completed and normally closed with completed-status return receipts. No further mathematics was dispatched after completion.

Supported same-Goal set/get pause at 2026-10-08T15:14:38.232697Z confirmed paused, original objective/createdAt preserved. Old multicomponent Goal unchanged paused. Actual tool return and process normal exit are runtime/same_goal_close_001. The Goal was already paused during its legal finite native execution; no resume capability was invented and no second top-level controller was created.

Owned pending requests zero at closeout, external verifier issued0/pending0, main thread idle/completed. This does not assert backend/global/unknown legacy processes are all terminated; those are UNKNOWN_UNTOUCHED. No forced interruption, kill, workspace reset or history-counter reset. Current observations apply only to this active turn; no disconnected-app notification promise.

Mature scoped finite theorem and full independent evidence are preserved. CB/SC still UNRESOLVED. ROOT private archive/readback is the remaining authorized closeout action. C064, intentional local/remote divergence, prior frozen bytes, canonical and PR91 remain untouched. No next stage is authorized by this handoff.
''',
'ROUTE_SELF_REVIEW.md':r'''# Route self review and one next decision

The finite compact family question was tested against the SAME actual original-plane source. Source-specific high-band real columns and complete nonlinear payment produced an exact finite Pi_1 zero in a family lawful independently of the equation. This is more than compactness/projection algebra or an arbitrary matrix. The large but finite a is chosen analytically; no floating scatterer solve/parameter scan or free complex illumination is substituted.

Static attacks were useful on this same object: restricted low-degree control cost grows and old tiny protection balls do not cover the new displacement. They do not establish all-control impossibility. The actual signed Newton source is inward-leading; positive-height exclusions do not block the adopted construction. Old envelope two-copy/cup/donor variants are not revived. A complete proof module was retained for both exterior Green traces and whole wall, because finite coefficients alone were insufficient.

The gain is finite physical feasibility in one fixed compact lawful ball-like pair family. It is not a full near root. Later degree-two upper estimates neither prove feasibility nor separation; indefinite parameter/dimension expansion would change the compactness question. First meaningful decision is actual Pi_2 feasibility or source-specific finite separation on the current Pi_1-zero set WITHOUT changing a/degrees first.

Stop this finite batch now. Both cold reports support only the finite theorem; no automatic next task follows from a scoped correct. Whole-CB/SC uniqueness, arbitrary comparison geometry and a complete physical counterpair remain open. Correctness, targeted novelty, actual state gain and terminal contribution are reported separately. Global/world firstness UNKNOWN; upload is not acceptance. Any next research requires explicit finite authorization.
''',
'ROOT_ERRORS_AND_LIMITS.md':r'''# Actual errors, limitations and immutable corrections

Mathematical/attempt records are preserved in topology_T037/ATTEMPTS_AND_FAILURES.md, ERRATA_AND_SCOPE.md, COMPUTATION_ACCOUNT*.md and full author drafts. Restricted-direction attacks and conditional transfer interfaces were not promoted. A006's unsupported large numerical constant was withdrawn; actual proof uses finite explicit recursions/series. A007 derivative bookkeeping and later A008 are separately recorded. Frozen section5 has undefined J_z phrasing; intended SINGLE Jacobian mass is separately clarified and both initial reviewers judged it noncarrying. No carrying mathematical repair is concealed as editing.

ROOT input retrieval initially hit missing credential object before network; a fixed-commit metadata path was refused by the old API path guard and was NOT retried through a changed guard. Only necessary raw task/manifest and already allowed metadata were then read. Actual native AGENTS location was found after a wrong pathname guess. Keyword searches/truncated locator results were not semantic proof reads. A UTC-based PowerShell locator falsely missed later files; exact UTC listing exposed it and all later relevant originals were fully read. Wrong B004/publication-helper basename guesses were corrected using filenames, not permission bypasses.

Failed author Python WindowsApps starts and a JS import EPERM remain NOT_EXECUTED; no installation/restart/bypass. Public PDF/reader failures did not become paper evidence. Raw public downloads, JSONL/logs and account/credit fields stay local with classifications; no keys/tokens/private transcript export. Requested Astra/ultra is recorded per native role; backend/Fast identity UNKNOWN, no configuration or speed-tier change and no model test requests.

Preexecution administrative schema finding: native FINAL_READY uses problem_id and same_native_goal, not a stage field assumed by ROOT adapter001. Original adapter001 remains preserved and was not executed. Derived002 strengthens exact actual binding, safe-to-pause, all-closed and pending-zero guards; actual derivation receipt is retained. Frozen native content and publication/privacy policies were not changed or weakened.

Usage readings rose from90% to97% weekly during this ordinary bounded run; no quota exhaustion target, reset/purchase/API escalation. Latest safe projection and timestamps are retained; raw account/card response is excluded. Service verifier NOT_SUBMITTED; no fabricated rejection/acceptance. No Lean/Horizon formalization. Any publication transport/policy result is separately recorded and is not mathematical verdict.
'''
}
decision={
 'recorded_utc':now,'reviewed_by':'root_adjudicator','stage':'CB-COMPACT-FEASIBILITY-01',
 'CB':'UNRESOLVED','SC':'UNRESOLVED','canonical_write':False,
 'source_privacy_reviewed':True,'complete_evidence_and_failure_history_reviewed':True,
 'minimal_historical_dependencies_reviewed':True,'scope_and_prior_contribution_corrections_read':True,
 'all_current_stage_owned_roles_closed':True,'cold_reports_actually_read':True,
 'no_service_or_formal_verdict_invented':True,
 'mathematical_scope':'EXACT_FINITE_ALL_COMPLEX_DEGREES_0_1_ONLY',
 'correctness':'SCOPED_FINITE_FEASIBILITY_SUPPORTED',
 'evidence':'TWO_INDEPENDENT_NATIVE_FULL_CHAIN_AUDITS_AND_ROOT_SCOPED_ADJUDICATION',
 'service_verdict':'NOT_SUBMITTED','formalization':'NOT_FORMALIZED',
 'global_novelty':'UNKNOWN','full_data_pair':False,'full_nearroot':False,
 'exact_adopted_bindings':bindings['full_packet_inputs']+bindings['actual_cold_artifacts']+[row('author_clarifications/PULLBACK_MASS_001.md'),row('FINAL_READY.json')],
 'actual_close_receipts':bindings['actual_normal_close_receipts'],
 'pure_metadata_jsonl_projections':['authors/B/LOCAL_EVENTS.jsonl'],
 'root_documents':docs,
 'issue_comment_template':r'''<!-- A01-CB-COMPACT-FEASIBILITY-01 -->
CB-COMPACT-FEASIBILITY-01 privately archived at `{{HEAD}}`, sole parent `4c91b836ce3a5308da2066da9ff28c4045c95fd3`. CB/SC remain **UNRESOLVED**.

The new scoped theorem gives exact equality of ALL complex degrees0/1 farfield coefficients for two actual different nested ball-like sound-soft obstacles under the same original coefficient-one plane wave. One large finite a and its four real modes are fixed once; the whole compact family has positive gap/reach, complete connected walls/exteriors and a fixed differentness witness. Actual high-band source response and full nonlinear whole-wall/outgoing costs are paid; incident and PDE higher modes are retained. Higher output matching, small full residual and complete same-data pair are NOT established.

Two fresh nonauthor native full-chain audits support the same immutable packet (first carrying gaps NONE_FOUND/NONE). This is not service-verifier acceptance or Lean formalization. Frozen proof's noncarrying Jacobian wording defect is clarified separately, without modifying original bytes. A008 later degree-two work remains AUTHOR_RESEARCH. Whole-corpus/world novelty UNKNOWN.

[ROOT result](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_132/CB_COMPACT_FEASIBILITY_01/RESULT.md), [complete proof assembly](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_132/CB_COMPACT_FEASIBILITY_01/topology_T037/review_packet001/PROOF.md). Full P2/P3/P4 modules, statement, actual audit reports, original task, dispatches, failures and scope bindings accompany the assembly.

Only recommended future decision: actual Pi_2 feasibility or finite separation on the Pi_1-zero set in the SAME fixed family, before changing a/degrees. No next batch dispatched. Main turn actually completed, all five child roles normally closed, same topology Goal supported-interface paused/read back at 2026-10-08T15:14:38.232697Z; original Goal/objective/history preserved. Original author ref, fork, C064, frozen evidence, canonical and PR91 untouched; PR unmerged. Archive and upload do not promote mathematical status.

Task exact immutable source `c278c986df24c757239f2679a9c84283c96a594b`; TASK11808 bytes SHA256 `683ecf136846acb862c0332fd5d271cffc6b7a2b8e709e57537086622edde04a`. New finite window T0 2026-10-08T13:27:03Z, hard end16:27:03Z. Private immutable remote byte readback follows publication, with receipt retained locally.
'''
}
f=B/'ROOT_FINAL_DECISION.json'
assert not f.exists(),str(f)
f.write_text(json.dumps(decision,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'ROOT_FINAL_DECISION_WRITTEN':True,'root_documents':len(docs),'all_five_normal_close_receipts':len(decision['actual_close_receipts']),'CB':'UNRESOLVED','SC':'UNRESOLVED','actual_same_goal_status':close['Goal_status'],'dispatches':0}))
