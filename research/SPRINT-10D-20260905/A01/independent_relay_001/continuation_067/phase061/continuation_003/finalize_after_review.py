"""Prepared closeout utility. Run ONLY after author reads/accepts actual req2.
This utility checks evidence identity; it is not mathematical verification.
"""
from pathlib import Path
import json,hashlib,datetime
p=Path(__file__).resolve().parent
utc=datetime.datetime.now(datetime.timezone.utc).isoformat()
q1=json.loads((p/'req1.json').read_text(encoding='utf-8'))
q2=json.loads((p/'req2.json').read_text(encoding='utf-8'))
w=json.loads((p/'resp2_exposed_wrapper.json').read_text(encoding='utf-8'))
texts=[x['text'] for x in w['content'] if x['type']=='text']
assert len(texts)==1
o=json.loads(texts[0]);assert o==w['structuredContent']
assert o['verdict']=='correct' and not o['verification_report']['critical_errors'] and not o['verification_report']['gaps']
assert o['statement']==q2['statement']
assert q2['statement'].encode()==(p/'SUBMITTED_STATEMENT_REQ2.md').read_bytes()
assert q2['proof'].encode()==(p/'SUBMITTED_PROOF_REQ2.md').read_bytes()
assert q2['statement'].startswith(q1['statement']) and q2['proof'].endswith(q1['proof'])
assert '\r' not in q2['statement'] and '\r' not in q2['proof']
(p/'resp2_exposed_text.json').write_bytes(texts[0].encode('utf-8'))
(p/'resp2_structured.json').write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(p/'VERIFIER_REPORT_REQ2.md').write_text(o['verification_report']['summary']+'\n\nCritical errors: []\nGaps: []\n',encoding='utf-8')
binding={'utc':utc,'verdict':o['verdict'],'critical_errors':0,'gaps':0,'returned_statement_exact':True,'submitted_files_exact':True,'complete_req1_dependency_preserved':True,'proof_echo_exposed':False,'private_transcripts_read':False,'raw_HTTP_available':False,'exposed_text_bytes':len(texts[0].encode()),'exposed_text_sha256':hashlib.sha256(texts[0].encode()).hexdigest()}
(p/'RESPONSE_BINDING_REQ2.json').write_text(json.dumps(binding,indent=2)+'\n',encoding='utf-8')
timing=json.loads((p/'REQ2_ACTUAL_TIMING.json').read_text(encoding='utf-8'))
status={'utc':utc,'req1':{'dispatch':'2026-09-20T09:25:30Z','return':'2026-09-20T09:38:04Z','status':'completed correct0/0; author accepted only A-D'},'req2':{'dispatch':timing['started']['current_time'],'return':timing['finished']['current_time'],'status':'completed correct0/0; author accepted A-E exact scope'},'pending':[],'continuation_actual_requests':2,'continuation_mathematical_rejections':0,'continuation_service_transport_failures':0,'stage_actual_requests':5,'stage_completed_requests':5,'timeout_seconds_unchanged':3600,'raw_HTTP_claimed':False}
(p/'REQUEST_STATUS.json').write_text(json.dumps(status,indent=2)+'\n',encoding='utf-8')
(p/'ACCEPT.md').write_text('''# Exact author acceptance scope

Both actual native requests completed correct with zero critical errors and zero gaps. The author read both COMPLETE exposed returns and inspected the complete carrying proofs before acceptance. ACCEPT_REQ1 records the first decision; the final decision accepts the exact combined S2/P2(A-E), including the new physical objective descent theorem E. The actual returned statement equals the exact submitted statement; the request strings bind to the saved UTF8 proof. No proof echo or private service transcript was exposed or claimed read. See REQUEST_STATUS and RESPONSE_BINDING_REQ1/2.

Accepted: exact real adjoint; joint first/second actual shape-jet span on every controlled patch; precise affine/projection scope; localized destruction of a hypothetical nested common-component match; and actual descent at a nonzero stationary full-normal residual when its phase gradients violate the necessary monotone phase-lock. Every boundary/component, source interaction and fixed unit plane remains.

NOT accepted: nonlinear attainable-set density, a bounded inverse, a two-sided quadratic cone in general, global exclusion/realization of phase-lock, compact attainment, original uniqueness or an original counterpair. ATTACK/DEGENERATE_TEST are not covered wholesale. A-D/E are complete supporting physical results, not the original terminal theorem. Original UNRESOLVED; formalization NOT_COVERED; effective backend UNVERIFIED. Classical foundations and the old exact shell interface are antecedents, not newly claimed discoveries. No worldwide priority claim.
''',encoding='utf-8')
(p/'REJECTION.md').write_text('''# Actual rejection record

No mathematical rejection occurred in continuation003: exactly two actual complete requests returned correct0/0. No VERIFIER service/transport failure occurred. The support's first primary-PDF mirror failed with EOF and its dependent extraction/search reported a missing file; the publisher retry succeeded, with the full actual log retained. All earlier historical wrong verdicts and repairs remain unchanged in their original frozen records. Timestamp corrections in ERRATA are operational mistakes, not mathematical rejections. Author-only failed implications are recorded in FAIL/ATTACK/DEGENERATE_TEST and were never submitted as original proofs.
''',encoding='utf-8')
(p/'FAIL.md').write_text('''# Precisely researched failed transfers

1. Real controls cannot be replaced by arbitrary complex C data; the exact adjoint condition is Re(gq)=0, not q=0.
2. Dense signed real span of physical first/second jets is not the nonlinear attainable set: rho and -rho have the same second jet.
3. The new full-objective test gives actual descent outside monotone phase-lock, but local Cauchy data built from an actual field permit that remaining condition locally. Global outgoing/B-boundary compatibility was not supplied by the local field.
4. Global Green/flux tests retain B terms, including 4pi v^infinity(-d)=||Qg_B||². They do not force zero radiation. Re(Uv) has a gradient source and no applicable maximum principle.
5. A null-symbol repair cannot retain only a negative Helmholtz term: the exact flat local test has the competing transverse localization energy at the same order. It is a local model, not an actual physical counterexample or stationary geometry.
6. The quotient v/(i conjugate(U)) has a complex degenerate weight and a nonzero B pole/flux; its regular C condition is not a homogeneous condition on the whole boundary.
7. High-frequency strict descent supplies no uniform inverse or step size; normalized bounded shape directions can have vanishingly small second-order gain. No actual exact matched seed or attained compact sequence was produced.

These are tested limits of mechanism P. They do not assert global impossibility or exhaustion of all future methods. First open original construction arrow: obtain an attained admissible complete second zero wall for the actual fixed unit-plane response. The general-comparison uniqueness alternative also remains unresolved.
''',encoding='utf-8')
(p/'RESULT.md').write_text('''# Continuation003 and terminal-stage checkpoint

Terminal verdict: CHECKPOINT. Original solved? NO. Same session/problem, same06:59:11Z start and14:59:11Z no-new-dispatch deadline. Outer Goal actually remains PAUSED. This is the third and last mechanism P, with no fourth mechanism or automatic redispatch.

## Actual new physical mathematics

For arbitrary separated smooth physical B,C in the stated connected-exterior setting, and ANY nonempty controlled C patch, no nonzero L2 real dual annihilates both all first and all second ACTUAL fixed-unit-plane normal responses on B. Their real span is dense, including after the complete finite shell-normal projection. At a hypothetical strict nested pair A union C versus B union C, a real deformation supported on ANY C patch breaks complete far-field equality at first or second order for every sufficiently small nonzero parameter. This is conditional local instability, not exclusion of the original pair.

The downstream theorem tests the ACTUAL squared complete normal mismatch. At a nonzero stationary geometry, its full Hessian gives an admissible strict descent whenever the residual-adjoint multiplier and field phase gradients are nonparallel or negatively parallel. A positive-residual local minimum must have locally monotone phase-lock db=lambda dtheta,lambda>=0. The proof retains the positive squared first response and full outgoing DtN; frequency is fixed before the small physical step.

Both complete requests actually returned correct0critical/0gaps and were accepted only in their exact scopes: first A-D, then combined A-E. Full statements/proofs, exact UTF8 requests, complete exposed returns, bindings, and author decisions are retained. No private verifier transcript, raw HTTP provenance or effective backend identity is claimed. No numerical PDE fit or formalization was run.

## Old facts reused, new arrow, unchanged original gap

Reused: direct scattering and Cauchy/Rellich foundations, classical shape/layer calculus, and the OLD exact shell normal matching interface with the inner A source retained. New: the inverse-cube second-response argument eliminates simultaneous linear annihilators; the full objective double commutator turns a precise negative symbol into actual nonlinear descent.

Changed: persistent linear invisibility through second order and the stated non-phase-locked stationary barrier are excluded in this physical control map. Unchanged: no general real inverse, signed attainable cone, global phase-lock classification, compact admissible endpoint, full-class uniqueness or exact counterpair. Empty-common-obstacle and arbitrary-contact alternatives are not reduced to this setting.

The local correct was followed by actual further tests. Exact local Cauchy data permit the remaining phase-lock locally; full global identities retain the nonzero B/infinity response; the product and quotient arguments lack their claimed positivity/regularity; and the null-symbol frequency repair retains same-order localization energy. No useful justified exact correction emerges from those tested repairs. This is a researched mechanism boundary, not a resource/service obstruction or an all-route impossibility.

First unproved original construction arrow: pass from these actual real responses to an ATTAINED admissible complete second zero wall for the same fixed unit-plane field. ONE recommended next decision: resolve the WHOLE-C global outgoing monotone phase-locked residual-adjoint system, including its complete B data, before relying on real-control descent for exact matching.

Stage mechanisms U,C,P total3. Continuation actual fresh requests2; stage total5 completed; none pending. The one existing bounded helper was reused, no new helper population/nested master. No model/account/service/control/Git/publication action. Original UNRESOLVED; original formalization NOT_COVERED. Backend UNVERIFIED.
''',encoding='utf-8')
with (p/'RESULT.md').open('a',encoding='utf-8') as f:f.write('\nFinal actual save UTC: '+utc+'.\n')
for name in ['PROGRESS.json','RESUME.md']:
 (p/(name+'.preclose')).write_bytes((p/name).read_bytes())
