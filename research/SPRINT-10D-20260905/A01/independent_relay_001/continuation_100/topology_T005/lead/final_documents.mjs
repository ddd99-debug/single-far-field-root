import fs from 'node:fs';
import crypto from 'node:crypto';
const base='results/c018_topology/T005';
const hash=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const open='Obtain a source-specific exact centered analytic range/cost estimate for the actual complete forcing, strong enough to retain legal distinct geometry, positive analytic width and vanishing incident controls through t=1.';
const next='Use the actual centered full-range estimate as the gate for any future continuation; no automatic C101.';
const roles=[
 ['A','Maxwell','01a0fda3-9623-7e83-8477-1f154cd8eaa6','AUTHOR'],
 ['B','Boole','01a0fda3-96c0-7063-852d-30c21effa05c','AUTHOR'],
 ['C','Hume','01a0fda3-9776-7200-a661-fb2d11c55ea1','AUTHOR'],
 ['R1','Arendt','01a0fdc7-5134-78c1-aae9-ff85eb7008fa','NONAUTHOR'],
 ['R2','Sagan','01a0fdc7-51df-7660-aff4-2e2cbfd5779d','NONAUTHOR']
].map(([role,name,id,kind])=>({role,name,id,kind,status:'RETURNED_AND_CLOSED',requested_model:'gpt-6-astra',requested_effort:'ultra',fork:'NONE',backend:'UNKNOWN',close_receipt:'evidence/'+(kind==='AUTHOR'?'AUTHOR_':'REVIEW_')+role+'_CLOSE.json'}));
for(const r of roles){const c=JSON.parse(fs.readFileSync(base+'/'+r.close_receipt));const result=c.response??c.actual_result??c.result;if(!Object.hasOwn(result?.previous_status??{},'completed'))throw Error('Missing actual completed close: '+r.role);}
const r1=hash(base+'/reviews/R1/REPORT.md'),r2=hash(base+'/reviews/R2/REPORT.md');
if(r1!=='9576c4a4dbe9785bf582c8bad10c65ec83d619fd24ffd9a4112cc723b69bfe46'||r2!=='5325ddcebdd0d5b0170efc8201f38735d401e0abbd807319f8784c0412b62206')throw Error('Report bytes changed');
const docs={
 'REVIEW_COVERAGE.md':`# Completed independent boundary coverage

Exactly two fresh NONAUTHOR contexts independently reconstructed the entire frozen review_packet01 after all three authors returned and closed. Both completed and were closed. Neither received the other's or a verifier's verdict; historical exposure is disclosed by each reviewer.

The manifest binds 64 payload entries, including BINDINGS.json; BINDINGS lists the other 63. Manifest SHA256: ff35cc0d06d03f1bd5ae08b668416e1113d2b7bf8ba54cd1a9156f8ca42fec3c. Statement SHA256: 09ee8b97df7f2cdbc1d4dd13445212147c4bbde75ae7490d28f070113c48ef47. Derivation SHA256: 450ea1c2132c1d7e980c97530fd5f7bdf48f73a5dcd51b42759e6664b1216160. Both checked every binding.

| Reviewer | Exact report SHA256 | Assessment |
|---|---|---|
| R1 Arendt | ${r1} | CHECKPOINT; no new carrying error in the eight corrected scoped claims; historical finite-premise reservation |
| R2 Sagan | ${r2} | CHECKPOINT; same mathematical boundary with explicit documentary/computation qualifications |

Both reconstructed actual sources/fluid domains, complete walls and normals, analytic norms, signed translation and lower cost, centered range/control transition, q-zero divisibility, full shell/adjoint compatibility, all-degree phase transfer, true-port resonance bookkeeping, ball-like geometry, vortices and filtered-source drift. Each read all included mathematical dependencies and repeated four narrow algebra scripts from new byte-identical copies. Coverage was not partitioned, and finite PASS output was not taken as full proof.

Neither freshly certified the missing C095 finite-certificate payload or detailed torus appendix. Local SECTION/winding statements retain their own premises. Both distinguish full range from closure, inverse loss from path failure, moment tests from realized adjoints, source convergence from geometry compactness, and restricted design exclusions from CB/SC uniqueness.

No carrying repair was required. Preserve packet01 and both reports unchanged. FINAL_SCOPE_AND_PROVENANCE_NOTE.md records B's tautological ratio assertion and stale Python reproduction instruction, C's printed annotations, and the absent historical certificate data. These are documentary qualifications, not new reviewer-authored mathematics or a service return.

First open arrow: ${open}

Fresh service NOT_SUBMITTED, zero calls. There is no mature new terminal return eligible for submission; standard covariance, supplied interfaces and auxiliary diagnostics alone do not qualify. NOT_FORMALIZED. CB/SC UNRESOLVED.
`,
 'EVIDENCE_STATUS.md':`# Final evidence status

Selected exact object: review_packet01, complete scoped diagnostics and a researched boundary. Original 64 payload entries remain immutable. Top-level STATEMENT, PROOF, GLOBAL_RETURN_OR_OBSTRUCTION and REUSE_MAP retain their reviewed bytes. Mutable process documents were updated separately; their former live versions are preserved in evidence/pre_closeout_process_snapshot.

Evidence grade: two independent nonformal NONAUTHOR boundary reconstructions, each CHECKPOINT with dependency qualifications. Four successful author finite-algebra runs and eight narrow reviewer repetitions support only listed identities. This is neither fresh historical C095 certification nor an original-target proof. Errors, corrected drafts, tool failures and labels remain separate in the complete reports and final note.

Roles: exactly three authors returned/closed, followed by two fresh nonauthors returned/closed. All five actual close responses report completed prior status. Owned pending child, shell and service requests: zero at closeout. Hidden upstream queues and backend identity: UNKNOWN.

verify_proof_service: NOT_SUBMITTED; requests 0, returns 0, acceptances 0, rejections 0, tool errors 0, pending 0. No uncalled request is relabeled rejected. No acceptance is inherited for changed text. NOT_FORMALIZED, no Lean build/axiom audit.

Contribution: NO_NEW_TERMINAL_BRIDGE. CB UNRESOLVED; SC UNRESOLVED. The actual centered analytic range/cost and legal original-plane endpoint remain unproved. No general uniqueness conclusion follows.

FINAL_READY.json is written only after actual closure/integrity. It attests readiness for root's supported pause, not an already-paused Goal, publication or archive. No automatic C101.
`,
 'RESUME.md':`# C100 / T005 safe mathematical handoff

Terminal verdict: CHECKPOINT. Contribution: NO_NEW_TERMINAL_BRIDGE. Same native lead 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611; predecessor T004; same root-owned topology Goal. No new Goal/lead, Goal API action, archive or automatic C101.

Read RESULT.md, FINAL_SCOPE_AND_PROVENANCE_NOTE.md, REVIEW_COVERAGE.md and review_packet01/STATEMENT.md with its complete proof index. Both independent reports bind that one unchanged packet. No service submission or formalization occurred.

Actual auxiliary materials are concentric balls B_a and B_(a+2pi) with the exact nonconstant-phase l0/l3 incident q0; the local section supplies nearby nested analytic ball-like materials for auxiliary incidence. Named physical competitors are separated tree-of-ball neighborhoods and separately displaced ball-like blind indentations with all true walls/ports. No distinct original-p pair was constructed. CB and SC both remain unresolved.

The affine translation identity gives a conditional inverse lower cost. Actual barycenter centering preserves the entire range at a hypothetical plane endpoint; adding the explicit R=(partial_3-i)q0 column recovers the old pre-endpoint range. Neither gives an upper inverse, Fredholm statement, fixed cokernel dimension or disappearance of a final extra incident coefficient. Source-center convergence of the affine input is uniform over real shifts; geometry/cost compactness is still absent. At a hypothetical endpoint the actual affine shape RHS is Mq0. Shell compatibilities are automatic, but radiating/near-annihilating dual states remain uncontrolled. The polynomial moment countertest is not an actual physical adjoint.

A's resonant retuning crosses a compact phase map but the exact first source leg exists; early plane activation still lacks full correction. B's separator/cylinder exclusions are restricted to stated real geometries, while the bent load fixes amplitudes without closing a second wall. C's explicit vortices block a zero-free shortcut, and filtered-source drift blocks gauge-uniform endpoint preservation of that alternative only. Historical C088/C069/C072/C073 methods are credited, not counted anew.

Exactly one first open arrow: ${open}

ONE next decision: ${next}

All five owned children actually returned and closed; their receipts and full request accounts are retained. No issued noncancellable request remains. Backend and hidden upstream queues UNKNOWN. Root alone may pause/read back the same Goal and perform one guarded private additive archive. Public full papers/extractions remain LOCAL_ONLY; mathematical aliases are bound in mathematical_outputs. Do not alter old stages, original freezes or configuration.
`,
 'PAUSE.md':`# Safe pause boundary for root

This is a mathematical handoff, not a Goal operation. C100 ends at a researched mechanism boundary after substantive source-specific derivation, three complementary authors and two complete independent nonauthor audits. Terminal verdict CHECKPOINT; NO_NEW_TERMINAL_BRIDGE; CB/SC UNRESOLVED.

All three authors and both reviewers returned and were closed through actual native calls. Their completed prior statuses are saved in evidence/*_CLOSE.json. No owned background command, child or already-issued service request remains pending. verify_proof_service was not called. Hidden upstream queues UNKNOWN.

The current lead is finishing its ordinary turn. FINAL_READY.json, once present, records successful integrity and readiness for root's supported pause/readback of the SAME topology Goal. This document does not claim the lead has already exited, the Goal is paused, or an archive was published. Root owns those separate actions. No automatic C101 or old-context resume.

Open arrow: ${open}
`,
 'PAUSE_HANDOFF.md':`# Root handoff index

Use RESULT.md and STATE_DELTA.json for the final scope; REVIEW_COVERAGE.md and both reviews/*/REPORT.md for qualified evidence. Use FINAL_SCOPE_AND_PROVENANCE_NOTE.md for unchanged-packet documentary limits. STATEMENT/PROOF/GLOBAL_RETURN_OR_OBSTRUCTION aliases match review_packet01. No packet02 or fresh submission exists.

FINAL_READY.json is local readiness only. Root alone performs supported same-Goal pause/readback and one guarded private additive archive/readback. Goal status is not changed or attested by the math role. Keep public full papers/extractions LOCAL_ONLY, preserve code and mathematical output aliases, and exclude private raw event streams. No automatic next stage.
`
};
for(const [name,text] of Object.entries(docs))fs.writeFileSync(base+'/'+name,text,{flag:['REVIEW_COVERAGE.md','EVIDENCE_STATUS.md'].includes(name)?'w':'wx'});
const state={utc:new Date().toISOString(),stage:'C100',problem_id:'c018_topology/T005',predecessor:'c018_topology/T004',native_thread:'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611',same_goal:true,goal_owner:'root',goal_actions:0,goal_status:'NOT_QUERIED_OR_CHANGED_BY_MATH_ROLE',terminal_verdict:'CHECKPOINT',contribution:'NO_NEW_TERMINAL_BRIDGE',CB:'UNRESOLVED',SC:'UNRESOLVED',first_open_arrow:open,next_decision:next,selected_object:'review_packet01',reviews:[{role:'R1',report_sha256:r1,status:'CHECKPOINT_QUALIFIED_BOUNDARY_AUDIT'},{role:'R2',report_sha256:r2,status:'CHECKPOINT_QUALIFIED_BOUNDARY_AUDIT'}],service:{status:'NOT_SUBMITTED',requests:0,returns:0,acceptances:0,rejections:0,errors:0,pending:0},formalization:'NOT_FORMALIZED',actual_authors:3,actual_fresh_nonauthors:2,roles,owned_pending_requests:[],known_running_sessions:[],hidden_upstream_queues:'UNKNOWN',backend:'UNKNOWN',public_full_sources:'LOCAL_ONLY',archive_owner:'root',archive_action_by_math_role:false,automatic_C101:false};
fs.writeFileSync(base+'/STATE_DELTA.json',JSON.stringify(state,null,2)+'\n',{flag:'wx'});
fs.writeFileSync(base+'/ROLE_REGISTRY.json',JSON.stringify({utc:state.utc,peak_native_concurrency:4,max_children:5,actual_children:5,all_returned_and_closed:true,roles},null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({documents_written:Object.keys(docs),roles_closed:roles.length,report_hashes:{R1:r1,R2:r2},verifier_calls:0}));
