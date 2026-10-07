"""Finalize only after the actual repaired verifier response is present and clean."""
from pathlib import Path
from decimal import Decimal,getcontext
import json,hashlib
getcontext().prec=200
p=Path(__file__).resolve().parent
if not str(p).startswith(chr(92)*2+'?'+chr(92)):p=Path(chr(92)*2+'?'+chr(92)+str(p))
def read(name):return (p/name).read_text(encoding='utf-8-sig')
def native(name):
 r=json.loads(read(name))
 if r.get('structuredContent'):return r['structuredContent']
 return json.loads(next(x['text'] for x in r['content'] if x['type']=='text'))
verdicts=[]
for n in [1,2,4]:
 r=native(f'resp{n}.json');v=r['verification_report']
 req=json.loads(read(f'req{n}.json'))
 assert req['proof']==(p/f'p{n}sent.md').read_bytes().decode('utf-8')
 assert req['statement']==r['statement']
 verdicts.append({'request':f'req{n}.json','response':f'resp{n}.json','verdict':r['verdict'],'critical_errors':len(v['critical_errors']),'gaps':len(v['gaps'])})
assert verdicts[0]['verdict']=='correct' and verdicts[0]['critical_errors']==verdicts[0]['gaps']==0
assert verdicts[1]['verdict']=='wrong' and verdicts[1]['critical_errors']==1 and verdicts[1]['gaps']==1
assert verdicts[2]['verdict']=='correct' and verdicts[2]['critical_errors']==verdicts[2]['gaps']==0
closure=[]
for n in [2,4]:
 c=json.loads(read(f'closure{n}.json'))
 for row in c['files']:
  actual=hashlib.sha256((p/row['path']).read_bytes()).hexdigest()
  assert actual==row['sha256'],(n,row['path'])
 closure.append({'submission':n,'all_supplied_files_unchanged':True,'files':len(c['files'])})
rows=json.loads(read('alln_rows.json'));a=json.loads(read('alln.json'))
assert len(rows)==2047 and a['all_assertions_passed']
gaps=[];pos=neg=0
for j,row in enumerate(rows,1):
 assert row['N']==j
 lo,hi=map(Decimal,row['ImK']);assert lo<=hi
 if lo>0:gaps.append(lo);pos+=1
 else:assert hi<0;gaps.append(hi.copy_negate());neg+=1
assert min(gaps)>Decimal('.000005') and gaps.index(min(gaps))+1==163
assert str(min(gaps))==a['finite_minimum_abs_imag_lower']
assert [pos,neg]==[a['finite_positive_count'],a['finite_negative_count']]
old=json.loads(read('oldcheck.json'));assert all(x['all_unchanged'] for x in old)
first='Construct an exact nonzero-parameter coupled continuation of the dipole pair, with globally entire incidence, admissible real walls and a nonzero common outgoing total field on the actual exterior.'
integrity={'actual_native_submissions':verdicts,'prepared_req3_was_never_sent':True,'complete_requests_match_exact_pNsent_proofs_and_returned_statements':True,'newline_rendition_repair':'exact.json; old proofN.md files preserved, exact native strings extracted with write_bytes','closures':closure,'new_all_order_rows':len(rows),'finite_row_interval_minimum':str(min(gaps)),'old_artifacts_checked_unchanged':sum(x['checked'] for x in old),'old_check':'oldcheck.json','original_problem_solved':False}
(p/'INTEGRITY.json').write_text(json.dumps(integrity,indent=2),encoding='utf-8')
for name in ['NET.md','RESUME.md','RESEARCH_MAP.md']:
 target={'NET.md':'NET1.md','RESUME.md':'RESUME1.md','RESEARCH_MAP.md':'MAP1.md'}[name]
 assert not (p/target).exists(),'Finalizer already ran; do not overwrite a frozen result.'
 (p/target).write_bytes((p/name).read_bytes())
