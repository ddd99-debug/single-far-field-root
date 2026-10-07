from pathlib import Path
import json, hashlib, subprocess, sys, datetime
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
base=p.parent
def put(n,s): (p/n).write_bytes((s if isinstance(s,str) else json.dumps(s,ensure_ascii=False,indent=2)).encode('utf-8'))
def sha(q): return hashlib.sha256(q.read_bytes()).hexdigest()
reports=[]
for i in (1,2,3):
    req=json.loads((p/f'req{i}.json').read_bytes())
    raw=json.loads((p/f'resp{i}.json').read_bytes())
    v=raw.get('structuredContent') or json.loads(raw['content'][0]['text'])
    assert v['statement']==req['statement']
    assert v['verdict']=='correct' and not v['verification_report']['critical_errors'] and not v['verification_report']['gaps'],v
    sf='S.md' if i==1 else f'S{i}.md';pf='P.md' if i==1 else f'P{i}.md'
    assert (p/sf).read_bytes()==req['statement'].encode('utf-8')
    assert (p/pf).read_bytes()==req['proof'].encode('utf-8')
    reports.append(dict(request=f'req{i}.json',response=f'resp{i}.json',verdict=v['verdict'],errors=0,gaps=0,statement_sha256=sha(p/sf),proof_sha256=sha(p/pf),request_sha256=sha(p/f'req{i}.json'),response_sha256=sha(p/f'resp{i}.json')))
old=[]
for dn in ('phase_002_complex_dipole','phase_003','phase_004'):
    d=base/dn;mf=d/'CHECKSUMS.sha256'
    if not mf.exists():
        old.append({'phase':dn,'manifest':'not present','checked':0});continue
    count=0;bad=[]
    for line in mf.read_bytes().decode('utf-8-sig').splitlines():
        if not line.strip():continue
        h,rel=line.split(None,1);rel=rel.strip().lstrip('*')
        rp=Path(rel)
        assert not rp.is_absolute() and '..' not in rp.parts,rel
        f=d/rp
        if not f.is_file() or sha(f)!=h:bad.append(rel)
        count+=1
    old.append({'phase':dn,'checked':count,'mismatches':bad,'manifest_sha256':sha(mf)})
assert all(not z.get('mismatches') for z in old),old
put('oldcheck.json',old)
# Capture a real raw log of the exact rational computation, without changing old phases.
r=subprocess.run([sys.executable,str(p/'check.py')],capture_output=True)
(p/'check.log').write_bytes(r.stdout+r.stderr)
assert r.returncode==0
put('INTEGRITY.json',{'requests':reports,'exact_utf8_bytes':True,'old_artifacts':old,'arithmetic_check_exit':r.returncode})
deps=[]
for name in ('F.md','core.py','core.json','A2.md','REPAIR.md','RESEARCH_MAP.md'):
    f=base/'phase_004'/name
    deps.append({'path':'../phase_004/'+name,'sha256':sha(f),'role':'frozen first-field application proof/certificate' if name in ('F.md','core.py','core.json') else 'frozen prior scope and comparison; not a premise of new conditional theorem'})
