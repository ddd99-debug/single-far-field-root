"""C109 exact current finalization input. No model/Goal/Git/API calls.
Run only after natural native completion and the frozen-boundary audit.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
H=Path(__file__).resolve().parent;A=H.parents[1]
G=Path(json.loads((A/'BOUNDARY.json').read_bytes())['native_workspace']);P=G/'results/c018_topology/T014'
E=A/'runtime/native_execution_001';BASE='c10bb40d20fb2b72b48fe07bce5ef1169f13f5e4'
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_bytes())
def save(p,v):
    assert not p.exists(),str(p)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
assert not (H/'FINALIZATION_INPUT.json').exists()
assert load(E/'PROCESS_EXIT.json')['exit_code']==0
assert load(A/'runtime/FROZEN_BOUNDARY_READBACK.json')['all_exact']
assert load(E/'TOPOLOGY_GOAL_FINAL_READBACK.json')['goal']['status']=='paused'
assert load(E/'OLD_GOAL_FINAL_READBACK.json')==load(E/'OLD_GOAL_BEFORE.json')
assert load(P/'FINAL_READY.json')['safe_to_pause'] is True
registry=load(P/'ROLE_REGISTRY.json');roles=[]
for kind,key in [('AUTHOR','authors'),('NONAUTHOR','reviewers')]:
    for row in registry[key]:
        assert row['status']=='RETURNED_CLOSED'
        roles.append({'role':row['role'],'id':row['id'],'kind':kind,'requested_model':registry['requested_model'],'reasoning_effort':registry['requested_effort'],'fork_context':False,'status':'closed','backend_execution_identity':'UNKNOWN'})
assert len(roles)==5 and registry['owned_service_pending']==0
binding=load(A/'runtime/ACTUAL_SERVICE_BINDING_001.json')
assert binding['returned_verdict']=='correct' and binding['actual_input_exact_packet_match'] and binding['actual_content_and_structuredContent_exact_archive_match']
before=load(A/'runtime/ROOT_READ_CHECKPOINT_003.json')
for row in before['current_files']:
    if row['path'].startswith(('packet01/','packet02/','reviews/','verification01/')):
        assert sha((P/row['path']).read_bytes())==row['sha256'],row['path']
read_paths=[row['path'] for row in before['current_files']]
read_paths+=['RESULT.md','RESUME.md','PAUSE_HANDOFF.md','REVIEW_COVERAGE.md','EVIDENCE_STATUS.md','DEPENDENCIES.md','FINAL_READY.json']
reviewed=[]
for rel in dict.fromkeys(read_paths):
    raw=(P/rel).read_bytes();reviewed.append({'path':rel,'bytes':len(raw),'sha256':sha(raw),'scope':'Exact object read by outer root, with native source scopes retained; root is author/scope adjudicator, not another independent verifier.'})
reports=[{'path':'reviews/'+r+'/PACKET02_ADDENDUM.md','sha256':sha((P/'reviews'/r/'PACKET02_ADDENDUM.md').read_bytes()),'scope':'Same nonauthor complete-object reread and nine-byte binding; outcome-aware addendum, not a new blind first review.'} for r in ('R1','R2')]
new=load(E/'TOPOLOGY_GOAL_FINAL_READBACK.json')
docs={}
docs['RESULT.md']=r'''本阶段没有取得原单位平面波下的合法不同同远场材料对或认证近根，CB 与 SC 均保持 UNRESOLVED。C105 的真实零控解集没有扩大，现有正参数状态仍使用辅助入射。本阶段取得一个不要求近球小扰动的临界解析前向工具，其条件包括较远的真实流体叶层、完整较长子午解析域及分别属于内外材料的普通出射正问题界。第一条仍未证的箭头是核实固定真实状态的这些条件后，获得源特定实两相高模及完整低行的修正，并建立超出旧 SECTION 的合法非线性步。

## Accurate mathematical increment

The complete accepted object is [STATEMENT](STATEMENT.md), [PROOF](PROOF.md) and [DEPENDENCIES](DEPENDENCIES.md), byte-identical to immutable packet02. It concerns an axisymmetric complex outgoing forward operator on explicitly stated real/complex geometric domains. It does not assert a nonaxisymmetric real shape inverse.

Let a=log Q=-D, H=sigma+D, p=1/4. A farther LOGARITHMIC real fluid level b>H+2delta and holomorphic meridian domain exp(-H-eta)<=|w|<=exp(b+eta) are required. Actual embedded outward nesting, M/J nonvanishing branches, both pole regularity, metric/inverse-chart bounds and actual ordinary physical F_A/F_B are retained. Uniform families need their own uniform ordinary bounds. These are not target analytic inverse or C1 assumptions.

Bounded capped weights on the physical solution, a complete reference Green representation with its actual far trace, high-output absorption and physical low-output estimates prove critical propagation with no exponential-width loss. Every angular degree is retained. The normalized operator is K=sqrt(Q)I+R with R gaining ONE polynomial order at the same width. Moving-domain differentiation supplies the actual outgoing gauged DtN, including the indispensable exp(-s) factor and full outer-sphere radiation. Its Riccati identities are standard preparation, not the main increment.

The same farther-level estimate gives B+A0 order zero at the same width using that material's OWN ordinary forward bound. A full backward Volterra construction then gives
 ||K^-1|| <= (1+c_B) exp[D(1/2+M_-)].
It constructs the inner-shell field before matching BOTH physical Cauchy traces with the actual exterior-B solution, without evaluating an existing B-exterior field inside its solid or suppressing resonances.

Phi(w)=B_scale(w+gamma/w), gamma/Q²=1/2, with sigma+eta<(log 2)/2, supplies non-small prolate spheroids of inner axis ratio three. Their complete topology is ball-like. This is a hypothesis witness, not a double-zero original-plane candidate. Constants may be large; none is a real shape correction cost.

## Genuine predecessor comparison and downstream test

[Complete C037](topology_T014/packet02/priors/C037_A.md) already supplied non-small actual outgoing transfer/isomorphism, source-domain and full quadratic flux tools under a certified complex-rotated exterior inverse beyond the gap width. Current differences are the farther REAL-fluid geometric route using ordinary real forward bounds, one full polynomial order and an explicit Volterra inverse majorant. No inclusion between these geometry classes, exhaustive corpus firstness or world-firstness is claimed. Gauge/Riccati, Schur bookkeeping, standard shape formulas and old C037 quadratic formulas are not new terminal results.

The downstream attempt used the attained C105 S0=s*/4, not a fictitious outside-SECTION state. Its incidence remains (1-t)q_z+t p even though source controls vanish. [ACTUAL_CORE_SOURCE_AND_STEP](ACTUAL_CORE_SOURCE_AND_STEP.md) retains the ordered inverse, complete tails, actual source once, all low rows, weighted constant, barycenter, Q-dot means and nonlinear transport. On legal reciprocal charts the algebraic inverse transformation preserves real phase-symbol zeros. This is separately AUTHOR_RESEARCH, not a newly accepted real solvability theorem.

The fixed-S0 far-domain budget has not been certified at the original widths. Paid-width normal/source estimates are UPPER bounds, not high-mode range, real core or quadratic compatibility bounds. There is no new state, protected interval, original-p response, real inverse, near-root or exact endpoint. No mechanism impossibility or general uniqueness theorem follows.

## Correctness, novelty, state and terminal contribution

| Axis | Exact disposition |
|---|---|
| Correctness | Two independently frozen nonauthor whole-packet first reports, both same-reviewer packet02 full reread/addenda, one actual fresh verdict correct with critical_errors=[] and gaps=[] |
| Accepted scope | Exact five-conclusion complex forward theorem only |
| Novelty | Described difference from complete C037; broader firstness UNKNOWN |
| Actual state increment | ZERO; C105 G1 and original fixed S0 preserved, no new zero-control range |
| Terminal contribution | A: NEW_NON_SMALL_FORWARD_TOOL; B/C/D not established; CB/SC UNRESOLVED |
| Formalization | NOT_FORMALIZED; no Lean proof or build claimed |

The first reports were frozen before peer/service outcomes. The revised addenda explicitly disclose the lead change record's peer-summary exposure and are not represented as fresh blind reports. Only nine bytes, " in [a,b]", were added to conclusion 4; proof, dependency and prior bytes were unchanged. Both packets, every draft/scope correction, all reports and actual returns remain separate.

Fresh actual native start: 2026-10-04T10:19:42.974501Z; completion: 2026-10-04T10:27:39.636039Z. The one request used statement/proof only, existing transport3600 unchanged, no retry. [Actual raw return](topology_T014/verification01/ACTUAL_RETURN.json), [complete called argument](topology_T014/verification01/FULL_PROOF_ARGUMENT.md) and [root event/byte binding](execution_evidence/ACTUAL_SERVICE_BINDING_001.json) preserve all content and structured fields. No later author record inherits acceptance.

**One next decision:** in a separately authorized finite stage, test source-relative REAL high/core solvability and its nonlinear geometry protection at an actually attained state, with the new far-domain conditions checked. Do not continue strengthening the complex inverse alone. Discovery need not wait for a prevalidated inverse or near-root. No C110 is launched here.

## Actual control and private archive

Same topology Goal/native 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611 was actually paused and read back; its objective, creation time and accumulated counters were preserved. Native turn completed normally and process exited 0 at {{EXIT_TIME}}. Three authors and two reviewers returned and closed; one service request returned, owned pending zero. Old Goal remains paused with a byte-equal supported response, old multicomponent native was not resumed. Hidden backend/global queue UNKNOWN.

T0=2026-10-04T09:09:20Z; 12-hour maximum is not a minimum. New floating scattering, optimization, scans, numerical continuation and large interval exhaustion were all zero. Requested Astra/ultra remained unchanged. The unchanged-configuration/frozen-file audit is recorded separately from mathematical acceptance.

This archive is additive on C108 sole parent c10bb40d20fb2b72b48fe07bce5ef1169f13f5e4. It preserves C064/local fork/index/frozen evidence/canonical, remains private, and does not merge PR91. Immutable remote-byte and CI receipts are produced after the commit locally; their existence inside their own commit is not asserted. Upload/CI are not theorem acceptance.
'''
docs['RESUME.md']=r'''# C109 safe resume point

Same topology Goal/native: 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. Actual supported status: PAUSED, retained objective/createdAt/counters. Old Goal 01a080e3-282a-72b1-9b37-66bc1ef76205 remains paused unchanged; old mathematical native was not resumed. Current native turn completed normally, process exit0 at {{EXIT_TIME}}. Five owned child contexts closed, sole verifier returned, pending0; hidden backend/global queue UNKNOWN. No automatic C110.

CB/SC remain UNRESOLVED. Grade A / NEW_NON_SMALL_FORWARD_TOOL, not a new original-p pair, near-root or zero-control interval. C105 G1 remains an attained auxiliary-incident state in old SECTION.

Read RESULT first, exact STATEMENT/PROOF/DEPENDENCIES, packet02 and actual verification01 return. Packet01 plus original reports are preserved; packet02 adds only nine c-domain bytes. First reports independent; revised addenda outcome-aware and disclosed. Correct service scope is the entire declared forward theorem, not real source/core application. NOT_FORMALIZED.

The geometric forward estimate uses far real fluid levels, a longer meridian annulus, complete poles/modes and independent ordinary F_A/F_B. C037 already proves non-small transfer under a different complex-rotated inverse hypothesis. No class inclusion or firstness. Volterra yields the explicit complex inverse majorant and no assumed target analytic bound.

ACTUAL_CORE_SOURCE_AND_STEP retains true source, ordered reflected phase, possible high kernel/cokernel, complete low rows, weighted constant, physical center, Q-dot and infinite feedback. H-full005's controlling qualification is mandatory: the fixed original S0 far-level budget is not yet certified. No state was silently shrunk/moved; no real all-mode correction or legal new nonlinear region was reached.

One future decision under new finite authorization: actual source-relative real high/core correction plus protected nonlinear geometry, checking the attained state's far-domain hypotheses. Do not treat a prevalidated inverse as permission to discover or keep extending a complex inverse as a terminal bridge. No next stage is started.

Frozen inputs/configurations passed the current exact audit. T0 2026-10-04T09:09:20Z; stage bounds confer no new continuation authorization. New floating work/optimization/scans/continuation/large interval exhaustion0. Same requested Astra/ultra; backend execution UNKNOWN. No configuration/service/database installation or reset.

Private additive sole parent c10bb40d20fb2b72b48fe07bce5ef1169f13f5e4. Original local HEAD/index/fork and C064/canonical unchanged; PR91 unmerged. Postcommit HTTPS/CI and final read-only control receipts remain under runtime/publication locally, not claimed within their own commit.
'''
docs['PAUSE_HANDOFF.md']=r'''# C109 actual safe closeout

The same topology Goal was actually paused through its supported interface and read back. Current native turn completed with error=null, process exit0 at {{EXIT_TIME}}. All three authors and two independent reviewers returned and closeAgent returned completed. Sole actual service request returned correct, no critical errors/gaps; no owned pending work. Backend/global queue UNKNOWN.

Old multicomponent Goal remains paused with byte-equal response; old native was not resumed. No Goal creation, reset, database edit, configuration change, service restart or installation. Objective, creation time and historical counts preserved; Astra/ultra requests unchanged.

Original CB/SC unresolved. New scope: exact complex forward-tool theorem, not real shape inverse, original-p pair, near-root or enlarged C105 branch. Root-approved private additive scope only, no canonical promotion, C064 push, branch reset/rebase/force push, public release or PR91 merge.

Read RESULT, STATEMENT/PROOF/DEPENDENCIES, all frozen first reports and outcome-aware addenda, real service return/event binding, then ACTUAL_CORE_SOURCE_AND_STEP's still-open real compatibility and fixed-domain budget. All failed proposals/qualifications remain.

No C110 or background wakeup. The first remaining arrow is actual source-relative real high/core/nonlinear solvability at a protected attained state beyond old SECTION. Missing this proof is not physical impossibility.
'''
docs['ROOT_READ_SCOPE.md']=r'''# Root read, contribution and privacy scope

The outer root fully read the immutable selected statement, all core proof lines, dependency scope, complete C037 comparator, both complete first reports, both complete packet02 addenda and exposure declarations, and full actual verifier content/structured return. Exact native request and response fields were independently bound to the saved mathematical bytes. ROOT_READ_CHECKPOINT_002/003 and later final hashes record read coverage; root/native lead are authors and scope adjudicators, not extra nonauthor reviewers.

Root read the critical current forward/DtN/Volterra, ordered inverse/source/core, far-domain qualification, paid-width normal/nonlinear budget and hostile/prior modules, then the final native result/scope/failure records. For historical inputs the outer root read the used C095 gauge/Green/normal blocks and selected C105 Parts I/IX/X; the native lead read all used Parts I-X. Neither scope claims a re-audit of all embedded program/certificate appendices. Complete C037 was read as comparator, not carrying premise. Old uploaded certificate validity was not rerun; copied alias existence is not FULL read. J14 is a targeted auxiliary diagnostic, not a reachable pre-C106 antecedent or carrying premise.

Two independent first reports were frozen before outcomes, then both same reviewers reread the exact nine-byte domain clarification and unchanged whole proof. Those addenda are explicitly outcome-aware. No peer summary is a proof premise, no revised body inherits a verdict, no mathematical service rejection or timeout occurred. Actual source/core records remain AUTHOR_RESEARCH.

A flawed C108 termwise proof was not erased: its aggregate upper majorant was separately found valid by exact positive slack. This refines classification without rewriting the old frozen proof, failure or verdict. H-full005's fixed-S0 claim is controlled by its append-only qualification, not silently promoted. Native pre-final snapshots and all draft bytes are retained.

All old native files and four configuration sources passed the actual post-closeout SHA256/byte audit. Local HEAD/index/fork and private C064 boundary remain unchanged. No private whole native transcript, memory snapshot, raw downloaded public corpus, configuration, account identifier, key/token or model reasoning is exported. Exact stage-authored proofs/reports, scoped task requests, actual verification return, integrity aliases and hashes are retained; raw streams remain LOCAL_ONLY.

Correctness, scoped novelty, attained-state increment and terminal contribution are separate. Hashes/remote readback/CI establish bytes and policy only. Backend identity and hidden queue remain UNKNOWN. This is not a worldwide/corpus-firstness certificate or Lean formalization.
'''
byte_docs={'STATEMENT.md':'packet02/STATEMENT.md','PROOF.md':'packet02/PROOF.md','DEPENDENCIES.md':'packet02/DEPENDENCIES.md'}
for name in ('ACTUAL_CORE_SOURCE_AND_STEP.md','CLAIM_DIFFERENCE.md','GAUGED_DTN_AND_CRITICAL_COLLAR.md','READ_SCOPE_AND_PREDECESSORS.md','ATTEMPTS_AND_REPAIRS.md','COMPUTATION_ACCOUNT.md','ROUTE_SELF_REVIEW.md','REVIEW_COVERAGE.md','EVIDENCE_STATUS.md'):
    byte_docs[name]=name
for name in byte_docs:docs[name]=''
comment=r'''<!-- A01-C109-T -->
C109 — actual outgoing DtN and critical analytic collar, same topology Goal/native.

**CB/SC remain UNRESOLVED.** No original-unit-plane distinct same-data pair, near-root or new zero-control range. Grade **A / NEW_NON_SMALL_FORWARD_TOOL**, not B/C/D or canonical promotion.

The exact full theorem derives critical propagation from a farther REAL fluid foliation, longer holomorphic meridian domain, complete pole/metric conditions and separately paid ordinary physical F_A/F_B. C1 or an analytic inverse is not assumed. Capped weights, complete far trace and high/low output estimates give unchanged exponential width and ONE polynomial-order remainder. The actual moving-domain outgoing DtN retains full spherical radiation and the exp(-s) factor. Backward full Volterra/gluing yields ||K^-1|| <= (1+c_B)exp[D(1/2+M_-)]. Axis-ratio-three prolate spheroids witness non-small hypotheses, not original-p zero-wall realization.

C037 already supplies non-small actual transfer under a different complex-rotated inverse certificate and the nonlinear source/flux formulas. The specific new comparison is the farther-real-fluid route, full one-order estimate and quantitative Volterra majorant; no class inclusion, corpus-wide or world-firstness claim.

The actual C105 S0/source/core follow-through was performed, retaining all ordered multipliers, source terms, infinite tails and low compatibility. The original fixed-S0 far-domain threshold is unproved; complex inversion preserves real phase-symbol zeros on legal charts and does not solve real correction. Old SECTION remains the attained range.

Evidence: two independently frozen nonauthor whole-proof first reports; both same reviewers' complete packet02 reread/binding, with outcome exposure explicitly disclosed; one ACTUAL fresh return correct, critical_errors=[], gaps=[]. Packet02 changes only nine c-domain bytes; all proof/dependency/prior bytes unchanged. Exact arguments, full returned content/structured object and native-event binding are archived. Acceptance covers only the five-conclusion forward theorem; no source/core range inherits it. NOT_FORMALIZED.

One next decision under separate finite authorization: source-relative REAL high/core/nonlinear correction at an actually attained geometry, checking its new far-domain budget. Discovery does not require a prevalidated inverse/near-root. No C110 started.

Same Goal actually paused/read back, native completed normally/exit0, all five roles closed, sole service returned, owned pending0. Old Goal paused unchanged; history/objective/counters preserved. Hidden backend/global queue UNKNOWN. T0 2026-10-04T09:09:20Z; all prohibited new floating/optimization/scanning/continuation/large interval computation0.

Immutable additive commit {{HEAD}}, sole parent c10bb40d20fb2b72b48fe07bce5ef1169f13f5e4.
[RESULT](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_109/RESULT.md),
[complete PROOF](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_109/PROOF.md),
[actual return](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_109/topology_T014/verification01/ACTUAL_RETURN.json),
[RESUME](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_109/RESUME.md).
Private repository, C064/local fork/index/frozen evidence/canonical unchanged; PR91 not merged. Upload/CI are not mathematical acceptance.
'''
receipts=['T0_INPUT_RECEIPT.json','INPUT_SETUP_RECEIPT.json','ENTRY_ADAPTATION.json','UPSTREAM_READONLY_BOUNDARY.json','UNCHANGED_NATIVE_CONFIG_SOURCES.json','OLD_NATIVE_BOUNDARY_HASHES.json','FROZEN_BOUNDARY_READBACK.json','ROOT_READ_SCOPE_001.md','ROOT_READ_CHECKPOINT_002.json','ROOT_READ_CHECKPOINT_003.json','ROOT_SUBMISSION_INPUT_CHECK_001.json','PACKET02_EXACT_DIFF.diff','ACTUAL_SERVICE_BINDING_001.json','ROOT_OPERATIONAL_FAILURES.md','HORIZON_READONLY_DOCTOR.stdout.txt','HORIZON_READONLY_DOCTOR.stderr.txt','HORIZON_READONLY_DOCTOR_EXIT.txt','native_execution_001/SAFE_NATIVE_CLOSEOUT.json','CLOSEOUT_HELPER_ADAPTATION.json','publication/adapt_current_helpers.py','publication/make_dependency_plan.py','adapt_closeout_helpers.py','audit_frozen_boundaries.py','audit_post_archive_frozen_boundaries.py','read_post_archive_native_state.py','inspect_submission_001.py','bind_actual_fresh_001.py','save_read_checkpoint_003.py']
inp={'reviewed_by':'root_adjudicator','created_utc':datetime.now(timezone.utc).isoformat(),'baseline':BASE,'grade':'NEW_NON_SMALL_FORWARD_TOOL','mechanism_grade':'A: tool only; no B/C/D state or endpoint','original_targets':{'CB':'UNRESOLVED','SC':'UNRESOLVED'},'correctness_grade':'VERIFIED_INFORMAL: two independent frozen first reports, outcome-aware complete packet02 addenda, one actual fresh correct for the exact forward theorem','novelty_grade':'Scoped C037 hypothesis/output difference; exhaustive corpus or worldwide firstness UNKNOWN','terminal_contribution_grade':'A forward tool only, actual state increment ZERO; no original-p pair or near-root, no enlarged zero-control range','P1_established':False,'P2_established':False,'D_established':False,'H1_established':False,'complete_derivations_and_failures_read':True,'source_privacy_reviewed':True,'scope_and_prior_contribution_corrections_read':True,'actual_role_rows':roles,'reviewed_native_files':reviewed,'reviewed_reports':reports,'actual_service_bindings':[{'file':'ACTUAL_SERVICE_BINDING_001.json','sha256':sha((A/'runtime/ACTUAL_SERVICE_BINDING_001.json').read_bytes())}],'actual_fresh_status':'RETURNED_CORRECT_SCOPED_FORWARD_THEOREM','actual_fresh_verdict':'correct','independent_review_status':'TWO_INDEPENDENT_FROZEN_FIRST_REPORTS_PLUS_DISCLOSED_OUTCOME_AWARE_PACKET02_ADDENDA','terminal_gap':'First verify unchanged-width far-domain conditions at attained fixed S0; then solve source-relative REAL full high/core/cokernel and quadratic compatibility with infinite tail feedback and a legal protected nonlinear region beyond old SECTION. Complex inverse alone does not provide this.','documents':docs,'byte_exact_documents':byte_docs,'issue_comment':comment,'root_documents':['BOUNDARY.json','CURRENT_GOAL_OBJECTIVE.md','CURRENT_STAGE_REGISTRATION.md','GOAL_BINDING.json','INPUT_MANIFEST.json','NATIVE_STAGE_PROMPT.md','USER_TASK.md'],'runtime_receipts':receipts,'native_local_only_patterns':['retrieval/**','requests/INITIAL_NATIVE_RECORD.json','**/*MEMORY*.json','authors/*/native_receipts*.json','authors/*/native_final_receipts.json']}
save(H/'FINALIZATION_INPUT.json',inp)
print(json.dumps({'root_documents':len(docs),'current_objects_reviewed':len(reviewed),'authors':3,'nonauthors':2,'actual_fresh':1,'actual_state_increment':0,'grade':inp['grade'],'Goal_Git_API_model_mutations':0}))
