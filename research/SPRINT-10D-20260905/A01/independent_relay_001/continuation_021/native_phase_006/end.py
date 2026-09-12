from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def put(n,s):(p/n).write_bytes(s.encode('utf-8'))
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def jput(n,o):put(n,json.dumps(o,ensure_ascii=False,indent=2))
resp=json.loads((p/'resp1.json').read_bytes())
v=resp.get('structuredContent')
if not v:
    v=json.loads(next(c['text'] for c in resp['content'] if c['type']=='text'))
assert v['verdict']=='correct'
assert not v['verification_report']['critical_errors'] and not v['verification_report']['gaps']
put('ACCEPT.md',r'''# Author acceptance and scope

The actual native req1/resp1 returned correct with zero critical errors and zero gaps. I accept S/P exactly in its stated scope after independently checking the rotation-word product/reindexing estimates, uniform complemented radial inverse, exact pulled-back strong operator, full normal-density formula, and normalized source-moment bound. The verifier reports sequential checking of Lemmas 1--8 and the complete carrying F/core proof, and that its replay reproduced the supplied JSON. Its response is preserved without editing.

This includes the canonical instance's full first-field dependency closure, not merely an assumption that an old first-field PASS existed. The new finite-core replay is a carrying computation only; the new mathematical content is the actual all-mode expanding-radius estimate. No new first-order theorem or general perturbation theorem is counted.

ATTACK.md section 3 is a separate author derivation of a conditional parameter-analyticity test. It was not submitted to the independent verifier, is not used as a premise of S/P, and is not promoted as an independently accepted new closure. The remaining actual entire/two-frame condition is unresolved. No original verified blueprint is produced.
''')
put('RESULT.md',r'''# Phase006 result

Terminal verdict: CHECKPOINT.

The original fixed-k, fixed-d, coefficient-one-plane problem remains UNRESOLVED. This is the same native session and problem_id c018_original/C018_NATIVE_LEAD_001, Device A, RH_MODE=RETHLAS_ONLY, configured Astra/ultra; effective backend identity UNVERIFIED. No original uniqueness proof or exact admissible plane counterpair is asserted.

## Actual mathematical increment

S.md/P.md proves a complete all-degree estimate for the ACTUAL analytic six-control family's outer normal-density moments. With c=3b/4, for all delta>=0 and |t|<eta exp[-K exp(sqrt(3)delta)],

    ||Q_l(t)||op/(2l+1)!!
      <= C exp(C delta) c^(-l-1) exp[-delta sqrt(l(l+1))]/(2l+1).

The whole three-dimensional eigenspace is controlled, including all eigenbasis-column cross terms inside the actual source integrals. A rotation-analytic Banach algebra, a complemented strong Dirichlet inverse with no loss of angular width, and the exact moving-wall normal density supply the estimate. It is not a finite matrix, finite-order jet or numerical tail extrapolation.

Thus all actual local incidences extend to B_R for every fixed finite R when |t| is sufficiently small, with a lower continuation radius c_1[log(c_2/|t|)]^(1/sqrt(3)). The selected field keeps its full first derivative q'_0=exp(ix_z)-u_0 on each such fixed ball. Both complete real walls, the exact shell PDE and the nonzero outgoing inner source are retained. The complete canonical F/core derivation was checked and included with a fresh directed-rounding replay; its normalizations, conjugations, gauge and critical poles were not inferred from an old verdict.

Fresh independent req1/resp1 returned correct with zero errors and gaps, including the carrying canonical application. The exact submitted strings were written with write_bytes and checked against S/P. This is author-side scoped verification, not final root adjudication or an original-target audit.

## Research beyond the scoped estimate

ATTACK.md records two actual attempts to strengthen the estimate into a physical continuation. The combined radiation flux vanishes automatically for the actual signed inner-plus-outer density, so it gives no separate entire-incidence condition. The sufficient inverse smallness condition fails at arbitrarily large angular widths for each fixed nonzero parameter because the canonical velocities are nonconstant. A translated exact physical radial pair shows that this failure is a limitation of the estimate, not a proof of physical nonexistence.

The actual coupled repair still requires the full real-wall/outgoing trace equation after an entire incident correction. Rapid near-wall approximation and the spectral inverse do not establish that this actual residual lies in the domain of a radiation right inverse. A separate conditional analytic-parameter test was derived for the selected analytic coefficient vector; it was not used as a verified premise and does not cover arbitrary smooth two-frame changes. No all-radius classification of A_t was obtained.

## Bounded source comparison

RESEARCH_MAP.md corrects the phase005 analytic-wall comparison. M62 already gives analytic two-wall families with entire nonstationary jets and selected-field global failure; its actual outgoing extraction is zero. Phase005 P3 has the same broad counter-inference, a different proof, a nonzero outgoing part and a stronger exclusion for every field in its exact two-dimensional eigenspace. Its flat jet is stationary. Neither has the canonical nonzero first field. ROUND005 already distinguishes bounded-shell spectral multiplicity from the actual outgoing lifting range. No broad counter-inference or radiation-gap discovery is counted again.

The new estimate concerns the actual canonical family left unclassified by those examples. It increases its rigorously established continuation radius; it does not close the global arrow.

## Exactly one first open arrow

Establish a nonzero-parameter globally entire incident continuation for the ACTUAL analytic six-control family with its prescribed full first field, through two real directions in A_t or a justified coupled repair whose actual residual is in the proved inverse domain.

The proved quantifiers are 'for every R there exists epsilon_R', not 'there exists a nonzero parameter valid for every R'. The latter remains unproved. The downstream exact pure-plane moments also remain necessary, and the prior local endpoint exclusion requires eventually leaving the small dipole neighborhood. Original obstacles are not restricted to the nested class used for this construction.

## Evidence and preservation

P0.md is the new proof alone; P.md includes the complete canonical carrying proof, source code and actual output. req1/resp1 are exact. LP.pdf/LP.txt and src.json preserve the public primary source and extraction; search/search2 retain native theorem-search results. The operational premature LP.txt read is retained in OPS.md. check.json confirms 275 files in the four older frozen manifests are unchanged and the exact request bindings hold. DEPS.json, DEPENDENCY_GRAPH.mmd, STATE_DELTA.json, NET.md, RESUME.md and CHECKSUMS.sha256 preserve the checkpoint. No B, Goal, control, Git, publication, service, model, installation or quota action occurred.
''')
put('NET.md',r'''# Exact net increment

Accepted new scope: an all-mode positive continuation estimate for the ACTUAL analytic six-control sources, including its complete canonical first-field application. The reached radius grows at least as a positive constant times log(c/|t|)^(1/sqrt(3)). Every fixed finite ball is reached on a small parameter interval; the full specified first derivative survives there. This is a quantitative extension of actual nonzero-parameter fields, not another formal-jet construction.

Not counted anew: the canonical first-order inverse; finite-dimensional analytic IFT; the general entire harmonic coefficient criterion; the need for two real directions; analytic two-wall counterexamples to local-to-global inference; or the old separation of shell spectrum from radiation range. M62/ROUND005 comparison and P3's precise stronger/different scopes are in RESEARCH_MAP.md.

Original closure: none. The new bound is exponential in degree at each available nonzero parameter and does not show the zero root-limsup for A_t. No actual two-frame has been proved entire, no general obstruction has been obtained, and no fixed-plane pair exists in this output. The signed-flux and simultaneous-width repair failures are actual method tests, not claims that the canonical family is false. The conditional analytic-parameter test remains a separate unverified author derivation.

First open physical implication: a nonzero-parameter entire incident continuation with the prescribed full W, or an actual coupled repair proving that same global condition. Pure-plane all-mode endpoint equalities remain downstream.
''')
if not (p/'MAP0.md').exists():(p/'MAP0.md').write_bytes((p/'RESEARCH_MAP.md').read_bytes())
put('RESEARCH_MAP.md',(p/'MAP0.md').read_bytes().decode()+r'''

Phase006 addition: S/P's freshly checked estimate is for the actual canonical six-control density, with radius at least c log(c'/|t|)^(1/sqrt(3)). M62 has an exact compact-radius calculation for its different explicit I_1 family; neither that example nor ROUND005 supplies this canonical source estimate. This is a new application/quantitative bound within the current route, not a new general principle or an original-goal closure. The full canonical F/core application was freshly included in req1/resp1, which returned correct with no gaps. ATTACK.md's conditional parameter test is not part of that verdict.
''')
if not (p/'RESUME0.md').exists():(p/'RESUME0.md').write_bytes((p/'RESUME.md').read_bytes())
put('RESUME.md',r'''# Resume from phase006 researched checkpoint

Original problem UNRESOLVED; terminal lane verdict CHECKPOINT. Same native session/problem_id. Preserve this phase and all older outputs. No initial judgment or B comparison should be repeated.

Strongest actual result: the analytic six-control family remains the main unexcluded construction. Its actual source moments now satisfy the all-mode bound S/P(A) on |t|<eta exp[-K exp(sqrt(3)delta)]. This gives actual incident continuation to B_(3b exp(delta)/4), and in particular an explicit lower radius c_1 log(c_2/|t|)^(1/sqrt(3)). All three eigenfields are controlled. The selected complete canonical W and nonzero outgoing first source are retained; q'_0=p-u_0 holds on every fixed finite ball when the parameter interval is made small enough.

Fresh native req1/resp1 is correct, zero errors/gaps. Unlike the previous conditional check alone, this submission includes the COMPLETE canonical F/core derivation and full actual unchanged-arithmetic replay. S/P/request strings match exactly; 275 older frozen files are unchanged. Do not treat an old PASS as a substitute for the supplied carrying proof.

Exactly one first open arrow: nonzero-parameter globally entire incident continuation of the actual analytic six-control family with its prescribed first field, through an appropriate smooth two-frame in A_t or a justified coupled repair. The new quantifiers do not supply a common nonzero parameter for all radii. The pure plane still requires all exact moments and cannot occur in the prior small neighborhood; it is downstream.

Executed post-bound attempts: the actual combined source radiation flux is identically zero, with signed inner/outer cross terms cancelling, so no extra positivity condition follows. The simultaneous-width Neumann estimate fails for each fixed t!=0 because the nonconstant canonical velocity norm grows with width. A translated exact physical radial pair proves that failure is method-level only. Finite entire approximation plus the bounded-shell spectral inverse still does not give an outgoing real-wall inverse on the actual residual. ATTACK.md contains the full residual equation and first unsupported inference. Do not replace it by an arbitrary-load counterexample or finite-mode numerical inverse.

A potentially useful next analytic test is ATTACK.md section 3: if the SELECTED analytic eigenfield has entire incidence on a whole real parameter interval, subharmonic coefficient bounds force a positive common complex parameter disk in the entire-function topology. The complete signed actual parameter coefficients have NOT been shown to have zero such radius, and this conditional author argument was NOT independently submitted. M62's I_1 asymptotic cannot be imported for them. A smooth nonanalytic two-frame in A_t is an additional scope and is not excluded by that analytic-coefficient argument. Choose a further method independently; no route label is mandatory.

The compact ROUND005/C010 comparison is completed in RESEARCH_MAP.md. P3 repeats M62's broad counter-inference but adds nonzero outgoing part and full-eigenspace exclusion, while its stationary flat jets are weaker than M62's nonstationary entire jets. Neither has the canonical nonzero first field. ROUND005 already explicitly separated spectral multiplicity from radiation lifting. Do not count those broad conclusions anew or reopen an unrelated history gate.

All new outputs are phase006 and append-only native memory. Exact proof, requests, response, source/replay logs, comparison, limitations and graph are saved. No Goal/control/Git/B/service/settings/install/quota action or formalization occurred. No original blueprint_verified is claimed.
''')
put('DEPENDENCY_GRAPH.mmd',r'''flowchart TD
  O[Original fixed k,d coefficient-one plane target]
  F[Complete canonical F derivation and fresh core replay]
  W[Full W and factorial real velocities, both poles]
  C[Exact six-control shell and full eigenspace]
  A[Rotation-analytic algebra and complemented strong inverse]
  D[Actual full moving-wall normal densities]
  M[All-degree signed source-moment bound]
  R[Actual continuation to expanding finite balls]
  G[OPEN: entire incidence at a nonzero parameter / coupled repair]
  P[Downstream exact plane moments]
  V[Fresh req1/resp1 correct, scoped]
  H[M62 and ROUND005 bounded scope comparison]
  X[Actual signed-flux and simultaneous-width tests]
  T[Conditional analytic-parameter test, author only]
  F --> W --> C --> A --> D --> M --> R
  R -. insufficient quantifiers .-> G
  G --> P --> O
  V -. independent scoped evidence .-> M
  H -. comparison only .-> R
  X -. no entire inference .-> G
  T -. not a verified premise .-> G
  style G fill:#ffe0e0,stroke:#b00020
  style O fill:#ffe0e0,stroke:#b00020
''')
checks=json.loads((p/'check.json').read_bytes())
deps={'problem_id':'c018_original/C018_NATIVE_LEAD_001','phase':'006','original':'UNRESOLVED','accepted_scope':'actual analytic six-control expanding-ball source estimate','new_proof':'P0.md','complete_submitted_proof':'P.md','carrying_proofs':[{'path':'../phase_004/F.md','role':'complete first-field derivation, copied into P.md','sha256':sha(p.parent/'phase_004'/'F.md')},{'path':'core.py','role':'fresh unchanged-arithmetic first-field carrying replay','sha256':sha(p/'core.py')},{'path':'core.json','role':'complete actual replay output','sha256':sha(p/'core.json')}],'fresh_submission':{'request':'req1.json','response':'resp1.json','verdict':v['verdict'],'errors':len(v['verification_report']['critical_errors']),'gaps':len(v['verification_report']['gaps']),'statement_sha256':sha(p/'S.md'),'proof_sha256':sha(p/'P.md'),'request_sha256':sha(p/'req1.json'),'response_sha256':sha(p/'resp1.json')},'comparisons':{'M62':'staged_continuation/phase_006_comparison/M62_STATEMENT.md, M62_PROOF.md, M62_RESPONSE.json, MANIFEST.json','ROUND005':'staged_continuation/phase_003/f003.md','scope':'comparison only; historical verdicts not premises'},'primary_context':['LP.pdf','LP.txt','src.json','../phase_005/H07.txt'],'unverified_author_derivations':['ATTACK.md section3 conditional analytic-parameter test; not a premise of S/P'],'missing_load_bearing_proofs':[],'frozen_integrity':checks['frozen_checks']}
jput('DEPS.json',deps)
jput('STATE_DELTA.json',{'problem_id':deps['problem_id'],'phase':'006','terminal_verdict':'CHECKPOINT','original_goal_status':'UNRESOLVED','RH_MODE':'RETHLAS_ONLY','device':'A','configured_model':'gpt-6-astra','configured_reasoning_effort':'ultra','effective_backend_identity':'UNVERIFIED','accepted_increment':deps['accepted_scope'],'fresh_verdict':'correct','critical_errors':0,'gaps':0,'first_open_arrow':'A nonzero-parameter globally entire incident continuation for the actual analytic six-control family with its complete prescribed first field, or a justified coupled repair whose actual residual is in the proved inverse domain.','scope_not_promoted':['No all-radius result at fixed nonzero t','No classification of smooth two-frames in A_t','No original uniqueness theorem or exact plane counterpair','No new count for M62 broad counter-inference or ROUND005 radiation gap'],'old_files_unchanged':sum(x.get('checked',0) for x in checks['frozen_checks']),'control_goal_git_changes':False,'formalization':'not undertaken; no claimed compile or axioms result','research_attempts':'ATTACK.md','resume':'RESUME.md'})
lines=[]
for f in sorted(p.iterdir(),key=lambda z:z.name.lower()):
    if f.is_file() and f.name!='CHECKSUMS.sha256':lines.append(sha(f)+'  '+f.name)
put('CHECKSUMS.sha256','\n'.join(lines)+'\n')
print(json.dumps({'terminal':'CHECKPOINT','original':'UNRESOLVED','fresh_verdict':v['verdict'],'files_hashed':len(lines),'older_files_unchanged':sum(x.get('checked',0) for x in checks['frozen_checks'])}))
