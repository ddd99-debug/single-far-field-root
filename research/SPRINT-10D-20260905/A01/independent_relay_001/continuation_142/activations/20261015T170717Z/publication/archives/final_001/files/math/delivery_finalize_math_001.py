"""Write scoped closeout mathematics only after both bound native returns exist."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

A=Path(__file__).resolve().parents[1]
M=A/'native/generation/results/c142'; E=M/'extension'; R=E/'review_001'
sha=lambda b:hashlib.sha256(b).hexdigest()
now=datetime.now(timezone.utc).isoformat()
def save(p,obj):p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
def write(name,s):
    p=M/name
    assert not p.exists(), 'Preserve prior bytes: '+str(p)
    p.write_text(s.strip()+'\n',encoding='utf8')

main=json.loads((M/'ACCEPTANCE.json').read_bytes())
actual=json.loads((R/'ACTUAL_RESPONSE.json').read_bytes())
report=actual.get('verification_report',{})
binding=json.loads((R/'FINAL_PACKET_BINDING.json').read_bytes())
request=json.loads((R/'REQUEST_BINDING.json').read_bytes())
started=json.loads((R/'NATIVE_CALL_STARTED.json').read_bytes())
assert main['status']=='RETHLAS_VERIFIED'
assert sha((M/'PROOF.md').read_bytes())==main['proof_sha256']
assert actual.get('verdict')=='correct' and report.get('critical_errors')==[] and report.get('gaps')==[]
assert all(r['unchanged'] for r in binding['files'])
assert sha((R/'REQUEST.json').read_bytes())==request['request_sha256']==started['request_sha256']
assert json.loads((R/'NATIVE_RETURN_BINDING.json').read_bytes())['semantic_match'] is True
assert (R/'OWNED_PROCESS_FINISHED.json').exists()
assert not (E/'ACCEPTANCE.json').exists()

accept={
 'at':now,'status':'RETHLAS_VERIFIED','native_verdict':'correct',
 'native_run_id':started['native_run_id'],'request_sha256':request['request_sha256'],
 'response_sha256':sha((R/'ACTUAL_RESPONSE.json').read_bytes()),
 'statement_sha256':sha((E/'STATEMENT.md').read_bytes()),
 'proof_sha256':sha((E/'PROOF.md').read_bytes()),
 'criterion_sha256':sha((E/'TRANSFERABLE_CRITERION.md').read_bytes()),
 'dependencies_sha256':sha((E/'DEPENDENCIES.md').read_bytes()),
 'critical_errors':[],'gaps':[],
 'theorems':[
  {'name':'T_quartic_product','contribution':'new exact actual-field obstruction on one nonellipsoid family',
   'scope':'For each fixed 0<epsilon<=1 and original k,d,a,c,O, the sound-soft total field of |y|^2+epsilon sum y_i^4<1 has no single-valued holomorphic extension to (C\\[-R,R]) x Q for any 0<R<rho_epsilon, with Q={omega.omega=1}, agreeing with its normalized physical exterior field.'},
  {'name':'T_reference_criterion','contribution':'conditional structural extraction, not a new unconditional reference class',
   'scope':'Explicit conditions C0-C4, including actual field continuation, two full phases, growth, accessible-wall geometry and independently certified whole-layer exclusion, imply reference identifiability against the stated arbitrary CB competitor.'}],
 'quartic_uniqueness':'UNRESOLVED','general_CB':'UNRESOLVED','localized_singularity':'NOT_CLAIMED',
 'all_other_continuation_domains_excluded':False,'uniform_epsilon_resolvent':False,
 'Lean_status':'NOT_FORMALIZED','backend_attestation':'UNKNOWN',
 'world_first':'NOT_CLAIMED','canonical_changed':False,
 'independent_model_review_not_human_peer_review':True}
save(E/'ACCEPTANCE.json',accept)

write('FINAL_RESULT.md',r'''
# C142 final mathematical result — precise reference coverage

## Answer to the authorized main task

T_ell has a complete frozen proof and an actual new native independent `correct` return. For every real k>0, fixed real unit direction d and ellipsoid E of any three positive semiaxes, the same coefficient-one plane p(x)=exp(ik d.x) has the following property: equality of the complete complex far fields of E and any task-admissible smooth CB obstacle D implies D=E. D is nonempty, bounded, has path-connected material, compact embedded one-sided smooth connected full boundary, and connected own exterior. No nesting, exceptional-set inclusion, convexity, analyticity, star shape, size, handle restriction, incidence exception, nonresonance or simple spectrum is added.

The new reference coverage is strict triaxial and oblate ellipsoids. Sphere and prolate are accurate inherited C139/C141 coverage, with the relevant proofs supplied and the endpoints also treated in the current main proof. This does not solve uniqueness for two arbitrary nonellipsoidal CB obstacles. General N/X/CB and general SC beyond this reference result remain UNRESOLVED.

## What closes the new mathematical arrows

1. The actual triaxial coordinate operator, including angular first-order terms, yields commuting self-adjoint A and B, 0<=B<=A and the complete joint basis with every multiplicity. Full-degree leakage estimates give entire complex-angular growth and factorial coefficients for the one original plane.
2. Both real Green layers of the actual normalized outgoing modes supply a common complex-infinity neighborhood and source-paid bounds. Real forward inverses, correct distance branches, radial ODE continuation and monodromy produce the full field and every fixed derivative tail on the slit product. Neither a fixed-m bound nor a freely chosen source is used.
3. The full reflected field is defined before restriction. Both same-line phases and both quadric rulings, with the complete compact-cut curve argument, force each regular accessible unknown wall patch to a whole confocal zero layer. Only after that whole layer is obtained does the exact energy identity eliminate high modes and exclude the second layer.
4. Comparison is confined to the actual unbounded component of G_D minus the focal disk. Nonempty relatively clopen accessible wall, dense nonzero Neumann points and positive distance obtained after containment make connected full boundary decisive. Hidden fluid was not equated to the reference field.

The main proof is PROOF.md; exact hypotheses are STATEMENT.md; DEPENDENCIES.md and DOMAIN_AND_VISIBLE_WALL.md supply the carrying scope. ACCEPTANCE.json and review_001/ACTUAL_RESPONSE.json bind the actual correct return. Frozen author text still says pending where it was written before review; it is preserved rather than rewritten, and the separate acceptance record supplies the later evidence level.

## The one authorized nonellipsoid probe

After the main acceptance and the time gate, the same author studied exactly one explicit family: in y=O^T(x-c)/a,

    K_epsilon={|y|^2+epsilon(y1^4+y2^4+y3^4)<1},  0<epsilon<=1.

It is strictly convex, analytic, CB, and nonellipsoidal. The new independently accepted T_quartic_product excludes a precise continuation mechanism for its ACTUAL original unit-plane field: for any 0<R<rho_epsilon, where rho_epsilon=sqrt(2/(1+sqrt(1+4epsilon))), that field cannot have a single-valued holomorphic continuation on (C\[-R,R]) x Q, Q={omega.omega=1}, agreeing with the normalized physical exterior field.

The whole real wall complexifies using two real parameters. On the exact quadric ruling omega=(1,lambda,i lambda), its common-zero curve obeys z^2+epsilon z^4(1+2lambda^4)=1. A legal ramified branch on Re z>rho_epsilon reaches positive z tending to infinity with lambda tending to exp(i*pi/4)*2^(-1/4). The original full Green response and its full reflection have bounded-angle outgoing amplitudes A,A^sharp of order 1/z, while the SAME two zero equations force A*A^sharp=1. This is the new actual-field contradiction. Source norms are paid by the fixed real forward problem; no uniform epsilon-to-zero inverse is asserted.

The exact angular cost on the positive branch is sup |lambda|^4=1/2+1/(8epsilon). This is a path bound, not a pole location. At epsilon=0 the curve ceases to escape, which preserves the sphere reverse calibration. The result is neither nonexistence of physical scattering, nor uniqueness/nonuniqueness for K_epsilon, nor failure of all possible continuation domains.

extension/PROOF.md and extension/STATEMENT.md contain this theorem. extension/TRANSFERABLE_CRITERION.md extracts the explicit sufficient conditions C0-C4, keeping independently proved whole-layer exclusion C4 visible. This extraction is structural reuse, not a second unconditional nonellipsoid result. The separate extension acceptance and actual response review both outputs without inheriting the main verdict.

## Evidence, novelty and terminal contribution

Both packets are RETHLAS_VERIFIED by their own fresh native correct responses, with empty reported critical_errors and gaps and exact statement/proof/dependency bindings. They are complete nonformal mathematical proofs reviewed by a model; they are not Lean proofs or human expert endorsement. Requested Astra/ultra is confirmed in launch metadata; backend identity is UNKNOWN. No world-first claim is made. Horizon task/run launch permissions were false, so no Horizon formalization was started and no refusal was bypassed.

The main target's reference coverage is closed. The extension supplies a genuine obstacle to direct reuse of its global product continuation, rather than an additional reference uniqueness class. No counterexample search, parameter scan, extra incident field or free physical source was introduced.

## First remaining arrow and sole recommended decision

For a nonellipsoidal reference, one still lacks a proved replacement for the full continuation-and-two-phase slicing mechanism on a domain actually supported by its original physical field, together with a noncircular whole-wall exclusion. The quartic product obstruction does not provide that replacement.

Sole recommended future task: on this same fixed quartic actual field, investigate an angle-cut or branched continuation domain and determine whether two-phase zero-set control survives its real source singular set. No new geometry family or automatic continuation of this proposal is authorized here. General CB remains unresolved. This run ends after review, immutable private archival and safe closure; it does not start C143.
''')

write('FINAL_SCOPE_DELTA.md',r'''
# Coverage and evidence delta

| Object | Actual result | Contribution | Not supplied |
|---|---|---|---|
| T_ell | Every ellipsoid reference, every original k,d, every stipulated smooth CB competitor | New strict triaxial and oblate coverage; full joint modes and focal-disk accessible-wall closure | General uniqueness of two nonellipsoids |
| Sphere/prolate | Accurate inherited C139/C141 scopes, carrying proofs supplied | Dependencies and endpoint consistency | Recounting as new coverage |
| T_reference_criterion | C0-C4 imply reference identifiability | Conditional structural extraction | An unconditional nonellipsoid instance or a hidden arbitrary-wall premise |
| T_quartic_product | Specified product continuation of one explicit positive-epsilon actual field is impossible | New actual-field continuation obstruction | Quartic uniqueness, counterexample, localized pole, universal failure of continuation |
| General N/X/CB/SC | UNRESOLVED outside the proved reference scope | No automatic reduction claimed | A solution of the entire original/topology problem |

See the two independent ACCEPTANCE.json records for exact native hashes. Author, independent review, formalization and global novelty remain distinct. No Lean theorem was produced. Historical author metadata is immutable and does not supersede a later separately bound actual review.
''')

write('TASK_RESULT_MAP.md',r'''
# Actual task-to-result map

| Authorized input | Actual native activity | Frozen result and review |
|---|---|---|
| TASK.md plus UPGRADE_10H.md plus current START_AUTHORIZATION.md | ACTUAL_MAIN_PROMPT.txt (exact path recorded by START_RETURNS.jsonl), one native author main turn | PROOF.md, STATEMENT.md, DEPENDENCIES.md, DOMAIN_AND_VISIBLE_WALL.md; review_001 actual correct and ACCEPTANCE.json |
| Source-bound main intermediate coordinator notes | Same author, no duplicate master | Preserved coordinator notes and lineage; full main freeze |
| Post-correct extension gate plus ACTUAL_EXTENSION_PROMPT_001.md | Same native author, one finite extension turn | extension/PROOF.md, TRANSFERABLE_CRITERION.md and frozen candidate_001 |
| Finite-angle followup and explicit phase-factor erratum | Same actual extension turn | Original followup, separate ERRATUM, SOURCE_COUNTERCHECKS.md; old bytes retained |
| Full main request and carrying dependency originals | One fresh non-author native verifier | review_001/REQUEST_BINDING.json, NATIVE_REQUEST_BINDING.json, ACTUAL_RESPONSE.json, FINAL_PACKET_BINDING.json |
| Full extension request, criterion, complete carrying originals and source/erratum bindings | A different fresh non-author native verifier | extension/review_001 corresponding request, native return and final packet bindings |
| Conditional Horizon permission | Read-only doctor and actual permission check | No Horizon model run or Lean verification; permission restriction preserved |
| Incremental private archival | Single non-model writer on independent author branch | Fixed immutable commits, per-path remote byte equality and protected-ref guards |

The exact dispatched prompt paths and SHA-256 values are the authoritative START_RETURNS/REQUEST_BINDING records. Nothing is reconstructed from a private transcript. Public user inputs, actual prompts, deliberate revisions, mathematical proofs, actual returns and safe runtime metadata are archived; private transcripts and credentials are excluded.
''')

decision={'at':now,'activation_id':'C142_20261015T170717Z',
 'authorized_main':'T_ell','main_status':'RETHLAS_VERIFIED','main_native_run_id':main['native_run_id'],
 'mathematical_status':'T_ell AND scoped extension RETHLAS_VERIFIED; general CB UNRESOLVED',
 'result_level':'RETHLAS_VERIFIED; NOT_FORMALIZED','N_status':'UNRESOLVED','X_status':'UNRESOLVED','CB_status':'UNRESOLVED','SC_status':'UNRESOLVED',
 'main_new_reference_classes':['strict triaxial ellipsoid','oblate ellipsoid'],
 'historical_reference_classes':['sphere','prolate ellipsoid'],
 'extension_status':'RETHLAS_VERIFIED','extension_native_run_id':started['native_run_id'],
 'extension_meaning':'specific product-continuation obstruction; not nonellipsoid uniqueness',
 'structural_criterion':'conditional reused-method theorem, explicitly C0-C4',
 'general_CB':'UNRESOLVED','general_N':'UNRESOLVED','general_X':'UNRESOLVED','general_SC':'UNRESOLVED',
 'next_decision':'Stop this completed authorized run; future authorization may investigate a valid nonproduct continuation/slicing mechanism on the same fixed quartic actual field.',
 'C143_started':False,'formalization':'NOT_FORMALIZED','world_first':'NOT_CLAIMED',
 'stop_status':'SAFE_CLOSEOUT_REQUESTED_NOT_YET_PROCESS_CONFIRMED',
 'old_goal_mutated':False,'canonical_mutated':False}
assert not (M/'FINAL_DECISION.json').exists();save(M/'FINAL_DECISION.json',decision)
assert not (M/'DECISION.json').exists();save(M/'DECISION.json',decision)
write('PAUSE_HANDOFF.md',r'''
# C142 mathematical handoff — no automatic next stage

T_ell and the single quartic actual-field obstruction are frozen with separate actual native correct returns. Exact proofs, dependency maps, author original metadata, erratum and each review are retained. The conditional structural criterion is not a new unconditional nonellipsoid class. General CB and the other general branches remain unresolved.

This mathematical handoff requests safe early closure after the authorized main result and single probe. It is not itself process-stop evidence. The actual end state must be read from runtime/controller/STOP_EVIDENCE.json, process exit observations, the role registry, final supported read-only old Goal query and watchdog CLOSED.json. If any field is missing or unknown, do not report it as closed.

The original T0 is 2026-10-15T17:07:17.830545Z. Hard stop remains 2026-10-16T03:07:17.830545Z. It is never reset. No C143, Pharos, old Goal resume, timer recovery, shared configuration change, paid reset or canonical update is authorized. Nothing in old source-task text overrides those limits.

The next mathematical decision, only if separately authorized, is the one specified in FINAL_RESULT.md; there is no queued research task. Fixed private GitHub links and SHA-256 values are in the publication full-object index. Long unchanged proofs are reused by fixed commit, not duplicated.
''')
print(json.dumps({'at':now,'extension_accepted':True,'main_frozen_unchanged':True,'safe_closeout_not_yet_claimed':True,'response_sha256':accept['response_sha256']}))
