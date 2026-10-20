from pathlib import Path
from datetime import datetime,timezone
from decimal import Decimal,localcontext
import json,hashlib,shutil
A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_155/activations/20261020T201109Z')
R=A/'runtime';O=A/'native/generation/results/c155';V=O/'review_002';D=O/'final_001'
load=lambda p:json.loads(p.read_bytes());sha=lambda b:hashlib.sha256(b).hexdigest();now=lambda:datetime.now(timezone.utc).isoformat()
accept=load(V/'ACCEPTANCE.json');assert accept['verdict']=='correct'
assert load(R/'ROLE_REGISTRY.json')['native_verifications_inflight']==0
assert not D.exists();D.mkdir()
def save(name,value):
 p=D/name;p.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
def write(name,value): (D/name).write_text(value,encoding='utf8',newline='\n')
with localcontext() as c:
 c.prec=60;lo=Decimal(5);hi=Decimal(129)/25
 def G(x):return 2*x**3-15*x**2+24*x+1
 for _ in range(180):
  mid=(lo+hi)/2
  if G(mid)>0:hi=mid
  else:lo=mid
 s=(lo+hi)/2;cstar=1/(s.sqrt()*(s-3)).sqrt();rc=Decimal(2).sqrt()*cstar
 q=((Decimal(3).sqrt()-1)/2).sqrt();rho_old=cstar/q;rho_new=Decimal(147)/125*rc
 cosh=(Decimal('.2').exp()+Decimal('-.2').exp())/2
 d0=(Decimal(7)/3-Decimal(8)/5*(cosh-1)).sqrt();rb=(2/(1+d0)).sqrt();b0=rb*Decimal('-.05').exp()
 approx={k:str(v) for k,v in {'rho_old':rho_old,'rho_new':rho_new,'rc':rc,'b0':b0,'open_proof_cutoff_rc_over_b0':rc/b0}.items()}
