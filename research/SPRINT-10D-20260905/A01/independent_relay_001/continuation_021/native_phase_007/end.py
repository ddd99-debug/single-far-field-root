from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def put(n,s):(p/n).write_bytes(s.encode('utf-8'))
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
req=json.loads((p/'req1.json').read_text(encoding='utf-8'))
resp=json.loads((p/'resp1.json').read_text(encoding='utf-8'))
v=resp.get('structuredContent') or json.loads(resp['content'][0]['text'])
assert req['statement']==(p/'S.md').read_bytes().decode('utf-8')
assert req['proof']==(p/'P.md').read_bytes().decode('utf-8')
assert v['statement']==req['statement'] and v['verdict']=='correct'
assert not v['verification_report']['critical_errors'] and not v['verification_report']['gaps']
assert (p/'core.py').read_bytes()==(p.parent/'phase_006/core.py').read_bytes()
assert json.loads((p/'core.json').read_text())==json.loads((p.parent/'phase_006/core.json').read_text())
assert json.loads((p/'angle.json').read_text())['all_assertions_passed']
old=json.loads((p/'old.json').read_text())
for n,h in old.items():assert sha(p.parent/n)==h,n
counts={};mismatches=[]
for d in ['phase_002_complex_dipole','phase_003','phase_004','phase_005','phase_006']:
 base=p.parent/d;manifest=base/'CHECKSUMS.sha256';count=0
 for line in manifest.read_text(encoding='utf-8-sig').splitlines():
  if not line.strip():continue
  expected,rel=line.split(None,1);rel=rel.strip()
  target=(base/rel).resolve()
  assert target.is_relative_to(base.resolve()),str(target)
  actual=sha(target);count+=1
  if expected!=actual:mismatches.append({'phase':d,'file':rel,'expected':expected,'actual':actual})
 counts[d]=count
