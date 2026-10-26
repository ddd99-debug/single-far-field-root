from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, shutil

A=Path(__file__).resolve().parents[1];F=A/'math/frozen/packet001'
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def write(p,t):
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(t,encoding='utf-8')

R=A/'native/review_001/results/W6_PUBLIC_REVIEW'
ret=json.loads((A/'runtime/review_001/RETURN.json').read_bytes())
assert ret['turn']['status']=='completed'
assert (A/'runtime/review_001/CLOSE.json').exists()
pub=json.loads((R/'PUBLIC_REVIEW.json').read_bytes())
assert pub['verdict'] in ['correct','wrong']
target=A/'review/frozen/review001';assert not target.exists()
shutil.copytree(R,target)
status={'at':now(),'mathematical_outcome':'W6_NO_NEW_CARRYING_ESTIMATE','second_half_established':False,'new_physical_endpoint':False,'public_independent_verdict':pub['verdict'],'public_review_registration':'NOT_REGISTERED','native_registration':'BLOCKED_INHERITED_NOT_RETRIED','native_accepted':False,'fact_id':None,'new_native_facts':0,'horizon_used':False,'lean_verified':False,'proof_sha256':sha((F/'PROOF.md').read_bytes()),'statement_sha256':sha((F/'MATHEMATICAL_STATEMENT.md').read_bytes()),'review_sha256':sha((target/'PUBLIC_REVIEW.json').read_bytes()),'stage_event':'one public independent review returned; research and review dispatch closed','automatic_next_stage':False}
status['terminal_verdict']='CHECKPOINT'
save(A/'coordinator/STATUS.json',status)
save(A/'coordinator/STATE_DELTA.json',dict(status,RH_MODE='RETHLAS_ONLY',history_visibility='Bound full task, targeted original W4/W5/AC6/AFFC sources and inherited exact-byte reading receipts; fresh nonauthor review context',canonical_modified=False,old_goals_modified=False,frozen_instance_changed=False,main_modified=False,PR91_modified=False))
write(A/'coordinator/DEPENDENCY_GRAPH.mmd','''flowchart TD\n AC6[AC6: complete actual torus source and selectors] --> R1[Original-selector Gram diagnostics]\n AFFC[AFFC: full Poisson/load/Gram/complement] --> R2[Incoming-DtN identity and auxiliary limit]\n AC6 --> R2\n W4[W4: scoped first half and same-instance applicability] --> R3[Complete actual signed secant]\n AFFC --> R3\n W5[W5 wrong: candidate provenance only] -. self-contained reproof .-> Repair[Scalar and logarithm repair]\n R1 --> Gap[UNPROVED: signed gain at least 3 e_in squared / 4]\n R2 --> Gap\n R3 --> Gap\n Gap -. not closed .-> Endpoint[No new half endpoint or CB conclusion]\n''')
write(A/'coordinator/FROZEN_INPUT_AUDIT.md','''# W6 frozen input audit\n\nTASK is the exact local user-authorized file, 20,450 bytes, SHA-256 7541cca1449c41e209da16fc993b1cc8772d621aa6a09d013b2fc640dd0e49e3. The user authorization is “执行W6”. There was no pre-existing web task copy; the present private publication first freezes these task bytes.\n\nActivation: RETHLAS_CB_W6_FROZEN_SOURCE_HALVING_001_20261026_20261026T054855Z. T0 2026-10-26T05:48:55Z (Beijing 13:48:55). No fixed research deadline, no quota-exhaustion target, no new or resumed Goal, no watch.\n\nThe physical input is precisely W4's D_src(3/5), with B=B_a, original k,d, unit plane, f_N, theta_*, delta, n,h and all original finite routes, boxes and six-root branch. The archive records explicit B0 and existentially fixed selection predicates; it supplies no evaluated complete parameter tuple. See the byte-identical author WITNESS_AUDIT and DEPENDENCIES for the full selection list. No new selector, radius, wall mode, numerical eta or h was inserted.\n\nSource identity and original raw readback are in math/frozen/packet001/SOURCE_BINDINGS.json. Its fetched/read_status fields record the acquisition event only; actual direct reading is in the separate root, author and reviewer ledgers. Fetch/hash equality is not reading or mathematical acceptance. The original W4 accepted first-half scope, W5 wrong refusal and blocked Rethlas registration are retained.\n''')
write(A/'coordinator/ACTUAL_COMPARISON_TABLE.md',r'''# Actual comparison table

All proof assertions below are scoped to the inherited AC6/AFFC complete physical interfaces. The independent verdict and any issues are in review/frozen/review001; no row is a new native fact.

| Actual quantity | Retained input | W6 derivation / boundary |
|---|---|---|
| A_- | Odd approximation within delta z0/8 | [49/64,81/64] delta² z0²; no evaluated number |
| C | Profile approximation within z0/8 | [49/64,81/64] z0² |
| G | Old 47 delta z0²/64 lower bound | 49 delta z0²/64 via exact selectors |
| gamma | Positive | gamma>=31/32; this is odd alignment, not eta<=1/2 |
| A_+ | Complete passive contribution | D_+ + 2r B_ev + r²H_U, strictly positive floor, no paid relative size |
| eta | 0<eta<=1 | 0<eta<1 and exact sandwich; no half-block interval |
| r_delta | Actual linked passive quotient | Exact incoming-DtN identity and mean -1. Auxiliary finite limit has separately derived t_rad, not paid at frozen delta |
| b, epsilon, H_out | Retained original full transfer and outer rule | W5 candidate scalar caps re-proved; no new actual sign |
| e_in | Positive first-half endpoint | e_in>=203S/1920 rederived; no e_out |
| loaded difference | All three physical coefficients, complement, roots, load/Gram | Exact full-aperture and weak-operator secant; signed gain threshold unpaid |
| parameter / geometry | Fixed entire original safe family | No new t_out, no extra physical motion, no new protection range |

Definitions, strict analytic bounds, evaluated numerical data and acceptance are separate. There is no numerical scattering or truncation certificate. A finite auxiliary constant is not a frozen positive-gap margin. No source-only impossibility theorem is asserted.
''')
shutil.copyfile(F/'authors/author_001/RESOURCE_DELTA.md',A/'coordinator/RESOURCE_DELTA.md')
shutil.copyfile(F/'FIRST_UNPROVED_ARROW.md',A/'coordinator/FIRST_UNPROVED_ARROW.md')
write(A/'coordinator/NEXT_BACKEND_RECOMMENDATION.md',r'''# Unique next recommendation: a separately authorized Pharos +Q task

Park further source-only eta/precision/parameter screening. If a next finite task is authorized, use Pharos only for the specified actual +Q collar flow beginning at E1=D_src(1), B fixed. This is a recommendation, not a dispatch or proof of feasibility.

The target is the full linked physical correction

 || integral_0^a [Obs E^+_(E_lambda)(q_lambda W_mac.nu_lambda)-V_lambda] d lambda ||_Y <= S/48.

Equivalently pay ||C_corr-Q||_Y<=S/48 for the actual flow. Together with the original S/32 source error this would give 5S/96 < e_in/2, with margin at least S/1280. This algebra is task/W5 reuse, not new achievement.

The complete inner and outer backgrounds must change together where appropriate; keep all mouths/channels, physical load/Gram/lifts/complement, fixed positive h, actual roots if used, geometry and strong costs. No source C0 theorem on the old fixed housing automatically covers the new flow. Neither untuned feasibility nor affordable retuning is known. Root retuning is not a free control. Only genuinely consumed chart conditions are required along the flow, with actual endpoint qualification rebuilt. This W6 stage did not begin that research or any W7.
''')
errors=pub.get('critical_errors',pub.get('verification_report',{}).get('critical_errors',[]))
gaps=pub.get('gaps',pub.get('verification_report',{}).get('gaps',[]))
write(A/'coordinator/RESULT.md',f'''# W6 final mathematical result\n\n**The second half from the same current entrance is not established.** New native accepted facts: **zero**. One fresh nonauthor public mathematical review returned **{pub['verdict']}**; native registration remains **BLOCKED**. This is **W6_NO_NEW_CARRYING_ESTIMATE**, not a physical impossibility result or a CB counterexample.\n\nThe first unproved arrow is the existence of t in (3/5,1] for which the actual complete signed aperture-response gain is at least 3 e_in²/4; the exact formula is FIRST_UNPROVED_ARROW.md. General CB uniqueness and exact physical matching remain unresolved. No second-half endpoint or new geometric protection range was obtained.\n\n## Actual work and strongest derivations\n\n1. Reconstructed the original fixed selectors and complete even/odd observation Gram, including the signed passive cross term. The selector analysis yields gamma>=31/32 and G>=49 delta z0²/64. These locate the missing comparison in the relative even energy; they do not pay a half-block.\n2. Independently reconstructed the passive coefficient using the original plane-wave load and full radiation Gram. The correct expression uses the incoming DtN. Its physical-area mean is -1. A full nonzero-trace lifting/collar argument and curvature cancellation derive a finite auxiliary-gap limit with explicit ingredient/error recipes. The required new accuracy radius is not known to include the frozen positive gap, and no favorable signed even-Gram margin follows.\n3. Followed the full fixed-h physical response through all three coefficients, linked load/Gram, six roots, background/complement and moving aperture traces. The exact signed gain and whole-domain resolvent agree; the needed positive lower estimate remains unpaid.\n4. Repaired W5's task-as-source logarithmic citation by a self-contained integral proof. Re-proved the relevant scalar bounds rather than inheriting W5's rejected verdict. These repairs are not new terminal mechanisms.\n\n## Evidence and limits\n\nThe full frozen candidate is math/frozen/packet001/MATHEMATICAL_STATEMENT.md and PROOF.md, with source bindings, original author files, explicit proof scopes and read ledgers. The one public review is review/frozen/review001. It reported {len(errors)} critical errors and {len(gaps)} gaps in its structured report; the raw report controls each exact scope. A public report is not native fact registration, a formal proof, or historical source-existence recertification. W4's old scoped acceptance and W5's original wrong response are unchanged.\n\nNo new floating-point scattering, numerical optimization, parameter sweep, independent complex load, source-root reselection or +Q flow was executed. No physical state moved. No new original-problem terminal link was proved.\n\n## Unique next decision\n\nOnly recommend a separately authorized, focused Pharos +Q actual collar-flow assessment at E1, targeting the full S/48 correction with its physical and geometric costs. Do not continue automatic eta screening. It has not been launched.\n\n## Closeout\n\nThe one-review return is the stage stopping event. No repair/resubmission or next stage is scheduled. Runtime-owned process closure, old Goal read-only state, protected Git refs, private fixed commits and every new-path raw readback are recorded separately in the terminal receipt. Publication changes no mathematical status.\n''')