net=read('NET.md').replace('its verdict is pending at this update.','it received actual native correct with zero errors and zero gaps.').replace('Original target UNRESOLVED.','Original target UNRESOLVED. Terminal verdict: CHECKPOINT.',1)
(p/'NET.md').write_text(net,encoding='utf-8')
mp=read('RESEARCH_MAP.md').replace('Fresh joint req4 is pending at this update.','Fresh joint req4 received actual native correct with zero errors and zero gaps, including the supplied contextual dependency and the separate flat-update counterattack.')
(p/'RESEARCH_MAP.md').write_text(mp,encoding='utf-8')
result=f'''# Phase004 result

Terminal verdict: CHECKPOINT.

The original fixed-k, fixed-d, coefficient-one-plane obstacle problem remains UNRESOLVED. No original verified blueprint or exact counterpair is asserted. RH_MODE=RETHLAS_ONLY; configured mathematical roles gpt-6-astra/ultra, effective backend identity UNVERIFIED. This is the same native session, after the already completed initial judgment and B comparison.

## New mathematical result

The actual finite-cutoff LOG walls cannot be completed by changing the field alone within the globally entire plus globally centered-outgoing class used in phase003. A2.md proves that their common global holomorphic Helmholtz zero-field kernel is trivial at every sufficiently small nonzero parameter. This includes arbitrary higher quadratic outer-wall coefficients with the specified canonical first field, second correction and zero higher inner radius coefficients.

The proof is an exact nonlinear geometric obstruction. At infinitely many actual complex wall intersections, the highest active azimuthal order N forces a nonreal normal Gram ratio, whereas two noncharacteristic Helmholtz zero sheets require a rational-angle ratio. alln.py includes every signed beta term and the complete first-field harmonic tail. Orders 1–2047 have directed interval certificates; all N>=2048 are covered by a separate analytic geometric estimate. The finite minimum |Im K_N| is greater than 6.593020034e-6, and the infinite-order tail has positive imaginary part greater than .0009. These bounds are not a cutoff convergence inference.

G.md separately proves the actual paired holomorphic divisibility domain and the actual residual's membership in it. It also provides an intersection-preserving geometry update with rank-five real moment control. Thus individual angular membership and even paired gluing remain true; they are insufficient for the Helmholtz inverse.

I executed a coupled repair that leaves the finite-azimuth class: H=-(1-delta²/(b-a)²)exp(-delta²/t²)/rho_a and rho_b^new=rho_b exp(delta H). S3/proof3 proves that it is entire angular, flat, admissible for small real parameters, and preserves all jets and exact pole radii. It fails because the two new distinct complex sheets are tangent with a common noncharacteristic normal. A nonzero Helmholtz field cannot have those zero sheets. The local orthogonalization alternative and its unsolved global restriction equation are in REPAIR.md; its Section1 is author analysis, not a claimed global construction.

## Actual verification and preserved failure

| Actual request | Actual response | Result |
|---|---|---|
| req1.json / p1sent.md | resp1.json | correct; zero errors/gaps; paired-domain and conditional nodal-angle scope |
| req2.json / p2sent.md | resp2.json | wrong; one false ancillary sensitivity sentence, one missing contextual carrying proof |
| req4.json / p4sent.md | resp4.json | correct; zero errors/gaps; repaired actual LOG obstruction and explicit flat-update counterattack |

The rejected A.md remains unchanged. Its false claim was that the degree-one regular plane derivative changes beta when discarded; its contribution cancels exactly in J_b-J_a. A2 supplies this cancellation. C.md supplies the complete formal recursion and simultaneous cutoff proof missing from the first packet. The computations did not change. The rejected verifier independently reproduced core.json and alln.json exactly. Prepared req3 was never sent separately; its complete conditional theorem and proof were included in actual req4.

## Bounded comparison and net increment

RESEARCH_MAP.md distinguishes matching old assertions from acceptance of their carrying proofs. M47 already contains the infinite entire second repair and actual cubic far-field agreement. M48 already contains a compatible all-order recursion, finite-order physical realizations, endpoint polynomials and complete supergeometric base interpolation. These are not new phase003 closures. P4's explicit single smooth flat realization and LOG's correlated actual residual-membership application remain distinct uses of those ideas. C.md is carrying material, not a new contribution.

The phase004 increment is the paired complex domain, the all-active-order obstruction on the ACTUAL unmodified LOG geometry, and the executed coupled repair's exact new failure. None is a general obstruction for the original obstacle class. Physical outgoing fields need not have the global radial complex continuation used here, and further geometry changes may exit the proved obstruction.

## Exactly one first open physical arrow

{first}

The unmodified LOG field-only completion and the particular flat tangency repair are now excluded, not left as unspecified inverses. A global solution of rho(A-B)H=B modulo delta, or a different coupled mechanism, has not been established. Even such a local continuation would leave the prescribed pure-plane endpoint downstream.

## Reproduction and preservation

Complete proofs: F.md, G.md, C.md, A2.md and proof3.md. Exact submitted closure: p4sent.md, req4.json and closure4.json. The original proofN.md renditions are retained; exact.json records Windows newline duplication in those rendered copies and the byte-exact pNsent.md extraction from the actual unchanged requests. Computation: core.py, alln.py, core.json, alln.json, alln_rows.json and alln.log. Primary nodal-angle context and its proof were read from arXiv:1902.05798, stored as N19.pdf/N19.txt with src.json; the needed complex curved statement is proved directly, not imported from the real planar theorem. Actual native searches are preserved in search.json, s2.json, s3.json and native memory.

To reproduce without changing this frozen phase, copy its materialized core.py and alln.py into a permitted fresh output directory and run alln.py with C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe. No packages are needed. CHECKSUMS.sha256 pins all artifacts; INTEGRITY.json checks exact request/proof/response statement identities and both submitted closures. oldcheck.json verifies 61 phase003 and 84 phase002 artifacts unchanged. All new research is confined to phase004 and append-only native memory. No Git, Goal, B, service, installation or quota changes occurred.
'''
(p/'RESULT.md').write_text(result,encoding='utf-8')
resume=f'''# Phase004 terminal resume

Terminal verdict CHECKPOINT; original problem UNRESOLVED. Same native problem_id c018_original/C018_NATIVE_LEAD_001. RH_MODE=RETHLAS_ONLY. Astra/ultra configured, backend identity UNVERIFIED. Preserve phase004 once pinned and every older phase. No live verifier remains after this finalizer's successful run. Do not repeat initial judgment/B comparison or use old verdicts as proof premises.

Read RESULT.md, A2.md and REPAIR.md before selecting new work. RESEARCH_MAP.md corrects the exact M47/M48 overlap, with proof boundaries. Its four earlier groups remain bounded by the phase003 source map. No new finite-order realization is counted.

Three actual native calls occurred: req1 correct/0 errors/0 gaps; req2 wrong/1 error/1 gap; req4 correct/0 errors/0 gaps. All exact requests/proofs/responses are saved. req3 was prepared only and included as a scope in req4, never sent on its own. The rejected A.md is intact. A2 corrects the degree-one plane-derivative cancellation; C supplies the all-order formal compatibility dependency. Read actual resp2 and resp4, not just this summary.

Strongest new result: A2 rules out every nonzero global holomorphic Helmholtz zero field for the ACTUAL finite-at-each-nonzero-parameter LOG walls. Highest azimuth N depends only on alpha_a,alpha_b and the full signed second coefficient beta. Its K_N is nonreal for all N, independent of arbitrary higher quadratic outer coefficients. Complete first-field l>=66 bounds include low-head outer-tail effects. alln.py checks N=1..2047 with minimum >6.593020034e-6 at N163 and proves the N>=2048 tail analytically. This is not a finite truncation. G proves actual residual paired-domain membership; that remains valid.

The flat global geometry update in S3/proof3/REPAIR Section2 preserves all formal jets, exact poles, nonzero complex radii and real admissibility while creating infinite azimuthal support. It still fails: the new gap is -delta²/(2rho_a)+O(delta³) at old crossings, giving two distinct tangent noncharacteristic zero sheets, impossible for Helmholtz. This selected conditional theorem passed within req4; A2 supplies its actual LOG crossing hypothesis.

Do not extrapolate either obstruction to every physical outgoing field. Global continuation to C* times Q is a restriction of the construction, absent from the original problem. The local orthogonalization update has H=B/[rho(A-B)] on the actual crossing divisor, but its global holomorphic restriction/division problem and small real realization remain open. Allowing both walls gives equation (R4) of REPAIR. Those equations are exploratory author analysis, not a proved inverse; solving the leading angle alone would still not solve all PDE conditions.

Exactly one first open arrow: {first}

Reaching coefficient-one p remains downstream. The task is not complete. Resume with a genuinely coupled/global mechanism or a justified change of field domain; do not repeat the now-excluded field-only LOG inverse, accumulate further finite-order jets, or turn this into general uniqueness.

All proofs, raw interval logs, rejected implementations and verifier records are retained. The byte-exact submitted proof strings are p1sent.md, p2sent.md and p4sent.md, extracted without newline translation from the actual unchanged request JSON. Original proofN.md renditions with Windows newline duplication remain preserved; exact.json records the repair. INTEGRITY.json confirms both supplied closures and these exact request/proof identities. oldcheck.json confirms 145 prior frozen artifacts unchanged. CHECKSUMS.sha256 is final. No Goal/control/Git/B/settings changes were made.
'''
(p/'RESUME.md').write_text(resume,encoding='utf-8')
state={'terminal_verdict':'CHECKPOINT','original_status':'UNRESOLVED','problem_id':'c018_original/C018_NATIVE_LEAD_001','phase':'004','rh_mode':'RETHLAS_ONLY','configured_model':'gpt-6-astra','configured_reasoning_effort':'ultra','effective_backend_identity':'UNVERIFIED','canonical_state_modified':False,'native_verification':verdicts,'req3_prepared_only':True,'author_acceptance':'Exact scopes of clean req1 and repaired req4 only; author-side native verification is not final root adjudication.','net_increment':['actual paired complex trace domain','all-active-order obstruction for actual finite-cutoff LOG field-only completion','executed flat coupled repair fails by noncharacteristic tangency'],'not_new':['M47 entire second repair and cubic data agreement','M48 compatible all-order recursion and finite-order physical realizations','M48 full supergeometric base interpolation'],'first_open_arrow':first,'downstream_obligation':'Reach the original fixed coefficient-one plane or prove original uniqueness for all admissible obstacles.','frozen_prior_files_checked':145,'new_support_roles':0,'goal_operations':0,'git_operations':0,'service_changes':0,'installations':0}
(p/'STATE_DELTA.json').write_text(json.dumps(state,indent=2),encoding='utf-8')
graph='''flowchart TD
  F[Complete first-field proof F and fresh core certificate] --> AL[All signed alpha and beta coefficients]
  C[Existing formal recursion and cutoff proof C] --> LG[Actual LOG walls and formal trace compatibility]
  C --> AL
  AL --> AN[All N invariant: interval core plus analytic N tail]
  G[G: actual intersections and complex nodal-angle necessity] --> OB[A2: no nonzero global common zero field on LOG walls]
  AN --> OB
  LG --> OB
  G --> PD[Actual residual satisfies paired divisibility]
  OB --> FP[Actual noncharacteristic crossings]
  FP --> RT[S3: flat geometry update creates forbidden tangent sheets]
  PD -. does not supply PDE inverse .-> OPEN[OPEN: exact coupled nonzero-parameter physical continuation]
  OB -. requires changed completion mechanism .-> OPEN
  RT -. this repair also fails .-> OPEN
  OPEN --> END[Downstream: prescribed coefficient-one plane]
  END --> ORIG[Original target UNRESOLVED]
  OLD[M47 and M48: matching finite-order conclusions] -. semantic comparison only .-> C
'''
(p/'DEPENDENCY_GRAPH.mmd').write_text(graph,encoding='utf-8')
files=sorted(x for x in p.rglob('*') if x.is_file() and x.name!='CHECKSUMS.sha256')
lines=[hashlib.sha256(x.read_bytes()).hexdigest()+'  '+x.relative_to(p).as_posix() for x in files]
(p/'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps({'terminal_verdict':'CHECKPOINT','original':'UNRESOLVED','actual_verdicts':verdicts,'hashed_files':len(files),'prior_files_unchanged':145,'first_open_arrow':first},indent=2))