assert not mismatches,mismatches
first='Nonzero-parameter globally entire incident continuation of the actual affine or exponential-gap shell with the complete prescribed first field, or a justified coupled repair proving that same global condition.'
accept='''# Scoped author acceptance

Fresh native req1/resp1 returned correct with zero critical errors and zero gaps. The verifier checked the exact nonlinear constructions, complete first-field gauge, all-degree inner/outer source estimates, branch domains, actual affine crossings and local nodal-angle proof. Its fresh core.py and angle.py replays reproduced every supplied JSON value, with the uniform infinite tails checked separately.

I accept exactly S.md, after checking the inner outward-shell sign, the single identity-norm factor in the Bessel bound, all-m harmonic normalization, the outgoing radial-sheet distinction, the full signed second-control moment, the higher-control rescaling and the exponential-gap Schur derivative. The canonical F/core application is included in full; an old PASS is not a premise.

The verifier noted the inherited angle.py opening docstring still describes the old LOG cutoff-order calculation. This is stale metadata only: the executed code in the submitted file has no such cutoff loop, and its output explicitly states the actual affine-crossing scope. The exact submitted source is preserved unchanged; this note supplies the correction without changing its bytes.

ATTACK.md was written after req1 and is not covered by this verdict. Its actual-residual derivation is retained as author-side research. The original problem has no verified complete proof or exact admissible plane counterpair here. No original blueprint_verified is claimed.
'''
put('ACCEPT.md',accept)
result='''# Phase007 result

Terminal verdict: CHECKPOINT

Original goal: UNRESOLVED. Same native session, problem_id=c018_original/C018_NATIVE_LEAD_001, Device A, RH_MODE=RETHLAS_ONLY. Configured mathematical lead and independent verifier are gpt-6-astra/ultra; unexposed backend routing remains UNVERIFIED.

The new complete S/P packet received a fresh actual correct verdict, with no errors or gaps. It proves an inward continuation bound for the ACTUAL outgoing source, paired with the regular-source outer bound, and constructs a new exact exponential-gap coupled shell retaining the full prescribed first field and a three-dimensional Dirichlet kernel. Its two complex angular radius graphs never meet. This is an exact nonlinear bounded-shell/PDE construction with actual outgoing sources; entire incidence at one nonzero parameter is NOT supplied.

The full signed calculation also locates exact complex crossings of the ORIGINAL affine six-control family at angular scale 1/|t|, with nonreal squared angle invariants. A common holomorphic Helmholtz germ fails there. These points are outside the newly certified outgoing domain, so this is not a physical obstruction to that family. It remains unexcluded. The exponential-gap family removes those crossings by changing higher geometry and allowing individual complex radius zeros.

Research continued beyond the submitted candidate. ATTACK.md tests the ACTUAL finite regular-source approximation and its true outgoing inner response. Its outer residual is nonzero at first order in every omitted degree. Explicit interpolation across the nonzero gap restores both traces but fails Helmholtz; all full bounded-shell corrections are exactly psi-U^[L], so global completion returns to the same actual entire-source subspace. This post-submission attack is author-side, not covered by resp1.

Exactly one first open arrow: '''+first+'''

The coefficient-one plane endpoint still fixes every source moment and is excluded in the unchanged small dipole neighborhood; reaching it requires further nonlocal work. Neither auxiliary family is an original counterpair. No whole-class uniqueness claim, Goal change or publication occurs.

Evidence: S.md, P.md (complete dependencies), V.md, core.py/core.json, angle.py/angle.json, req1.json/resp1.json. Scope and actual post-check tests: ACCEPT.md, ATTACK.md, NET.md, RESEARCH_MAP.md, RESUME.md. INTEGRITY.json binds the exact submitted strings and records frozen prior-file checks; CHECKSUMS.sha256 covers this phase's files.
'''
put('RESULT.md',result)
net='''# Net increment and limits

Accepted new scope: the actual inner outgoing source extends inward outside a ball of radius at most C log(c/|t|)^(-1/sqrt(3)), with an explicit complex radial-branch domain. This gives a justified source-domain test. The actual canonical affine crossings have now been computed with their complete signed second-control and infinite tails, but that domain does not reach them. No source singularity there has been proved.

An exact coupled alternative is now constructed: rho_b=rho_a+(b-a) exp((t(v_b-v_a)+theta C_E(t)theta)/(b-a)), with analytic C_E=O(t^2), full three-dimensional shell kernel and complete W. The complex angular gap is nowhere zero. It therefore removes the crossing condition without imposing a global radial field assumption. The original affine family is retained as unexcluded; the new family is not asserted to have a better entire-source tail.

Not counted anew: the canonical first-order inverse, analytic Schur/IFT, outer growing-radius principle, general harmonic entire-source criterion, local plane endpoint test, nodal-angle principle or the broad failure of finite jets to imply global incidence. Their carrying proofs and corrected prior scope are retained. The new crossing calculation is for the actual affine analytic family, not the old finite-cutoff LOG family.

The post-submission actual-residual attack identifies why the new geometric trace inverse plus a bounded-shell PDE solve is still insufficient. It is author-side only. No new complete globally entire incident path, nonzero-parameter A_t frame, pure-plane endpoint or general physical uniqueness proof has been obtained.

First unresolved physical implication: '''+first+'\n'
put('NET.md',net)
oldresume=(p/'RESUME.md').read_bytes()
if not (p/'RESUME0.md').exists():(p/'RESUME0.md').write_bytes(oldresume)
resume='''# Resume from phase007 researched checkpoint

Terminal lane verdict CHECKPOINT; original goal UNRESOLVED. Same native session/problem_id. Preserve phase007 and every older artifact, including exact submitted files and stale-docstring note. Do not repeat initial judgment, B review or the completed historical comparison.

Fresh req1/resp1 is correct with zero errors/gaps. The complete proof P.md includes the full canonical F/core carrying derivation and actual current replay; core source is byte-identical to phase006 and all mathematical JSON matches. angle.py/angle.json adds the actual affine crossing calculation with the full signed second-control moment, low-head effects of the high outer tail, and the full high tails. No old PASS is a proof premise.

Actual inner-source bound: ||Z_l||<=C exp(C delta)(5a/4)^l exp[-delta sqrt(l(l+1))]/(2l+1)!! on |t|<eta exp[-K exp(sqrt(3)delta)]. It yields outgoing continuation for real r>(5a/4)e^-delta and on the radial cover |r|>(5a/4)e^-delta B(theta). The paired regular source has |r|B(theta)<(3b/4)e^delta. These are the actual sources, and the selected s'_0=S_1!=0, q'_0=p-u_0 retain the COMPLETE W. At nonzero t the certified excluded/reached radii are logarithmic; there is no interchange of radius/parameter quantifiers.

The canonical AFFINE family has two exact latitude crossings z=w_+(t)/t,z=w_-(t)/t. Their limit w values are about -0.003854449+0.001526679i and 0.004212585-0.031261580i; their r limits are about 7.495675-0.388292i and -4.102661+21.369547i. Their squared angle invariants have imaginary parts about -0.02447549 and -0.0001512376. The local common Helmholtz germ is zero there. They lie outside the proven outgoing domain: reaching them by such an enclosure requires an O(|t|) source radius, whereas the current bound is logarithmic. No actual outgoing singularity or failure of entire incidence is proved. The affine family remains unexcluded physically.

New exact coupled alternative: rho_a=a+t v_a; rho_b=rho_a+(b-a)exp((t(v_b-v_a)+theta C_E(t)theta)/(b-a)). Its six Schur controls give C_E=O(t^2), exact full kernel dimension3, analytic real admissible walls and the complete prescribed first field. Its gap never vanishes on Q. This changes higher geometry and allows zeros of an individual complex radius. It does not silently retain LOG's globally nonzero-radius assumption. Both source bounds above also hold for this actual family. Neither family has a classified A_t at nonzero t.

ATTACK.md is a subsequent AUTHOR-SIDE derivation, not covered by resp1. For the actual finite regular-source approximation q^[L], the true outgoing inner response has outer residual derivative -sum_(l>L)(2l+1)i^l d_l P_l with d_l!=0. Interpolation V=(r-rho_a)(-R/gap) fixes both traces, but its exact Helmholtz defect has nonzero r coefficient unless R=0. The full bounded-shell correction set is exactly psi-U^[L]. Thus a bounded inverse returns to the actual A_t+iA_t source criterion; the trivial psi=0 removes the required field. This is an actual-load test, not an arbitrary residual countermodel.

Exactly one first open arrow: '''+first+'''

A proposed next global inverse must prove that these actual residuals belong to its entire-incidence/outgoing domain, retaining real wall variations and critical zeros. The nonzero gap alone supplies only trace interpolation. Do not replace that missing domain statement by another shell inverse or finite coefficient computation. The unchanged low-mode argument excludes the pure plane in the small neighborhood of either family; that endpoint remains downstream and requires leaving it.

RESEARCH_MAP.md keeps the completed phase006 comparison by reference and distinguishes the actual-family application, reused tools and new coupled repair. No new whole-history review is needed. No B/support agent, Goal/control/Git/publication, service/settings/install/quota operation or formalization occurred. Backend identity remains UNVERIFIED. All new files are phase007; native memory is append-only.
'''
put('RESUME.md',resume)
mapping=(p/'MAP0.md').read_text(encoding='utf-8').replace('pending independent verdict','freshly returned correct with zero errors/gaps').replace('pending independent verdict','freshly returned correct with zero errors/gaps')
mapping+='\nFinal scoped evidence: phase007 req1/resp1 returned correct. Author acceptance is exactly S.md; ATTACK.md remains outside that verdict. No original-goal closure is counted.\n'
put('RESEARCH_MAP.md',mapping)
graph='''flowchart TD
  O[Original fixed k,d and coefficient-one plane] --> F[Full canonical first field F and infinite core-tail proof]
  F --> A[Actual affine six-control shell]
  F --> E[Actual exponential-gap six-control repair]
  A --> X[Signed second-control moment and exact complex crossings]
  X --> N[Nonreal local nodal angle]
  A --> D[Actual inner and outer source densities]
  E --> D
  D --> B[All-mode contracting and enlarging continuation domains]
  N --> L[Crossings not reached by certified outgoing domain]
  E --> G[No common complex angular-radius crossings]
  B --> H[Open: nonzero-parameter globally entire incidence]
  G --> H
  E --> R[Actual finite-incidence residual attack: author-side]
  R --> H
  H --> P[Open downstream: every exact plane moment]
  P --> C[Original exact physical counterpair]
  V[Fresh native correct verdict on S/P] -. checks only .-> B
  V -. checks only .-> E
  V -. checks only .-> N
'''
put('DEPENDENCY_GRAPH.mmd',graph)
delta={'problem_id':'c018_original/C018_NATIVE_LEAD_001','phase':'007','terminal_verdict':'CHECKPOINT','original_goal_status':'UNRESOLVED','contract_revision':'A_INDEPENDENT_RELAY_V1_20260908','device':'A','rh_mode':'RETHLAS_ONLY','configured_math_model':'gpt-6-astra','configured_reasoning_effort':'ultra','backend_identity':'UNVERIFIED','new_scoped_evidence':['Actual outgoing source contracting enclosure and complex branch domain','Canonical affine complex crossing limits and local nodal obstruction, without a physical continuation claim','Exact exponential-gap coupled shell with full prescribed first field and no common angular-radius crossings'],'verifier':{'request':'req1.json','response':'resp1.json','verdict':v['verdict'],'critical_errors':0,'gaps':0},'post_submission_author_attack':'ATTACK.md, outside req1 verdict','retained_unexcluded':['actual affine six-control family','actual exponential-gap coupled alternative'],'first_open_arrow':first,'original_success':False,'prior_phase_hash_counts':counts,'no_goal_control_git_publication_changes':True}
put('STATE_DELTA.json',json.dumps(delta,indent=2))
if not (p/'DEPS0.json').exists():(p/'DEPS0.json').write_bytes((p/'DEPS.json').read_bytes())
deps=json.loads((p/'DEPS0.json').read_text())
deps.update({'response':'resp1.json','accepted_scope':'S.md only','post_submission_author_only':'ATTACK.md','first_open_arrow':first,'hashes':{n:sha(p/n) for n in ['S.md','P0.md','P.md','D.md','V.md','req1.json','resp1.json','core.py','core.json','angle.py','angle.json']}})
put('DEPS.json',json.dumps(deps,indent=2))
integrity={'exact_statement_request_binding':True,'exact_proof_request_binding':True,'response_statement_binding':True,'native_verdict':v['verdict'],'core_source_byte_identical_to_phase006':True,'core_full_mathematical_json_identical_to_phase006':True,'actual_angle_assertions_passed':True,'phase006_start_snapshot_files_unchanged':len(old),'frozen_prior_manifest_counts':counts,'frozen_prior_mismatches':mismatches,'historical_docstring_note':'ACCEPT.md; exact submitted angle.py preserved','post_submission_attack_not_in_verdict':True}
put('INTEGRITY.json',json.dumps(integrity,indent=2))
print(json.dumps(integrity,indent=2))