taskmap={'at':now(),'task_input_sha256':sha((A/'input/TASK.txt').read_bytes()),'roles':[], 'author_iterations':2,'independent_public_reviews':1,'native_registration_requests':0,'new_physical_states':0,'no_next_stage':True}
for role in ['author_001','author_002','review_001']:
    d=json.loads((A/'runtime'/role/'ACTUAL_DISPATCH.json').read_bytes())
    t=json.loads((A/'runtime'/role/'THREAD_START.json').read_bytes())
    rr=json.loads((A/'runtime'/role/'RETURN.json').read_bytes())
    taskmap['roles'].append({'role':role,'thread_id':t['thread_id'],'prompt_sha256':d['prompt_sha256'],'actual_dispatch_at':d['at'],'model_request':d['params']['model'],'effort_request':d['params']['effort'],'service_tier_request':d['params'].get('serviceTier'),'backend_identity':'UNKNOWN_NO_SERVER_ATTESTATION','return':rr,'result_scope':'scoped author derivation' if role.startswith('author') else 'public independent assessment; registration blocked'})
save(A/'coordinator/TASK_RESULT_MAP.json',taskmap)
write(A/'coordinator/RESUME.md','''# W6 saved stopping point\n\nResearch dispatch is closed after one public independent review. Do not auto-resume W6 or launch W7/Pharos. The same physical state remains D_src(3/5), B=B_a; second halving is unresolved. The exact next unproved inequality is FIRST_UNPROVED_ARROW.md.\n\nUse the frozen statement/proof and exact public return, not an author's status label or a positive comment as acceptance. Preserve W5 wrong and old native BLOCKED. A next task requires fresh user authorization and must retain the frozen physical instance unless explicitly changed. The single recommendation is the specific +Q program in NEXT_BACKEND_RECOMMENDATION.md, which has not been run.\n\nNo persistent Goal was created, resumed, edited or completed. Read-only old Goal evidence is in runtime/PROTECTED_GOAL_READONLY.json. Final owned thread/process observations and raw GitHub readbacks are in the terminal archive. No global watch was created.\n''')
contract=json.loads((A/'RUN_CONTRACT.json').read_bytes());contract['status']='MATHEMATICS_FROZEN_REVIEW_RETURNED';contract['review_jobs_started']=1;contract['review_returned_at']=ret['at'];contract['research_dispatch_closed']=True
save(A/'RUN_CONTRACT.json',contract)
checks=[]
for p in sorted((A/'coordinator').iterdir()):
    if p.is_file() and p.name!='CHECKSUMS.sha256':checks.append(sha(p.read_bytes())+'  '+p.name)
write(A/'coordinator/CHECKSUMS.sha256','\n'.join(checks)+'\n')
print(json.dumps({'status':status,'report_files_written':True},ensure_ascii=False))
