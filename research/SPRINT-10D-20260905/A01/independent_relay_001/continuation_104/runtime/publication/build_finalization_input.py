"""Assemble the current reviewed closeout through the existing private finalizer.

Run only after the complete final files, both first reports and actual fresh result
have been read by root, the actual byte binding has passed, and native exit is zero.
No model, Goal, service, Git or API request. Root is an author/adjudicator.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
H=Path(__file__).resolve().parent;A=H.parents[1]
G=Path(json.loads((A/'BOUNDARY.json').read_bytes())['native_workspace'])
P=G/'results/c018_topology/T009';E=A/'runtime/native_execution_001'
def load(p):return json.loads(p.read_bytes())
def sha(raw):return hashlib.sha256(raw).hexdigest()
assert load(E/'PROCESS_EXIT.json')['exit_code']==0
assert load(E/'TOPOLOGY_GOAL_FINAL_READBACK.json')['goal']['status']=='paused'
review=load(A/'runtime/ROOT_FINAL_REVIEW_READ.json')
assert review['complete_selected_proof_and_both_independent_first_reports_read']
for row in review['reviewed_native_files']:
    assert sha((P/row['path']).read_bytes())==row['sha256'],row['path']
bindings=[]
for path in sorted((A/'runtime').glob('ACTUAL_*_BINDING.json')):
    value=load(path)
    if 'actual_item_id' in value:bindings.append({'file':path.name,'sha256':sha(path.read_bytes()),'value':value})
assert len(bindings)==1
b=bindings[0]['value']
assert b['packet']=='submission02' and b['actual_verdict']=='correct'
assert b['actual_input_exact_packet_match'] and b['actual_content_and_structuredContent_exact_archive_match']
assert b['statement_sha256']=='a27e3528d325339dc9671cb58efd71a44b72cdc37b22bca818638c4b956cc20c'
assert b['complete_proof_sha256']=='22c14ab78d639aa648f21dd9262e32cf568dafafce176cb3954fde6a3919e3f5'
copies={name:name for name in ('BASELINE_DOMAIN.md','ACTUAL_STATE_REGION.md',
 'JOINT_SPECTRAL_RADIATION_SYSTEM.md','FULL_TAIL_AND_GEOMETRY_BUDGET.md',
 'ATTEMPTS_AND_FAILURES.md','DEPENDENCY_SCOPE.md','REUSE_MAP.md')}
copies.update({'STATEMENT.md':'submission02/STATEMENT.md','PROOF.md':'submission02/SERVICE_PROOF.md'})
documents={name:(P/source).read_text(encoding='utf-8') for name,source in copies.items()}
for name in ('CONTRIBUTION_MAP.md',):
    if (P/name).exists():documents[name]=(P/name).read_text(encoding='utf-8')
meaning=('Actual fresh correct covers only the exact standalone small O(t) C3 physical '
 'state cost theorem and the written old-section implication under its explicitly retained '
 'premises. It does not certify those old construction/certificate premises, prove nonemptiness, '
 'core feasibility, a nonlinear step, a new state region, normal-residual estimates, t=1/2 '
 'or t=1, general CB/SC, or the old separated candidate.')
gap=('An attained zero-control state with both legal-source compatibility equations solved, '
 'a useful full-tail/finite-feedback upper correction estimate, and a nonlinear legal step '
 'with positive cumulative width, separation, topology and non-diagonal budget beyond old SECTION.')
decision=('Test feasibility of the two complete legal-source core equations and an actual '
 'finite-cost nonlinear step on a genuine attained state, with the infinite wall/tail and '
 'spectral feedback retained. Do not treat source-rate cancellation as negligible or extend '
 'the old chart to t=1/2 or 1 without new estimates. No automatic C105.')
documents['RESULT.md']=(P/'RESULT.md').read_text(encoding='utf-8')+f'''

## Root mathematical and supported-control adjudication

The newly proved contribution is a physical local cost constraint. On the specified real
axial, centered, strictly nested ball-like complete-zero states, with fixed v=1/10,
u in [2/25,9/100] and ||rho_A||C3+||rho_B||C3+|z|<=Kt, arbitrary real u/chi rates
at unit t speed obey a uniform lower wall-plus-core cost, including unbounded scaled rates
and the actual recovered source-center coordinate. If both core coordinates vanish, the
centered whole-wall norm is bounded below. Constants are existential and depend on the
fixed local budgets. Actual walls have all angular modes; finite support is only forced
in a hypothetical vanishing limit. Full outgoing response, true area/mass, and constant
row are retained. This exceeds a special-rate or separate-column norm estimate.

Mathematical grade: RETHLAS_VERIFIED at that scope. Terminal contribution grade:
NO_NEW_TERMINAL_BRIDGE. The new all-mode argument excludes asymptotically negligible
geometry/core compensation by these rates; it does not exclude finite-cost continuation.
No new zero-control state or interval, t=1/2 state, original unit-plane endpoint,
core-only obstruction, normal-R bound or analytic inverse upper estimate. CB=SC=UNRESOLVED.
The spectral retuning matrix and standard gluing are preparation, not new terminal results.

{meaning}
First remaining arrow: {gap}
One recommended decision: {decision}

Actual native exit 0 at {{{{EXIT_TIME}}}}; both Goals read back paused, old Goal unchanged.
Creation time, objective and accumulated counters preserved. All five owned child contexts
closed; the single owned fresh request returned. No automatic C105, canonical write, PR merge,
public release, model/config/account/database change, restart, or extra paid interface.
Private additive archival and CI are separate from mathematical acceptance.
'''
documents['REVIEW_COVERAGE.md']=f'''# Exact C104 independent and actual service coverage

Two new nonauthor native contexts, fork_context=false, reviewed only the same frozen
submission02 before their first reports. Both reported PROVED without a carrying patch;
their complete exposure/accounting records and exact reproductions remain in topology_T009/reviews.
Root contributed mathematics and is not an additional independent reviewer.

One actual existing-service call {b['actual_item_id']}, started {b['actual_started_utc']},
returned {b['actual_returned_utc']}, verdict {b['actual_verdict']}. The actual argument and
returned content/structuredContent match the archived bytes; execution_evidence/{bindings[0]['file']}
records the independent exact binding. STATEMENT SHA256 {b['statement_sha256']}.
Complete submitted SERVICE_PROOF SHA256 {b['complete_proof_sha256']}.

{meaning}
Submission01 was never independently accepted or submitted. Earlier author/root proposals,
preparation, preserved bad center inference and later source-rigidity uses inherit no verdict.
No worldwide-first claim or canonical change. NOT_FORMALIZED; no Lean proof.
'''
documents['ROOT_SCOPE_REVIEW.md']=f'''# Root scope adjudication

Root read the complete selected mathematics, both complete first reports, actual fresh
return and byte binding, targeted failure/correction and scope records. The precise read
hashes are in execution_evidence/ROOT_FINAL_REVIEW_READ.json. Root is an author/adjudicator.

{meaning}
The general-rate argument uses exact all-order real geometry/plane coefficient separation;
it does not infer independence from four individually nonzero columns or from a numerical
Gram determinant. Compactness concerns the real normalized actual states, not a
differentiable SECTION. The finite residue/center family controls the missing coordinates
by a forward estimate; centering alone cannot delete the translation source.

{gap}
The lower speed bound can be integrable. No cumulative unreachability or new physical
state is inferred. Both topology targets remain UNRESOLVED.
'''
documents['RESUME.md']=f'''# C104 actual safe restore point

Same topology Goal/native UUID 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611.
Old Goal 01a080e3-282a-72b1-9b37-66bc1ef76205 remains paused unchanged.
Baseline 2cf802afbfcf469bbb0663b1fb6499ac0c0128c6. Both Goals are actually paused,
same native turn completed with exit0 at {{{{EXIT_TIME}}}}; counters not reset.
No C105 dispatched. Original CB and SC remain UNRESOLVED.

Read RESULT, exact STATEMENT/PROOF, REVIEW_COVERAGE and actual binding first, then
ACTUAL_STATE_REGION, full joint equation and budget/route records as needed. The
accepted proof covers local physical cost, not state existence or nonlinear return.
Frozen packet01, original root proposals, center-transfer correction and author tests
are preserved at their exact statuses. Old selected-state application remains conditional
on its genuine original construction/certificate/infinite-tail premises.

First open arrow: {gap}
One next decision: {decision}
Preserve C064, C095, divergent HEAD/index, old evidence and canonical. No source control,
geometry chart or spectral projector may be silently frozen outside its proven range.
Actual final control is FINAL_CONTROL_STATE.json; hidden global/backend queues UNKNOWN.
No background wakeup or automatic continuation is promised.
'''
documents['PAUSE_HANDOFF.md']='''# Actual supported pause and handoff

The same native turn completed normally with exit0 at {{EXIT_TIME}}. The three author
contexts and two new nonauthor contexts were safely closed through the native interface;
reopened authors reused their same UUIDs. The one owned verifier request returned.
No stage-owned mathematical request is pending. Both Goals are read back paused through
supported requests, old Goal byte-equal to its starting readback. Objective, creation
time, association and accumulated counters preserved; no new Goal or lead.

Final root observation {{FINAL_OBSERVATION}}. Exact requests/readbacks and the final
native/process receipts are in execution_evidence and FINAL_CONTROL_STATE.json.
CB and SC remain UNRESOLVED. No automatic C105, force-kill, service restart, configuration
or database mutation, public release, expert contact, canonical write or PR91 merge.
'''
documents['ROUTE_SELF_REVIEW.md']=(P/'ROUTE_SELF_REVIEW.md').read_text(encoding='utf-8')+f'''

Root decision: {decision}
The accepted local necessary cost is not a prohibition of order-one-cost motion.
The exact absent arrow remains {gap} No new state domain or terminal candidate.
'''
documents['COMPUTATION_ACCOUNT.md']=(P/'COMPUTATION_ACCOUNT.md').read_text(encoding='utf-8')+'''

Root performed no mathematical executable test, floating scattering, scan or optimization.
Its exact radial check is a written proof. Hash/concatenation/curation commands are bookkeeping.
Readonly missing-path lookups, the extra-blank-line concatenation assertion and a nonmatching
curator patch are operational errors, not mathematical rejections; exact records are retained.
The submitted statement/proof were not edited by these bookkeeping repairs.

Three actual author and two nonauthor contexts; native peak at most four including the
existing lead. One actual fresh call. Service internal counts are service-reported;
total hidden backend requests UNKNOWN. Existing requested Astra/ultra preserved;
no model test or config/service/account/database change. No Lean formalization.
'''
documents['ARCHIVE_GUIDE.md']='''# C104 exact private archive map

RESULT gives the mathematical outcome and unresolved terminal arrows. STATEMENT and PROOF
are byte-identical to the actual submitted statement and SERVICE_PROOF in topology_T009/submission02.
That packet also keeps its standalone proof, conditional old application and binding.
Both independent first reports and exact reproduction/error records are under reviews.
The actual service mathematical return and exact argument/return binding are located by
REVIEW_COVERAGE. C095 dependency bytes are pinned without recertifying old premises.

Root proposal/correction/asymptotic notes, earlier packet01 and author preparations remain
separately unaccepted. Raw private events, source-read corpora, credentials/configuration,
model streams, public paper downloads and transport metadata stay LOCAL_ONLY. Only current
continuation_104 additions are archived on the preserved remote parent's tree. No C064,
local fork/index reset, canonical change, public release, PR merge or automatic C105.
'''
for name in ('STATE_DELTA.json','DEPENDENCY_GRAPH.mmd'):
    if (P/name).exists():
        assert not (A/name).exists()
        (A/name).write_bytes((P/name).read_bytes())
roles=[{'kind':kind,'context':context} for kind,context in [
 ('AUTHOR','01a1015d-ee23-7922-8de0-e1a1400658d2'),
 ('AUTHOR','01a1015d-eecd-7411-a066-002f5fbca97f'),
 ('AUTHOR','01a1015d-ef99-7870-b13c-b3ad37d2e1eb'),
 ('NONAUTHOR','01a101ac-a6b5-7112-81e6-f6e45992d40d'),
 ('NONAUTHOR','01a101ac-a74c-7dd3-8a57-e16f9aaee54a')]]
issue=f'''<!-- A01-C104-T -->
## C104 — complete physical matching and real-rate cost

**CB UNRESOLVED; SC UNRESOLVED; NO_NEW_TERMINAL_BRIDGE.**

New scoped theorem: on the specified complete affine double-zero states with arbitrary
infinite-mode centered axial ball-like walls, O(t) C3/source-center budgets and fixed
v=1/10,u in [.08,.09], the actual monopole trace and centered response are at least order t.
The new whole-function all-order argument also gives a uniform local wall-plus-core cost
for every real u/chi rate at unit t speed, including unbounded scaled rates. If both actual
core rows are zero, the whole centered wall speed has nonzero cost. Complete outgoing
response, actual area/mass, infinite tail, weighted constant and source center are retained.

This excludes negligible-cost compensation, not legitimate finite-cost continuation.
No core feasibility, nonlinear step, new zero state/interval, t=1/2 or original p endpoint.
Spectral retuning/standard gluing remain preparation; old existence application is conditional.
{meaning}

Two new independent first reports PROVED and one actual fresh {b['actual_verdict']}
bind exact STATEMENT {b['statement_sha256']} and full proof {b['complete_proof_sha256']}.
Original center-deletion inference and its separate repair, all failed tool attempts,
earlier unsubmitted packet and author-only tests are preserved. NOT_FORMALIZED.

First remaining arrow: {gap}
One recommended decision: {decision}

Private additive commit {{{{HEAD}}}}. Read
[RESULT](https://github.com/ddd99-debug/single-far-field-root/blob/{{{{HEAD}}}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_104/RESULT.md),
[complete submitted proof](https://github.com/ddd99-debug/single-far-field-root/blob/{{{{HEAD}}}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_104/PROOF.md)
and REVIEW_COVERAGE there. Same native lead exited safely; both Goals actually paused,
all owned requests returned. C064, local fork/index, old evidence and canonical unchanged;
PR91 unmerged, no public release, no automatic C105. Archive/CI is not mathematical promotion.
'''
value={'reviewed_by':'root_adjudicator','grade':'NO_NEW_TERMINAL_BRIDGE',
 'complete_derivations_and_failures_read':True,'both_independent_reports_read':True,
 'source_privacy_reviewed':True,'scope_and_prior_contribution_corrections_read':True,
 'reviewed_native_files':review['reviewed_native_files'],'reviewed_reports':review['reviewed_reports'],
 'actual_role_rows':roles,'actual_service_bindings':[{k:row[k] for k in ('file','sha256')} for row in bindings],
 'actual_fresh_status':'RETURNED_correct','actual_fresh_verdict':'correct',
 'fresh_review_meaning':meaning,'independent_review_scope':'Exact frozen submission02; no author/peer/service exposure before first reports; root is an author.',
 'terminal_gap':gap,'byte_exact_documents':copies,'documents':documents,
 'issue_comment':issue,'created_utc':datetime.now(timezone.utc).isoformat()}
target=H/'FINALIZATION_INPUT.json';assert not target.exists()
target.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'documents':list(documents),'actual_service_bindings':value['actual_service_bindings'],
 'grade':value['grade'],'new_model_Goal_Git_or_remote_requests':0}))