save('DISPLAY_CONSTANTS.json',{'scope':'Illustrative decimal evaluation only; no numerical result carries the proof. Exact radical constants and rational certificate are authoritative.','values':approx})
write('RESULT.md',f'''# C155 — actual full-row source bound and a proper physical exclusion

The full homothetic target is **CHECKPOINT / UNRESOLVED**. There is an independently reviewed limited physical success. General nonhomothetic T_QN and general CB uniqueness remain unresolved; no counterexample was constructed.

## New mathematics

For the original quartic K, actual D=rho K, every fixed k>0, original d and coefficient-one plane wave, the complete actual moment row satisfies

    ||M_l||_2 <= C(rho,k,d) sqrt(2l+1) (rho b0)^l, for every l>=0,
    b0 = exp(-1/20) [2/(1+sqrt(7/3-(8/5)(cosh(1/5)-1)))]^(1/2).

This is an actual-response estimate, not an arbitrary-density estimate or a finite truncation. A certified complex rotation strip, global non-null chord bound, full weak-kernel Schatten holomorphy and invariant regularized determinant supply the inverse on that strip. The mass-weighted bilinear-transpose equation keeps the original illumination and physical normal density. Averaging the complete degree-l representation retains every m and both phases.

The complete Hankel series with derivative tails continues this same outgoing field to r>rho b0. Both Green terms on a smaller representation sphere, the entire original complex-wall path and the original unit-plane growth then exclude collision whenever rho b0<rc.

In particular, for all original k,d,

    0 < rho <= rho_new = (147/125) rc

is excluded, including its stated endpoint. Here rho_new is approximately {approx['rho_new'][:14]}, strictly greater than the old open cutoff rho_* approximately {approx['rho_old'][:14]}. The proof also covers the open interval rho<rc/b0; rho_new is a convenient conservative closed cutoff, not an optimal value. Combining with the fully supplied unchanged C154 energy inequality excludes every ratio when 0<k<=k_new, where

    k_new=Rmax^(-1) sqrt(pi^2/(1-rho_new)^2+6).

The explicit joint dual construction retains the full interior Hankel tail. In the new range its combined known term plus residual satisfies DC. The full shell eigenspace, every multiplicity and the real low block are retained in the strict actual Green pairing and positive pairwise normal-trace distance. No complexity bound for the dual polynomial degree is claimed.

## Evidence and exact limits

Native run `{accept['native_run_id']}` actually returned **correct** for the four claims in [STATEMENT](../review_002/STATEMENT.md) and the complete [PROOF](../review_002/PROOF.md). This is RETHLAS_VERIFIED_NONFORMAL, not Lean. The first full native review returned wrong: the submitted dual test normalizations were incomplete and one Hilbert residual used the wrong conjugation. Those original bytes and return remain in ../review_001/. A single concentrated repair supplied the exact physical test identities, corrected the bilinear residual and clarified alpha; ../review_002/REPAIR.md and PROOF_DIFF.patch record every change. The revised full chain was re-reviewed independently; no old correct was inherited. [ACCEPTANCE](../review_002/ACCEPTANCE.json) binds the exact statement, proof, request and return; [prompt binding](../review_002/ACTUAL_PROMPT_BINDING.json) distinguishes raw bytes from normalized text. The author's earlier NONE labels remain untouched as historical freeze status. No literature-first claim is made.

Direct reuse is the complete C154 physical layer foundation, exact quartic escape geometry and collision energy inequality. The new strip, actual full-row estimate and enlarged physical exclusion are this packet's contribution. C153 high-frequency/finiteness is not a carrying dependency. External classical statements and their exact use are in [DEPENDENCIES](../review_002/DEPENDENCIES.md); full downloaded article PDFs/text are retained locally, with identity/provenance, rather than republished as our proof.

Coordinator post-freeze cross-chord followthrough and parked notes remain AUTHOR_RESEARCH and are outside this acceptance. They do not enlarge the physical exclusion. In particular, a common analytic strip does not make inverse norms uniform as the real wall gap collapses.

The native theorem-search and memory MCP calls reported approval-policy refusals; that record is preserved. No permission was changed or rejected endpoint retried. The reviewer separately used the already available public web tool for primary-source checks. Audit records were persisted by the unchanged workspace-local verification functions; no successful MCP memory call is claimed. The original native report and a separate OPERATIONAL_SCOPE_CORRECTION.md distinguish on-disk from invocation-effective configuration. These tool observations are distinct from the mathematical rejection and repair.

## First unproved arrow and next decision

Under the same original two-wall collision relation, in the remaining curved region where rho b0>=rc, prove an actual same-density bound

    ||M_l||_2 <= C(1+l)^N r0^l for every l, with r0<rc.

The first missing input on this selected route is this strict correlated exponent, not the downstream Green bridge. It is a sufficient mechanism; no necessity for every possible proof of noncollision is asserted. The current joint dual can make its residual small but cannot yet lower the combined actual known term beyond the proved exponent. One-frequency scaling cannot be iterated at other frequencies; new imaginary rotation centers cannot be assumed to carry the same analytic domain. These tests do not prove the target impossible.

**Unique recommended next decision:** retain the new theorem as a finished tool and require genuinely two-wall, same-density cancellation in the remaining region before expanding this construction. Do not continue ordinary inverse or strip-constant polishing as a substitute for that input. No next round is started by this recommendation.

The complete Xi interval stays [b,b+s_tr], s_tr=min(s0,mu_src/(4M1)); the original C0!=0 restriction is unchanged. No new middle arrival was proved.

Final process closure and the mathematical commit/readback are recorded in a separate subsequent terminal receipt. This mathematical report does not infer operational closure from the verdict.
''')
write('FIRST_UNPROVED.md','This is the first unpaid sufficient mechanism on the current route, not a theorem that every proof of noncollision must use W/DC.\n\n'+(O/'packet_001/FIRST_UNPROVED.md').read_text(encoding='utf8').replace('The new scoped author proof has no identified\nremaining proof step, but has not been independently accepted. That review\nstatus is not substituted for OPEN-C155 or represented as a theorem.','The new scoped proof has been independently reviewed as correct for its four frozen claims. That limited acceptance does not pay OPEN-C155.'))
write('RESUME.md',f'''# C155 recovery boundary

Activation C155_20261020T201109Z; T0 2026-10-20T20:11:09.066850+00:00; original hard end 2026-10-21T06:11:09.066850+00:00. No clock reset. Old topology Goal is read-only and was observed paused; it is not resumed.

Read RESULT.md, FIRST_UNPROVED.md, ../review_002/STATEMENT.md, PROOF.md, DEPENDENCIES.md, ACCEPTANCE.json and ACTUAL_RESPONSE.json. Actual native run {accept['native_run_id']} is correct only for those four claims. No Lean build or Horizon proof was performed. Preserve packet_001, first drafts, failed attempts, author notes and exact original bytes.

The remaining curved region is not an enumerated finite candidate list. The current actual exponent rho b0 only excludes rho b0<rc. Complete Xi remains [b,b+s_tr], with original s_tr and C0!=0. General CB and T_QN remain UNRESOLVED.

Post-freeze coordinator note UNIFORM_CROSS_CHORD_TEST_012.md is AUTHOR_RESEARCH, not covered by the main acceptance. It removes a crude strip-width loss, not the real separation/inverse cost or physical gap.

No C156, old Goal, Pharos, timers, other projects or preserved branches may be resumed by this file. Operational terminal state is in the separately published FINAL_OPERATIONAL_RECEIPT.json. Any future research requires a new user authorization.
''')
save('STATE_DELTA.json',{'at':now(),'task':'C155','full_target':'CHECKPOINT','limited_physical_success':True,'accepted_run':accept['native_run_id'],'evidence_level':accept['evidence_level'],'old_ratio_range':'0<rho<rho_star','new_closed_ratio_range':'0<rho<=rho_new=(147/125)rc','stronger_open_range':'rho b0<rc','new_all_ratio_frequency_range':'0<k<=k_new','unchanged_energy_curve':'collision requires k^2 Rmax^2>pi^2/(1-rho)^2+6','global_W_DC':'UNPROVED','Xi_interval':'[b,b+s_tr], s_tr=min(s0,mu_src/(4M1)); C0!=0 retained','new_middle':False,'T_QN':'UNRESOLVED','general_CB':'UNRESOLVED','Lean':'NONE','world_priority':'NOT_CLAIMED','no_next_round':True})
save('PROMPT_RESULT_MAP.json',{'at':now(),'author_actual_thread':'01a15af5-5aee-7a91-9398-7529ba0929cc','author_turn':'01a15af5-5c91-75c3-a528-440dac0ed75b','author_prompt':'run/ACTUAL_MAIN_PROMPT.txt; exact amendments in actual_dispatch and coordinator_author_research','author_result':'math/packet_001; old labels preserved','review_request':'math/review_002/NATIVE_REQUEST.json','actual_prompt':'math/review_002/ACTUAL_NATIVE_PROMPT.md','actual_native_run':accept['native_run_id'],'actual_return':'math/review_002/NATIVE_VERIFICATION.json','acceptance':'math/review_002/ACCEPTANCE.json','post_freeze_author_research':'coordinator/UNIFORM_CROSS_CHORD_TEST_012.md and other coordinator notes, outside native acceptance'})
write('DEPENDENCY_GRAPH.mmd','''graph TD
 C154[Complete C154 foundation, geometry, energy] --> ROT
 CHORD[Certified full complex chords and tangent metric] --> S3[Full kernel S3 holomorphy]
 S3 --> DET[Invariant determinant, whole certified strip inverse]
 DET --> GAMMA[Actual physical transpose and mass density]
 GAMMA --> ROT[All modes: rho b0 root bound]
 ROT --> GREEN[Infinite Hankel tail and full two-term Green bridge]
 GREEN --> EXCL[New limited original-plane exclusion]
 C154 --> EXCL
 ROT --> DC[Full dual tests and exact infinite residual tail in paid range]
 EXCL --> PAIR[Full eigenspace strict actual pairing]
 OPEN[Remaining strict correlated exponent UNPROVED] -.-> ALL[All homothetic ratios UNRESOLVED]
''')
write('PROOF_INDEX.md','''# Reading and object index

- ../review_002/STATEMENT.md — four precise submitted claims.
- ../review_002/PROOF.md — complete submitted proof, full C154 carrying body, exact arithmetic appendix.
- ../review_002/DEPENDENCIES.md and SOURCE_BINDINGS.json — exact scope and immutable sources.
- ../review_002/ACTUAL_RESPONSE.json and NATIVE_VERIFICATION.json — actual native result.
- ../review_002/ACCEPTANCE.json — exact accepted scope and exclusions.
- ../review_002/ACTUAL_PROMPT_BINDING.json and WIRE_BODY_BINDING.json — request/raw/normalized byte distinctions.
- ../review_002/native_report/ — actual nonauthor mathematical checks.
- ../packet_001/ — original author freeze, unchanged.
- ../review_001/ — first actual wrong return and full original submitted bytes.
- ../review_002/REPAIR.md, PROOF_DIFF.patch and REPAIR_BINDING.json — single concentrated revision with exact byte bindings.
- RESULT.md, STATE_DELTA.json, FIRST_UNPROVED.md and RESUME.md — consolidated outcome and next boundary.
- Publication MANIFEST.json and delivery/OBJECT_INDEX.md bind every published logical object to its exact path, commit and SHA-256. Separate successor receipt carries all mathematical remote-readback evidence and actual process closure.
''')
rows=[]
for p in sorted(D.iterdir()):
 if p.is_file():rows.append((p.name,sha(p.read_bytes())))