put('DEPS.json',{'first_field_application_boundary':'S/P explicitly assumes complete W. Existing canonical application uses the full F/core proof; native resp1 did not reverify W existence. Hashes locate accessible carrying material; hashes and old PASS are not mathematical premises.','frozen_sources':deps,'new_selected_proofs':reports,'primary_context':['H07.pdf','H07.txt','H15.pdf','H15.txt','src.json'],'primary_dependency':'None imported as a black box; domain forms, moments and all spectral reductions are proved in P/P2/P3.'})
put('NET.md',r'''# Phase005 net increment

The exact nonlinear REAL-SHELL step is now constructed: six real quadratic controls on the outer radius preserve the fixed dipole eigenvalue with multiplicity exactly three. The canonical complete plane-insertion first field fits the universal first-field hypotheses; its frozen first-field proof remains a separate dependency. The actual shell eigenfield is normalized to that entire first direction. This is not a formal-jet realization and not yet a global physical scattering construction.

The common outgoing source is reconstructed on the TRUE exterior, is nonzero for every small nonzero parameter under that first-field hypothesis, and both complete shell traces are zero. What is still local is its incident partner. Its exact entire condition is the all-mode root-limsup of the actual outer source moments, or the equivalent all-radius quadratic-tail bounds. The real admissible subspace A_t controls complex field choices through A_t+iA_t; a plane needs two independent real directions in it.

The actual flat-bump spectral family has A_t=0, despite the exact PDE and identical jets. A separate analytic-wall construction with an external dipole source has an exact two-dimensional eigenspace but every nonzero eigenfield has a real exterior pole. Its positive third-eigenvalue splitting is proved by a closed signed formula. That second counterattack has the stationary flat dipole jet, not the canonical plane tangent. These are actual coupled-wall/PDE tests, not arbitrary loads. They refute different proposed completion implications and do not classify A_t for the analytic six-control family.

The exact plane is excluded in the entire small spectral neighborhood by its degree-one and monopole coefficients. That is a local endpoint check only. Any eventual curved-incidence route must leave this neighborhood to reach the prescribed coefficient-one plane.

Actual fresh verdicts: req1/resp1, req2/resp2, req3/resp3 are all correct with zero critical errors and zero gaps within their complete stated scopes. None is original success. RESEARCH_MAP.md records the differences from M47/M48, old source criteria and phase004 LOG without a closure count. No old proof or verdict was overwritten.

Exactly one first open arrow: establish a nonzero-parameter globally entire incident continuation for the ACTUAL analytic six-control family, with the prescribed complete first field, by proving its full source-moment condition or a justified coupled repair's corresponding condition.

The coefficient-one plane endpoint remains downstream. Original target UNRESOLVED.
''')
put('RESULT.md',r'''# Phase005 result

Terminal verdict: CHECKPOINT.

The original fixed-k, fixed-d, coefficient-one-plane obstacle problem remains UNRESOLVED. No original proof or exact admissible counterpair is asserted. RH_MODE=RETHLAS_ONLY; Device A; configured mathematical roles gpt-6-astra/ultra; effective backend identity UNVERIFIED. This is the same native session and problem_id c018_original/C018_NATIVE_LEAD_001.

## Strongest new construction

S.md/P.md constructs an exact nonlinear family of real nested shells near the complex dipole pair. Six quadratic outer-wall controls solve an infinite-dimensional Dirichlet problem by an exact Schur complement, preserving eigenvalue 1 with multiplicity three. The theorem assumes a complete compatible first field W and retains that whole field as the Eulerian derivative; the canonical first field is supplied by the frozen F/core proof, not by an old PASS. The new verifier explicitly did not reverify existence of W.

The complete outer and inner zero traces and a nonzero outgoing source on the actual exterior are obtained. Their incident partner is initially defined inside the outer wall. Global entire continuation is equivalent to

    limsup_l (||Q_l(t)||_2/(2l+1)!!)^(1/l)=0,

for the actual outer normal-density moments. No finite matrix or local analytic norm proves this condition. The exact coefficient-one plane additionally requires every Q_lm to equal its plane coefficient.

## Actual physical counterattacks and limits

S2.md/P2.md shows that entire-admissible eigenfield coefficients form A_t+iA_t for a real moment subspace A_t; a fixed plane requires dim_R A_t>=2. The exact flat-bump spectral family has A_t=0: its actual nonanalytic outer patch excludes every nonzero analytic common field on the true exterior, without global radial complex continuation or a nonzero-normal-derivative hypothesis.

S3.md/P3.md tests the attempted analytic-wall repair. An explicit transverse exterior dipole and central Neumann dipole give actual analytic zero walls, a nonzero outgoing part and exact shell multiplicity two. The third eigenvalue splits with the strictly positive exact numerator

    b^3/[(1+b^2)(L^2-b^2)]-a^3/[(1+a^2)(L^2-a^2)], L=9pi/2.

Every nonzero field in that entire shell eigenspace carries the actual real exterior pole, so no entire-incidence common physical field exists. Its flat reparameterization has the stationary dipole jet, not the canonical nonzero plane tangent. It does not refute the analytic six-control family's continuation.

The actual source estimates, attempted complex mixing and source-enclosure repair are preserved in ACTUAL_TEST.md and REPAIR.md. Enclosing more source points is allowed by the original disconnected-obstacle class; the particular finite-source incidence obtained that way decays at infinity and cannot equal the fixed plane. No new auxiliary counterpair is claimed from that algebra.

## Fresh independent verification

| Complete request | Actual response | Scope |
|---|---|---|
| req1.json, exact S.md/P.md | resp1.json: correct, zero errors/gaps | Conditional exact nonlinear shell construction, full source criterion and selected-field flat-bump test |
| req2.json, exact S2.md/P2.md | resp2.json: correct, zero errors/gaps | Actual entire-extension subspace, all-field flat-patch exclusion and local plane endpoint test |
| req3.json, exact S3.md/P3.md | resp3.json: correct, zero errors/gaps | Explicit analytic walls, complete multiplicity-two proof and unavoidable real exterior pole |

Every statement and proof string was saved with write_bytes and checked against its exact request. All original submissions remain unchanged. These native scoped checks are not final root adjudication or a final nonauthor audit. FAIL.md retains the operational cross-cell memory-copy failure and research failures; it caused no resubmission or proof change. All complete proof strings and actual verdicts were appended to native memory. The exact rational rank-six computation and raw log are in check.py, check.json and check.log; no numerical spectral approximation was used.

## Exactly one first open arrow

Establish a nonzero-parameter globally entire incident continuation for the ACTUAL analytic six-control family, with the prescribed complete first field, by proving its full source-moment condition or a justified coupled repair's corresponding condition.

For the fixed analytic family, this asks whether its actual real subspaces A_t contain the two coefficient directions needed to continue the normalized dipole eigenfield with its prescribed derivative. Their infinite tails are unclassified. The local spectral inverse, formal coefficients, analyticity and tested repairs do not close this implication. The pure-plane endpoint is still further downstream and is absent in the proved small neighborhood.

This is a researched mathematical checkpoint after executing the nonlinear construction and two actual-domain counterattacks, not original completion or a stop based only on a verifier pass. RESEARCH_MAP.md preserves the bounded old/new comparison. DEPS.json and DEPENDENCY_GRAPH.mmd separate hypotheses, proofs, contextual literature and open arrows. oldcheck.json checks the older frozen manifests unchanged. No Goal, control, Git, B, model, service, installation or quota operation occurred.
''')
put('RESUME.md',r'''# Resume after phase005 researched checkpoint

Original problem remains UNRESOLVED; terminal lane verdict CHECKPOINT. Preserve this phase and all older outputs. No initial judgment, B comparison or whole-history gate should be repeated.

Strongest unexcluded candidate: the ACTUAL analytic six-control family in P.md. Given the complete compatible first W, rho_a=a+t v_a, rho_b=b+t v_b+theta^T C_*(t,0)theta has exact fixed eigenvalue 1 of multiplicity three, an exact eigenfield with derivative W, both whole zero walls, and an actual nonzero outgoing inner source. The incident outer source is local; its global entire condition is still unproved. Do not roll the state back to finite jets or LOG's excluded global complex field class.

Fresh native req1/resp1, req2/resp2, req3/resp3 are correct with zero errors/gaps in their exact scopes. req1 explicitly assumes W and does not freshly verify its existence. Its canonical application retains the full frozen phase004 F/core carrying proof (DEPS.json). New statements are universal or fully explicit and do not use a historical verdict as a premise. S/P files are byte-identical to exact req strings; INTEGRITY.json records this.

Actual entire-extension space: for the real Schur eigenbasis, M_l(t)=-integral y_l(|y|)Y_lm(yhat)partial_nu psi_j(y)dS. A_t consists of real vectors with all-radius bounded normalized square sums. Complex admissible coefficients are A_t+iA_t, so complex mixing cannot hide the failure of either real direction. Plane incidence needs dimension at least two and all exact plane moments. The degree-one/monopole argument excludes the pure plane on the entire small spectral family, leaving a nonlocal endpoint problem.

Executed failed repairs: the actual flat spatial bump followed by exact spectral correction preserves all jets but gives A_t=0 for every nonzero t, by a flat analytic-germ argument on the true exterior. Requiring analytic walls alone does not repair the inference: P3's explicit external-pole construction has exact analytic zero walls and multiplicity exactly two, yet every eigenspace combination has the exterior pole. Its jet is the stationary dipole jet, not the canonical plane tangent. Do not conflate these two families with the unbumped analytic six-control family.

Source enclosure is allowed in principle by disconnected original obstacles. REPAIR.md records the exact alternative entire/outgoing decomposition of P3's field if all sources were enclosed, and why its finite standing-wave incidence still cannot be the plane. No such auxiliary enclosure pair was asserted or used as original success.

Exactly one first open arrow: prove the complete entire source-moment condition at nonzero parameter for the actual analytic six-control family with the specified first field, or for a justified coupled repair. A concrete next test is whether A_t admits a smooth two-direction continuation of the normalized dipole coefficients with the required first derivative; this requires an actual all-l estimate for the exact Schur densities, not a cutoff or another formal jet. The present direct bound has only a finite radius and gives no such estimate. No sign or range verdict for this actual tail has been established.

Primary domain-deformation proofs were downloaded inside this phase as H07/H15 and read; relevant definitions, full statements and non-use boundaries are in P.md. No black-box source supplies the missing global arrow. All fresh searches, proofs, computations, actual verdicts, operational failure and scope comparisons are retained. No runtime fallback, service change, B action, Goal operation or publication occurred.
''')
put('STATE_DELTA.json',{'problem_id':'c018_original/C018_NATIVE_LEAD_001','phase':'005','terminal_verdict':'CHECKPOINT','original_status':'UNRESOLVED','rh_mode':'RETHLAS_ONLY','device':'A','configured_model':'gpt-6-astra','configured_effort':'ultra','effective_backend_identity':'UNVERIFIED','new_scope':'Exact nonlinear real-shell spectral continuation and actual global-incidence tests; no original physical counterpair','fresh_verifications':reports,'first_open_arrow':'Nonzero-parameter entire source-moment condition for the actual analytic six-control family with prescribed first field, or a justified coupled repair','old_sources_changed':False,'control_goal_git_services_changed':False,'whole_goal_completed':False,'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})
put('DEPENDENCY_GRAPH.mmd',r'''flowchart TD
  O[Exact original fixed k,d coefficient-one plane] --> T[Original target UNRESOLVED]
  W[Complete W hypothesis; canonical F/core proof separate] --> S[P: six-control exact Schur reduction]
  B[P: full dipole spectrum and exact moment map] --> S
  H[H07/H15 primary proofs read] -. contextual techniques only .-> S
  S --> R[Actual real zero walls and shell eigenfield]
  R --> L[P: exact local incident and outgoing source]
  L --> Q[P/P2: all-mode entire moment criterion]
  Q --> A[P2: real space A_t; complex space A_t+iA_t]
  A --> X[OPEN: entire incidence for analytic canonical family]
  X -. only if solved .-> C[Auxiliary exact physical continuation]
  C -. further unproved nonlocal endpoint .-> T
  R --> F[Exact flat spatial bump with identical jets]
  F --> Z[P2: actual analytic-germ obstruction, A_t=0]
  E[P3: explicit exterior dipole field] --> N[Actual analytic zero walls]
  N --> D[P3: exact positive splitting, full kernel dimension 2]
  D --> P[P3: every eigenfield has real exterior pole]
  P --> Y[No entire-incidence physical field for this pair]
  V1[resp1 correct scoped] -. audit .-> S
  V2[resp2 correct scoped] -. audit .-> A
  V3[resp3 correct scoped] -. audit .-> D
''')
# Keep the earlier live resumes/drafts; only update the final checkpoint files.
files=sorted(f for f in p.iterdir() if f.is_file() and f.name!='CHECKSUMS.sha256')
put('CHECKSUMS.sha256',''.join(sha(f)+'  '+f.name+'\n' for f in files))
for line in (p/'CHECKSUMS.sha256').read_bytes().decode().splitlines():
    h,n=line.split('  ',1);assert sha(p/n)==h
print(json.dumps({'terminal':'CHECKPOINT','new_files_hashed':len(files),'old_checked':sum(x.get('checked',0) for x in old),'old_mismatches':0,'request_proof_byte_checks':3,'original':'UNRESOLVED'}))