progress={'utc':utc,'stage':'terminal_stage_20260920','stage_start_utc':'2026-09-20T06:59:11Z','no_new_dispatch_after_utc':'2026-09-20T14:59:11Z','phase':'061/continuation_003','mechanism':'P','stage_mechanism_count':3,'status':'CHECKPOINT_RESEARCHED_P_BOUNDARY','original_solved':False,'original_status':'UNRESOLVED','outer_goal_actual':'paused','model_configuration':'gpt-6-astra/ultra','hidden_backend':'UNVERIFIED','accepted_scope':'req1 A-D; req2 complete A-E, scoped supporting physical theorems only','fresh_requests_this_continuation':2,'stage_fresh_requests_completed':5,'in_flight_verification':None,'helper':'sole existing reused bounded helper complete','first_open_implication':'Attained admissible complete second zero wall from actual real physical control; global monotone phase-lock remains unresolved','next_decision':'Resolve global outgoing phase-locked residual-adjoint system with whole B/C data','stop_reason':'Substantive downstream local/global/null-symbol/quotient attacks do not supply a controlled endpoint; no resource or service blocker; no automatic redispatch','formalization':'NOT_COVERED'}
(p/'PROGRESS.json').write_text(json.dumps(progress,indent=2)+'\n',encoding='utf-8')
(p/'RESUME.md').write_text('''# Current saved resume — continuation003

Read RESULT, ACCEPT, REQUEST_STATUS, S2/P2, both exact actual returns and bindings. Read ATTACK, DEGENERATE_TEST and POST_LOCAL_DECISION for the executed downstream boundary; those notes do not inherit wholesale verification. Original UNRESOLVED, outer Goal actually PAUSED, backend UNVERIFIED. No pending verification/helper or queued next phase.

Accepted exact new scopes: joint actual first/second real normal-response span and conditional common-component instability; actual complete mismatch descent outside the stated monotone phase-lock. The old shell interface and classical direct foundations are fully supplied dependencies, not new original discoveries. No controlled inverse or attained second zero wall exists in this result.

The stage now has exactly U,C,P. Frozen U/C proofs, deductions, deduplication addenda and all historical rejections remain unchanged. This continuation did not stop at its first local correct: it executed the full objective sign test, analytic local hostile model, global retained B/infinity identities, product/quotient failures and degenerate-frequency localization test. The selected mechanism reaches a precise researched global phase-lock/attainment boundary. It is not declared impossible in every future form.

First open original construction arrow: attained whole second admissible zero boundary for the same actual unit-plane response. ONE next decision: investigate the full global monotone phase-locked residual-adjoint compatibility before using real shape descent as an exact matching method. Any later work requires the root's stage decision; none is dispatched here.
''',encoding='utf-8')
with (p/'RESUME.md').open('a',encoding='utf-8') as f:f.write('\nActual final UTC '+utc+'; original stage deadline remains14:59:11Z, not reset. Two actual requests here, five completed stage requests, zero pending. No runtime/quota rejection or service change.\n')
delta={'terminal_verdict':'CHECKPOINT','original_status_before':'UNRESOLVED','original_status_after':'UNRESOLVED','canonical_mutation':False,'accepted_scoped_objects':['req1 S(A-D)','req2 S2(A-E)'],'original_general_physical_gap_closed':False,'original_formalization':'NOT_COVERED','new_actual_fresh_requests':2,'new_mathematical_rejections':0,'new_verifier_transport_failures':0,'primary_retrieval_error_record':'support mirror EOF and dependent missing-file errors; publisher retry succeeded, actual log retained','new_numerical_PDE_solves':0,'mechanism_count_stage':3,'actual_goal':'paused','backend':'UNVERIFIED','first_open_arrow':progress['first_open_implication'],'stop_reason':progress['stop_reason'],'utc':utc}
(p/'STATE_DELTA.json').write_text(json.dumps(delta,indent=2)+'\n',encoding='utf-8')
parent=p.parent
o0=json.loads((parent/'PROGRESS.json').read_text(encoding='utf-8'))
o0['continuation_003_pointer']={'utc':utc,'path':'continuation_003/PROGRESS.json','status':'CHECKPOINT, both exact reviews completed and scoped acceptance saved; no pending work','original_status':'UNRESOLVED'}
(parent/'PROGRESS.json').write_text(json.dumps(o0,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with (parent/'RESUME.md').open('a',encoding='utf-8') as f:f.write('\n\nContinuation003 final pointer '+utc+': RESULT/RESUME/ACCEPT/REQUEST_STATUS record scoped A-E acceptance and the executed P boundary. Stage mechanisms3, actual requests5 completed, no pending verifier/helper or redispatch. Original UNRESOLVED; actual outer Goal remains paused. Earlier proofs and decisions remain unchanged historical evidence.\n')
manifest=[]
for path in sorted(p.rglob('*')):
 if path.is_file() and path!=p/'CHECKSUMS.sha256':
  manifest.append(hashlib.sha256(path.read_bytes()).hexdigest()+'  '+path.relative_to(p).as_posix())
(p/'CHECKSUMS.sha256').write_text('\n'.join(manifest)+'\n',encoding='utf-8')
print(json.dumps({'utc':utc,'binding2':binding,'status':status,'manifest_entries':len(manifest)},indent=2))