write('CHECKSUMS.sha256',''.join(h+'  '+name+'\n' for name,h in rows))
save('FINAL_ARTIFACT_BINDINGS.json',{'at':now(),'acceptance_sha256':sha((V/'ACCEPTANCE.json').read_bytes()),'files':[{'path':p.name,'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())}for p in sorted(D.iterdir())if p.is_file()],'self_hash_excluded':True,'frozen_author_and_review_inputs_unchanged':True})
# Keep the author's own RESULT/STATE_DELTA and packet bytes intact.
assert not (O/'DECISION.json').exists()
(O/'DECISION.json').write_text(json.dumps({'mathematical_status':'CHECKPOINT','result_level':'LIMITED_PHYSICAL_SUCCESS_RETHLAS_VERIFIED_NONFORMAL','CB_status':'UNRESOLVED','author_freeze_unchanged':True,'consolidated_result':'final_001/RESULT.md','native_run_id':accept['native_run_id']},indent=2)+'\n',encoding='utf8')
contract=load(A/'RUN_CONTRACT.json');shutil.copyfile(A/'RUN_CONTRACT.json',R/'RUN_CONTRACT_BEFORE_MATH_FREEZE.json')
contract.update(status='MATH_FROZEN_PENDING_ARCHIVE',native_verifications_inflight=0,mathematical_status='CHECKPOINT',limited_physical_success=True)
(A/'RUN_CONTRACT.json').write_text(json.dumps(contract,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'result':str(D/'RESULT.md'),'actual_verdict':accept['verdict'],'full_target':'CHECKPOINT','approximate_display_only':approx}))
